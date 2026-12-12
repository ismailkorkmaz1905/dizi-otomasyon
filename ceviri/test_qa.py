"""Komut satırı ve teslim kontrolleri. Git işlemleri yalnızca geçici yerel depoda çalışır."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ARAC = Path(__file__).resolve().with_name('arac.py')
GECERLI = '0001 Tamam.\n0002 -\n0003 <i>Va|r</i>\n0004 Hayır.\n'


class CeviriKontrolu(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kok = Path(tmp.name)
        self.bolum = self.kok / 'bolumler/yeralti/S01E01'
        self.bolum.mkdir(parents=True)
        self.is_dir = self.kok / 'is'
        self.ceviri = self.is_dir / 'ceviri_tum.txt'
        girdi = ''.join(f'{i:04d} [1.0s|6] K1 Deneme.\n' for i in range(1, 5))
        (self.bolum / 'ceviri_girdi.txt').write_text(girdi, encoding='utf-8')
        (self.bolum / 'talimat.md').touch()
        self.komut(sys.executable, ARAC, 'bol', self.bolum, self.is_dir, '2')
        (self.is_dir / 'codex_rapor.md').write_text('Deneme')
        self.ceviri.write_text(GECERLI, encoding='utf-8')

    def komut(self, *args, check=True):
        env = dict(os.environ, GIT_ALLOW_PROTOCOL='file', GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_CONFIG_NOSYSTEM='1', GIT_AUTHOR_NAME='Test', GIT_COMMITTER_NAME='Test',
                   GIT_AUTHOR_EMAIL='test@example.invalid', GIT_COMMITTER_EMAIL='test@example.invalid')
        return subprocess.run(args, cwd=self.kok, env=env, capture_output=True, text=True, check=check)

    def yerel_depo(self):
        self.komut('git', 'init', '-q', '-b', 'main')
        self.komut('git', 'init', '-q', '--bare', '-b', 'main', 'uzak.git')
        self.komut('git', 'remote', 'add', 'origin', str(self.kok / 'uzak.git'))
        self.komut('git', 'add', 'bolumler')
        self.komut('git', 'commit', '-qm', 'ilk')
        self.komut('git', 'push', '-q', 'origin', 'main')
        return self.komut('git', 'rev-parse', 'HEAD').stdout

    def test_check(self):
        def kontrol():
            return self.komut(sys.executable, self.is_dir / 'check.py',
                              self.is_dir / 'ceviri_girdi.txt', self.ceviri, '1', '4', check=False)

        gecerli = kontrol()
        self.assertEqual(gecerli.stdout.strip(), 'OK 4 lines')
        self.assertEqual(gecerli.returncode, 0)
        for hata, metin in [('LONG', GECERLI.replace('Hayır.', 'Hayır!!')),
                            ('DUP', GECERLI + '0004 Evet.\n'),
                            ('MISSING', GECERLI.replace('0002 -\n', '')),
                            ('EXTRA', GECERLI + '0005 Yeni.\n'),
                            ('FORMAT', GECERLI + 'bozuk\n'),
                            ('FORMAT', GECERLI + '\n'),
                            ('ORDER', GECERLI.replace('0001 Tamam.\n0002 -', '0002 -\n0001 Tamam.'))]:
            with self.subTest(hata=hata):
                self.ceviri.write_text(metin, encoding='utf-8')
                sonuc = kontrol()
                self.assertIn(hata, sonuc.stdout)
                self.assertNotIn('OK ', sonuc.stdout)
                self.assertNotEqual(sonuc.returncode, 0)

    def test_elle_bolunen_ekran_satirlari(self):
        girdi = self.is_dir / 'ceviri_girdi.txt'
        girdi.write_text(girdi.read_text().replace('|6]', '|84]'))
        for metin, hata in [
            ('- Kisa.|- ' + 'a' * 45, 'LONG SCREEN 0001 47>46'),
            ('a' * 47 + '|b', 'LONG SCREEN 0001 47>46'),
            ('a|b|c', 'LINES 0001'),
            ('a| ', 'LINES 0001'),
            ('<i>' + 'a' * 46 + '|b</i>', None),
            ('otomatik ' * 8, None),
        ]:
            with self.subTest(metin=metin):
                self.ceviri.write_text(GECERLI.replace('Tamam.', metin))
                sonuc = self.komut(sys.executable, ARAC, 'parcala', self.is_dir, check=False)
                if hata:
                    self.assertNotEqual(sonuc.returncode, 0)
                    self.assertIn(hata, sonuc.stdout)
                    self.assertNotIn('OK ', sonuc.stdout)
                else:
                    self.assertEqual(sonuc.returncode, 0, sonuc.stdout)

    def test_eksik_sinir_ve_tekrar_kaybolmaz(self):
        girdi = self.is_dir / 'ceviri_girdi.txt'
        ilk = girdi.read_text(encoding='utf-8')
        for hata, kaynak, ceviri in [
            ('MISSING LIMIT', ilk.replace('0002 [', '0002 ?['), GECERLI),
            ('DUP', ilk, GECERLI + '0004 Evet.\n'),
        ]:
            with self.subTest(hata=hata):
                girdi.write_text(kaynak, encoding='utf-8')
                self.ceviri.write_text(ceviri, encoding='utf-8')
                sonuc = self.komut(sys.executable, ARAC, 'parcala', self.is_dir, check=False)
                self.assertNotEqual(sonuc.returncode, 0)
                self.assertIn(hata, sonuc.stdout)
                self.assertFalse((self.is_dir / 'parca_1.txt').exists())

    def test_aralikta_bosluk(self):
        (self.is_dir / 'parcalar.json').write_text('[[1, 2], [4, 4]]')
        sonuc = self.komut(sys.executable, ARAC, 'parcala', self.is_dir, check=False)
        self.assertNotEqual(sonuc.returncode, 0)
        self.assertIn('parcalar.json', sonuc.stderr)
        self.assertFalse((self.is_dir / 'parca_1.txt').exists())

    def test_hata_teslimi_engeller(self):
        ilk = self.yerel_depo()
        parca = self.is_dir / 'parca_1.txt'
        parca.write_text('eskisi')
        self.ceviri.write_text(GECERLI.replace('Hayır.', 'Hayır!!'), encoding='utf-8')
        sonuc = self.komut(sys.executable, ARAC, 'codex_teslim', self.bolum, self.is_dir, check=False)
        self.assertIn('LONG 0004', sonuc.stdout)
        self.assertEqual(self.komut('git', '--git-dir=uzak.git', 'rev-parse', 'main').stdout, ilk)
        self.assertEqual(self.komut('git', 'rev-parse', 'HEAD').stdout, ilk)
        self.assertNotEqual(sonuc.returncode, 0)
        self.assertFalse((self.bolum / 'codex').exists())
        self.assertEqual(parca.read_text(), 'eskisi')

    def test_gecerli_teslim(self):
        self.yerel_depo()
        (self.is_dir / 'parca_3.txt').write_text('eski dosya')
        self.komut(sys.executable, ARAC, 'codex_teslim', self.bolum, self.is_dir)
        yol = 'main:bolumler/yeralti/S01E01/codex'
        dosyalar = [self.komut('git', '--git-dir=uzak.git', 'show', f'{yol}/parca_{i}.txt').stdout
                    for i in (1, 2)]
        self.assertEqual(''.join(dosyalar), GECERLI)
        self.assertFalse((self.bolum / 'codex/parca_3.txt').exists())
        self.assertFalse((self.bolum / 'ceviri.txt').exists())

    def test_nihai_teslim(self):
        ilk = self.yerel_depo()
        (self.bolum / 'ozet.md').write_text('- Deneme\n' * 8)
        self.ceviri.write_text(GECERLI + '0005 Hata.\n', encoding='utf-8')
        sonuc = self.komut(sys.executable, ARAC, 'teslim', self.bolum, self.is_dir, check=False)
        self.assertNotEqual(sonuc.returncode, 0)
        self.assertFalse((self.bolum / 'ceviri.txt').exists())
        self.assertEqual(self.komut('git', '--git-dir=uzak.git', 'rev-parse', 'main').stdout, ilk)
        self.ceviri.write_text(GECERLI, encoding='utf-8')
        self.komut(sys.executable, ARAC, 'teslim', self.bolum, self.is_dir)
        yol = 'main:bolumler/yeralti/S01E01/ceviri.txt'
        self.assertEqual(self.komut('git', '--git-dir=uzak.git', 'show', yol).stdout, GECERLI)

    def test_yaniltici_ok_ile_cikan_denetleyici(self):
        ilk = self.yerel_depo()
        (self.is_dir / 'check.py').write_text(
            "import sys\n"
            "print('OK', int(sys.argv[4]) - int(sys.argv[3]) + 1, 'lines')\n"
            "if sys.argv[2].endswith('parca_2.txt'):\n"
            "    raise SystemExit(3)\n"
        )
        sonuc = self.komut(sys.executable, self.is_dir / 'arac.py', 'codex_teslim',
                           self.bolum, self.is_dir, check=False)
        self.assertNotEqual(sonuc.returncode, 0)
        self.assertIn('parca_2.txt', sonuc.stderr)
        self.assertFalse((self.is_dir / 'parca_1.txt').exists())
        self.assertFalse((self.bolum / 'codex').exists())
        self.assertEqual(self.komut('git', '--git-dir=uzak.git', 'rev-parse', 'main').stdout, ilk)


if __name__ == '__main__':
    unittest.main()
