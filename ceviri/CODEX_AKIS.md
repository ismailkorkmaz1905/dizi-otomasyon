# Codex akışı: yeni bölümü hazırlat, çevir, tek tur kontrol et, teslim et

Bu dosyayı okuyan Codex (GPT-6.2 Sol, High): Türkçe dizi altyazısını Endonezceye çevirip repoya teslim edeceksin. Sen çeviriyi ve **tek tur** kendi kontrolünü yaparsın; sonra İsmail Claude'dan Opus ile bir tur kontrol ister ve Claude bölümü yaktırır. Bu yüzden sen `ceviri.txt` koymazsın, yakmayı başlatmazsın. Çeviriyi SEN yaparsın, satır satır, kendi dil bilginle. Çeviri için script, sözlük, kütüphane ya da dış servis KULLANMA. Python sadece `ceviri/arac.py` ve `ceviri/check.py` için. Bütün komutlar repo kökünden çalışır. Cevapların Türkçe, Türkçe harflerle.

İsmail'in mesajında iki bilgi var: **Dizi** (`muhtemel_ask`, `baskalarinin_hayati`, `yeralti`) ve **Bölüm** (`sıradaki`, bir sayı ya da `bekle`). Aşağıda `<dizi>` ve `<SxxEyy>` bunlardır.

## Diziler

| Dizi | Adı (commit mesajında) | Yayın |
|---|---|---|
| `muhtemel_ask` | Muhtemel Aşk | perşembe gecesi, YouTube'a cuma 01:00-01:04 TR |
| `baskalarinin_hayati` | Başkalarının Hayatı | cumartesi 20:00 Star TV, YouTube'a 23:30-00:30 TR |
| `yeralti` | Yeraltı | 24 bölümlük sezon, sırayla ilerliyor; YouTube'da bölüm hazır |

Çeviri kuralları, hitaplar ve ses tanıma karışıklıkları (örneğin Kader/Kadir, Betiş=Mediş) her bölümde `talimat.md` içinde gelir; onu oku, burada tekrar etmiyorum.

## 0. Durum: bölüm hazır mı?

`git pull origin main`. Sonra `bolumler/<dizi>/` altında **`ceviri_girdi.txt` olup `ceviri.txt` olmayan** klasör ara (bekleyen bölüm).

- **Bekleyen bölümde `codex/` klasörü ve `codex_rapor.md` zaten var:** çeviri teslim edilmiş, Opus kontrolü bekliyor. Hiçbir şey yapma, İsmail'e "bu bölümü zaten çevirdim, Claude'dan Opus kontrolü iste" de.
- **Bekleyen bölüm var (codex/ yok):** adım 2'ye geç. (İsmail bir bölüm numarası verdiyse ve bekleyen bölüm başka numaralıysa dur, İsmail'e söyle.)
- **Bekleyen bölüm yok:** adım 1'e geç.
- **`ceviri.txt` zaten var (teslim edilmiş) ve girdi yok:** hiçbir şey yapma, "bu bölüm zaten teslim edilmiş" de.

## 1. Bölümü hazırlat

1. `istek/<dizi>.txt` dosyasını oluştur. İçinde tek satır: İsmail `sıradaki` dediyse dosya boş kalsın (tek satır boşluk), sayı dediyse sadece sayı (ör. `9`), `bekle` dediyse `bekle`.
2. Tek commit: `<Dizi adı> - bölüm isteği`, `main`'e push et. Başka dosyaya dokunma. (Bu push GitHub Actions'ta "0 - Bölüm isteği"ni başlatır; o da videoyu indirip altyazıyı çıkarır, `ceviri_girdi.txt`'yi `main`'e koyar. Süre ~10-25 dk, `bekle` ise bölüm çıkana kadar en çok ~110 dk.)
3. Bekle: her 2 dakikada bir `git fetch origin main` ve şunlara bak:
   - `bolumler/<dizi>/*/ceviri_girdi.txt` geldi mi? Geldiyse `git pull origin main` ve adım 2.
   - `istek/ret_<dizi>.md` geldi mi? İçindeki nedeni İsmail'e yaz ve dur (ör. hazırlık zaten sürüyor, bekleyen bölüm var).
   - Süre: normalde en çok 40 dk, `bekle` ise 120 dk. O süre dolduysa dur ve şunu yaz: "Hazırlık girdi dosyasını koymadı. Bölüm YouTube'da henüz olmayabilir ya da Actions'ta '1 - Bölüm hazırla' hata verdi. Actions sekmesine bak, bölüm hazır olunca aynı prompt'u tekrar çalıştır."
