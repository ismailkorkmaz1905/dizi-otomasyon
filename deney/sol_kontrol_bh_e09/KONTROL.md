# Görev: Endonezce altyazı kontrolü (tek tur)

Bu klasördeki dosyalar dışında HİÇBİR dosya okuma (repodaki başka klasörlere, `ceviri.txt`'ye, git geçmişine bakma). Bu bir kör testtir.

Türkçeden Endonezceye çevrilmiş dizi altyazısını kontrol ediyorsun.

1. Oku: `talimat.md` (her kuralı bağlayıcı), `onceki_ozet.md`, `raporlar.md`, sonra `yan_yana.txt` (her satır: `NNNN [süre|sınır] Türkçe => Endonezce`). Başka dosya okuma.
2. Baştan sona oku ve şunlara bak: anlam hataları (Türkçe kaynağı ters ya da yanlış anlamak dahil); konuşmacı hataları (cümleyi yanlış kişiye vermek, tek konuşmacıya yanlışlıkla `-` koymak); hitap tutarlılığı (aynı iki kişi her yerde aynı hitap); isim yazımları ve talimattaki karıştırılan isimler; parça sınırları (451/452, 865/866, 1325/1326) çevresinde kopukluk ya da tekrar; ses tanıma hatası olabilecek Türkçe satırlar (duyulan kelime bağlama uymuyorsa gerçek kelimeyi çöz); `raporlar.md`'deki "Emin olunamayan satırlar" için ayrıca karar ver; "Yalancı eşdeğerler" tablosu; kitap dili. `|` eksikliği hata değil, sadece bunun için satır değiştirme.
3. Bütün çeviriyi yeniden YAZMA. Sadece değiştirdiğin satırları `sol_duzeltme.txt`'ye yaz (`NNNN yeni metin`, satırın tamamı). 
4. Doğrula: `python3 arac.py yan_yana_test` YOK. Bunun yerine `ceviri_tum.txt`'yi KOPYALA (`cp ceviri_tum.txt sol_ceviri.txt`), değişen satırları `sol_ceviri.txt`'de yerine koy ve `python3 check.py ceviri_girdi.txt sol_ceviri.txt 1 1767` çalıştır; `OK` ve `LONG` yok olmalı.
5. Tek tur yap. İkinci tur yok. `sol_duzeltme.txt`, `sol_ceviri.txt` ve `sol_rapor.md` (kaç satır değiştirdin, en önemli 10 değişiklik, emin olmadığın satırlar) dosyalarını bu klasöre yaz ve `main`'e tek commit'le push et: `Sol kontrol testi BH S01E09`.
