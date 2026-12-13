"""Düzeltme dosyalarının komut satırı testleri. Yalnız geçici dosyalar kullanılır."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ARAC = Path(__file__).resolve().with_name('arac.py')
ILK = '0001 Satu.\n0002 Dua.\n0003 Tiga.\n'


class DuzeltmeTesti(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        self.ceviri = self.d / 'ceviri_tum.txt'
        self.yan = self.d / 'yan_yana.txt'
        self.ceviri.write_text(ILK, encoding='utf-8')
        self.yan.write_text('Önceki karşılaştırma', encoding='utf-8')
        girdi = ''.join(f'{i:04d} [1.0s|20] K1 Deneme.\n' for i in range(1, 4))
        (self.d / 'ceviri_girdi.txt').write_text(girdi, encoding='utf-8')

    def uygula(self, metin):
        f = self.d / 'duzeltme_1.txt'
        f.write_text(metin, encoding='utf-8')
        return subprocess.run([sys.executable, str(ARAC), 'uygula', str(self.d), str(f)],
                              capture_output=True, text=True, cwd=self.d)

    def reddet(self, metin, hata):
        once = self.ceviri.read_bytes(), self.yan.read_bytes()
        sonuc = self.uygula(metin)
        self.assertNotEqual(sonuc.returncode, 0, sonuc.stdout)
        self.assertIn(hata, sonuc.stderr + sonuc.stdout)
        self.assertNotIn('DEGISEN', sonuc.stdout)
        self.assertEqual(once, (self.ceviri.read_bytes(), self.yan.read_bytes()))

    def test_kismi_uygulama_yok(self):
        for satir in ['0002: Perbaikan.', '0002 ', '0002    ', '002 Eksik.', '', 'bozuk']:
            with self.subTest(satir=satir):
                self.reddet(f'0001 Baru.\n{satir}\n', 'duzeltme_1.txt:2 FORMAT')

    def test_tekrar(self):
        self.reddet('0001 Pertama.\n0001 Kedua.\n', 'duzeltme_1.txt:2 DUP: 0001')

    def test_tum_satirlar_bozuk(self):
        self.reddet('hatalı\n', 'FORMAT')

    def test_olmayan_numara(self):
        self.reddet('0004 Baru.\n', 'Olmayan satir')

    def test_sure_asimi(self):
        self.reddet('0003 ' + 'a' * 21 + '\n', 'LONG 0003')

    def test_bos_dosya(self):
        sonuc = self.uygula('')
        self.assertEqual(sonuc.returncode, 0, sonuc.stderr)
        self.assertIn('DEGISEN 0 satir', sonuc.stdout)
        self.assertEqual(self.ceviri.read_text(encoding='utf-8'), ILK)

    def test_seyrek_duzeltmeler(self):
        sonuc = self.uygula('0003 -\n0001 - Ya.|- Oke.\n')
        self.assertEqual(sonuc.returncode, 0, sonuc.stderr)
        self.assertIn('DEGISEN 2 satir', sonuc.stdout)
        self.assertEqual(self.ceviri.read_text(encoding='utf-8'), '0001 - Ya.|- Oke.\n0002 Dua.\n0003 -\n')
        self.assertIn('=> - Ya.|- Oke.', self.yan.read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