4. Ağ erişimin yoksa (fetch çalışmıyorsa) beklemeden dur ve şunu yaz: "İstek gönderildi. Hazırlık bitince (~15-25 dk) aynı prompt'u tekrar çalıştır, çeviriyle devam ederim."

Aynı isteği ikinci kez gönderme. `istek/` dosyası zaten silinmişse (işlendiyse) tekrar oluşturma; Actions'ın sonucunu bekle.

## 2. Hazırlık

Önce kontrol et: `bolumler/<dizi>/` altında bu bölümden önceki her `S*E*` klasörü için `ozet.md` main'de var mı? Yoksa (ör. S01E09 için S01E08/ozet.md) DUR ve İsmail'e "önceki bölüm (SxxEyy) bitmeden bu bölüm başlamaz" de. Önceki bölümün özeti olmadan `onceki_ozet.md` boş kalır ve hitaplar/isimler tutmaz.

```
python3 ceviri/arac.py bol bolumler/<dizi>/<SxxEyy> /tmp/ceviri/<dizi>_<SxxEyy>
```
Çalışma klasörü `/tmp/ceviri/<dizi>_<SxxEyy>` (kısaca `W`). Komut parçaları (`girdi_<k>.txt`, ~450 satır), `talimat.md`, varsa `onceki_ozet.md`, `check.py`, `arac.py` koyar ve parça sınırlarını yazdırır. Satır sayısı 300'ün altındaysa ya da 3000'in üstündeyse İsmail'e söyle ve dur.

Sırayla ve tamamen oku: `W/talimat.md` (her kuralına uy), varsa `W/onceki_ozet.md` (hitaplar ve olaylar buradan sürer). Başka dosya okuma.

## 3. Çeviri

Parçaları sırayla, birer birer çevir. Her parça için `W/girdi_<k>.txt` oku; sadece `=== CEVIR: BAS-SON ===` altındaki satırları çevir, `=== BAGLAM ===` altındakiler sadece bağlam. Çıktı `W/parca_<k>.txt`: her satır `NNNN metin`, aralıktaki her numara tam bir kez, sırayla, boş satır yok. 100-150 satırlık bölümler halinde ekleyerek yazabilirsin ama hiçbir satırı atlama ya da kısaltma. Parça bitince:

```
python3 W/check.py W/ceviri_girdi.txt W/parca_<k>.txt BAS SON
```
`MISSING`, `DUP`, `FORMAT` ya da `LONG` çıkarsa hatalı satırları düzelt ve tekrar çalıştır. `OK` çıkıp `LONG` kalmayınca sonraki parçaya geç. Her parça için kısa not tut: o aralıktaki önemli olaylar, yeni hitaplar/isimler, emin olmadığın satırlar (numara + bir cümle).

Bütün parçalar bitince:
```
python3 W/arac.py birlestir W
```
`ceviri_tum.txt` (birleşik, doğrulanmış çeviri) ve `yan_yana.txt` (her satır: `NNNN [süre|sınır] Türkçe => Endonezce`) oluşur.

## 4. Tek tur kontrol

Bütün çeviriyi yeniden YAZMA; sadece değiştirdiğin satırları `NNNN yeni metin` (satırın tamamı) biçiminde `W/duzeltme_1.txt`'ye yaz, sonra `python3 W/arac.py uygula W W/duzeltme_1.txt`. `DEGISEN n satir` çıkınca `ceviri_tum.txt` ve `yan_yana.txt` güncellenir. Hata verirse duzeltme dosyasını onar, tekrar çalıştır.

