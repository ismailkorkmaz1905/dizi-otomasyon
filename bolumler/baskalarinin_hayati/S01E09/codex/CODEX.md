# Codex ceviri gorevi: Baskalarinin Hayati S01E09

Bu dosyayi okuyan Codex: Turkce dizi altyazisini Endonezceye ceviriyorsun. Ceviriyi SEN yapacaksin, satir satir, kendi dil bilginle. Ceviri icin script, sozluk, kutuphane ya da dis servis KULLANMA; Python sadece check.py icin.

Klasor: `bolumler/baskalarinin_hayati/S01E09/codex`. Butun komutlari repo kokunden calistir.

## 1. Oku
Sirayla ve tamamen: `bolumler/baskalarinin_hayati/S01E09/codex/talimat.md` (her kuralina uy), varsa `bolumler/baskalarinin_hayati/S01E09/codex/onceki_ozet.md`. Baska dosya okuma, sadece asagidaki girdi dosyalari.

## 2. Cevir (parcalari sirayla, birer birer)
- `bolumler/baskalarinin_hayati/S01E09/codex/girdi_1.txt` -> `parca_1.txt`, BAS SON = 1 451
- `bolumler/baskalarinin_hayati/S01E09/codex/girdi_2.txt` -> `parca_2.txt`, BAS SON = 452 865
- `bolumler/baskalarinin_hayati/S01E09/codex/girdi_3.txt` -> `parca_3.txt`, BAS SON = 866 1325
- `bolumler/baskalarinin_hayati/S01E09/codex/girdi_4.txt` -> `parca_4.txt`, BAS SON = 1326 1767

Her parca icin: `girdi_<k>.txt` oku. Sadece `=== CEVIR: BAS-SON ===` altindaki satirlari cevir; `=== BAGLAM ===` altindakiler sadece baglam. Ciktiyi `bolumler/baskalarinin_hayati/S01E09/codex/parca_<k>.txt` dosyasina yaz: her satir `NNNN metin`, araliktaki her numara tam bir kez, sirayla, bos satir yok. 100-150 satirlik bolumler halinde ekleyerek yazabilirsin ama hicbir satiri atlama ya da kisaltma.
Kontrol: `python3 bolumler/baskalarinin_hayati/S01E09/codex/check.py bolumler/baskalarinin_hayati/S01E09/codex/ceviri_girdi.txt bolumler/baskalarinin_hayati/S01E09/codex/parca_<k>.txt BAS SON`. MISSING, DUP, FORMAT ya da LONG cikarsa duzelt ve tekrar calistir; `OK` cikip LONG kalmayinca sonraki parcaya gec.

## 3. Kendi kontrolun (bir tur)
Butun parcalar bitince hepsini Turkce kaynakla yan yana bastan sona bir kez oku. Bak: anlam hatalari, hitap tutarliligi (ayni iki kisi her yerde ayni hitap), isim yazimlari ve talimattaki karistirilan isimler, parca sinirlarinda kopukluk, `(?)` ve `[kelime?]` isaretli satirlar, kitap dili. Sadece gereken satirlari duzelt, sonra her parca icin check'i tekrar calistir.

## 4. Rapor ve push
`bolumler/baskalarinin_hayati/S01E09/codex/codex_rapor.md` yaz (Turkce): model ve effort, her parcanin check sonucu, kontrol turunda degistirdigin satir sayisi, emin olmadigin en fazla 15 satir (numara + bir cumle), bu bolumdeki onemli olaylar ve yeni hitaplar/isimler (5-10 madde), kaba sure.
Sadece `bolumler/baskalarinin_hayati/S01E09/codex/` altina yaz, `ceviri.txt` adinda dosya OLUSTURMA, baska dosyaya dokunma. Tek commit: "Baskalarinin Hayati S01E09 - codex ceviri". `main`'e push et; edemiyorsan branch'e push et.
