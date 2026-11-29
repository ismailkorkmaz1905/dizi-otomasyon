# Codex tam akış: yeni bölümü baştan sona çevir ve teslim et

Bu dosyayı okuyan Codex (GPT-6.2 Sol, High): Türkçe dizi altyazısını Endonezceye çevirip repoya teslim edeceksin. Claude yok; çeviriyi, iki kontrol turunu ve teslimi sen yapıyorsun. Çeviriyi SEN yaparsın, satır satır, kendi dil bilginle. Çeviri için script, sözlük, kütüphane ya da dış servis KULLANMA. Python sadece `ceviri/arac.py` ve `ceviri/check.py` için. Bütün komutlar repo kökünden çalışır. Cevapların Türkçe, Türkçe harflerle.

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

- **Bekleyen bölüm var:** adım 2'ye geç. (İsmail bir bölüm numarası verdiyse ve bekleyen bölüm başka numaralıysa dur, İsmail'e söyle.)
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

## 4. İki tur kontrol (ikisi de zorunlu, üçüncü tur yok)

Kontrol, çevirinin kendi çıktısını ezberden değil, `yan_yana.txt`'yi baştan sona okuyarak yapılır. Bütün çeviriyi yeniden YAZMA; sadece değiştirdiğin satırları `NNNN yeni metin` (satırın tamamı) biçiminde `W/duzeltme_1.txt`'ye yaz, sonra:
```
python3 W/arac.py uygula W W/duzeltme_1.txt
```
`DEGISEN n satir` çıkınca `ceviri_tum.txt` ve `yan_yana.txt` güncellenir. Hata verirse duzeltme dosyasını onar, tekrar çalıştır.

**1. tur: anlam ve doğruluk.** `W/yan_yana.txt`'yi baştan sona ~300'er satır okuyarak bitir (satır atlama). Bak: anlam hataları, atlanmış ya da fazladan eklenmiş söz, yanlış kişi/yön/zaman, `(?)` ve `[kelime?]` işaretli satırlar ve notlarındaki "emin değilim" satırları (kaynağa dön, bağlama bak), isim yazımları ve talimattaki karıştırılan isimler, şarkı sözü satırları, parça sınırlarında (`parcalar.json`) kopukluk ya da tekrar. `W/duzeltme_1.txt` yaz, `uygula`.

**2. tur: doğallık ve tutarlılık, taze okuma.** Güncel `yan_yana.txt`'yi baştan bir kez daha oku, bu sefer çeviri değil okuyucu olarak: Endonezyalı biri bu satırı TV'de görse doğal bulur mu? Bak: hitap tutarlılığı (aynı iki kişi her yerde aynı hitap: önce `onceki_ozet.md` ve `talimat.md`'deki hitap tablosuna, sonra `grep` ile `aku|kamu|gue|lo|saya|Anda|Bapak|Ibu` geçen satırlara bak), aynı Türkçe sözün farklı yerlerde tutarsız çevrilmesi, talimattaki "yalancı eşdeğerler" tablosu, kitap dili, kelimesi kelimesine çeviri. `|` eksikliği hata değil, sadece bunun için satır değiştirme. `W/duzeltme_2.txt` yaz, `uygula`.

Sayıları not et: 1. tur ve 2. tur kaç satır değişti. Üçüncü tur yapma.

## 5. Özet

Bölüm klasörüne `bolumler/<dizi>/<SxxEyy>/ozet.md` yaz (Türkçe, 8-15 madde): olaylar, kim kime ne hitap etti (hitap çiftleri ve aku/kamu - gue/lo ayrımı), yeni isimler, belirsiz isimler, ses tanıma karışıklıkları. Sonraki bölümün çevirisi bunu `onceki_ozet.md` olarak okuyacak, bu yüzden hitap ve isim bilgisi eksiksiz olsun. Biçim için aynı dizinin önceki `ozet.md` dosyasına bak (varsa).

## 6. Teslim

```
python3 ceviri/arac.py teslim bolumler/<dizi>/<SxxEyy> W
```
Komut `ceviri_tum.txt`'yi doğrular, `ceviri.txt` olarak koyar, `ozet.md` ile tek commit yapıp `main`'e push eder (`<Dizi adı> <SxxEyy> - çeviri (<N> satır)`). Bu push yakma ve Telegram gönderimini kendiliğinden başlatır; sen hiçbir şeyi tetiklemezsin ve beklemezsin.

- Hata verirse düzelt ve tekrar çalıştır. Push başarısız olursa (komut yazar) İsmail'e söyle; branch'e push etme, yakma başlamaz.
- `ceviri.txt` zaten varsa komut durur: tekrar zorlama, yakmayı tekrar başlatır ve GitHub dakikası ile Telegram'a çift video gider.
- Tam çeviri doğrulanmadan (`OK`, `LONG` yok) `ceviri.txt` koyma.

## 7. Son mesajın

İsmail'e kısa, Türkçe: bölüm, satır sayısı, model ve effort, her turda değişen satır sayısı (1. tur / 2. tur), emin olmadığın satırlar (en çok 15, numara + bir cümle), kaba süre, teslim commit'i. "Yakma ve Telegram gönderimi kendiliğinden başladı" de.

## Genel kurallar

- Sadece `bolumler/<dizi>/<SxxEyy>/ceviri.txt` ve `ozet.md` ile `istek/<dizi>.txt` dosyalarına yaz. Başka dosyaya (workflow, `otomasyon.py`, `DURUM.md` vb.) dokunma.
- Takıldığında kendin çevirme dışında iş uydurma: hata nedenini ve komut çıktısını İsmail'e yaz ve dur. Yarım `ceviri.txt` push etme.
- Aynı bölüm için `istek` dosyasını ya da `teslim`'i iki kez çalıştırma.