`W/yan_yana.txt`'yi (her satır: `NNNN [süre|sınır] Türkçe => Endonezce`) baştan sona ~300'er satır okuyarak bitir, satır atlama. Çevirmen değil okuyucu ol: Endonezyalı biri bu satırı TV'de görse doğal bulur mu? Geçmiş bölümlerde en çok şunlar kaçtı, özellikle bunlara bak:
- **Ters ya da yanlış kişiye bağlanmış cümle:** kim kime ne yapıyor, "beni" mi "onu" mu. Kaynağı ve komşu satırları oku.
- **Ses tanıma duyuş hataları:** anlamsız ya da bağlama uymayan özel isim, marka, dizi/film adı (ör. "Hülya in Paris" yerine "Emily in Paris"), isim yerine duyulan sözcük. Bağlama uyan benzer sesli Türkçeyi düşün.
- **Hitap tutarlılığı:** önce `onceki_ozet.md` ve `talimat.md`'deki hitap tablosuna bak. Sonra komut çalıştır: `grep -nE "Ma[ ,.?!]|Nak|Mama|Dek|gue|Gue|saya|Saya|Anda" W/ceviri_tum.txt` ve her çift için aynı hitabın her yerde tutarlı olduğunu doğrula (ör. biri `Ma`, biri `Mama` yazılmışsa birleştir; bir konuşmacının raporunda "X, Y'ye `Dek` der" yazdıysan o satırlarda `Dek` olmalı). `gue/lo` ile `aku/kamu`, `saya/Anda` karışmasın.
- Aynı Türkçe sözün farklı yerlerde tutarsız çevrilmesi, talimattaki "yalancı eşdeğerler" tablosu, kelimesi kelimesine çeviri, kitap dili.
- `(?)` ve `[kelime?]` işaretli satırlar ve notlarındaki "emin değilim" satırları: kaynağa dön.

**Gereksiz değiştirme.** Doğal ve doğru satırı sırf farklı yazmak için değiştirme (ör. "Tentu" -> "Boleh", "Enyah" -> "Pergi"). Değişen satır sayısı genelde bölümün %2-5'i olur; %10'u geçiyorsa fazla değiştiriyorsun. `|` eksikliği hata değil.

Kontrol bitince `python3 W/arac.py parcala W` komutu düzeltilmiş çeviriyi `parca_k.txt` dosyalarına geri yazar ve her parçayı doğrular. İkinci tur yapma (Claude Opus ile ayrıca kontrol edecek).

## 5. Rapor

`W/codex_rapor.md` yaz (Türkçe): model ve effort, her parçanın check sonucu, kontrol turunda değiştirdiğin satır sayısı, **emin olmadığın satırlar (en çok 15, numara + bir cümle; Opus bunları ayrıca bakacak)**, bu bölümdeki önemli olaylar ve yeni hitaplar/isimler (5-10 madde), kaba süre. `ozet.md` yazma, Claude yazacak.

## 6. Teslim

```
python3 ceviri/arac.py codex_teslim bolumler/<dizi>/<SxxEyy> W
```
Komut parçaları, raporu ve girdileri `bolumler/<dizi>/<SxxEyy>/codex/` altına koyar, `<Dizi adı> <SxxEyy> - codex ceviri` commit'iyle `main`'e push eder. `ceviri.txt` koymaz, yakma başlamaz. Push başarısız olursa İsmail'e söyle; branch'e push etme.

## 7. Son mesajın

İsmail'e kısa, Türkçe: bölüm, satır sayısı, model ve effort, kontrolde değişen satır sayısı, emin olmadığın satırlar (en çok 15), kaba süre, teslim commit'i. Sonuna şunu yaz: "Şimdi Subtitle Forge projesinde `<dizi adı> <N>. bölümünü Opus ile kontrol et` yaz, Claude bir tur Opus kontrolü yapıp bölümü yaktırır."

## Genel kurallar

- Sadece `bolumler/<dizi>/<SxxEyy>/codex/` ve `istek/<dizi>.txt` altına yaz. `ceviri.txt` oluşturma. Başka dosyaya (workflow, `otomasyon.py`, `DURUM.md` vb.) dokunma.
- Takıldığında kendin çevirme dışında iş uydurma: hata nedenini ve komut çıktısını İsmail'e yaz ve dur. Yarım `ceviri.txt` push etme.
- Aynı bölüm için `istek` dosyasını ya da `codex_teslim`'i iki kez çalıştırma.
