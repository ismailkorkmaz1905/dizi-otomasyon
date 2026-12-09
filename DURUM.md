# Son durum ve notlar (9 Aralık 2026)

Yeni bir Claude oturumu buradan devam edecekse önce bunu, sonra `ceviri/YONTEM.md`'yi okusun. Akışın kendisi `README.md`'de.

## Diziler

| Dizi | `dizi` değeri | Son teslim | Yayın | YouTube'a düşme | Otomatik arama |
|---|---|---|---|---|---|
| Muhtemel Aşk | `muhtemel_ask` | S01E24 (3 Aralık) | perşembe gecesi | cuma 01:00-01:04 TR | **yok** (20 Kasım'da kaldırıldı), elle başlat |
| Başkalarının Hayatı | `baskalarinin_hayati` | S01E10 (6 Aralık) | cumartesi 20:00 Star TV | gece 23:30-00:30 TR (E3: 00:16, E4: 23:39, E5: 04:34 SGT = 23:34 TR) | **yok**, elle başlat |
| Yeraltı | `yeralti` | S01E10 (3 Aralık); S01E11 Codex çevirisi 9 Aralık'ta geldi, Opus kontrolü bekliyor | 24 bölümlük sezon, YouTube'da hazır, sırayla | - | **yok**, elle başlat (2 Aralık'ta tekrar takibe alındı) |

## Bölüm nasıl başlatılır

**Ana yol (29 Kasım 2026'dan beri): Codex çevirir, Claude Opus ile tek tur kontrol eder.** İsmail ChatGPT Codex'te repo `dizi-otomasyon`, GPT-6.2 Sol, High ile yeni task açıp standart prompt'u yapıştırır (`ceviri/CODEX_AKIS.md`; Codex `istek/<dizi>.txt` push ederek hazırlığı başlatır, çevirir, tek tur kontrol eder, `bolumler/<dizi>/<SxxEyy>/codex/` altına push eder). Sonra bu projede "<dizi> <N>. bölümünü Opus ile kontrol et" yazılır; yeni thread Opus medium ile bir tur kontrol eder, `ceviri.txt` + `ozet.md` push eder, yakma kendiliğinden başlar. Neden: BH E09 testinde Sol'un tek tur kontrolü Opus'un 30 düzeltmesinin sadece 9'unu yakaladı (ters çeviri, STT duyuş hatası kaçtı). Aşağıdaki elle yol yedektir.

1. Actions > "1 - Bölüm hazırla" > Run workflow: `is = hazirla`, `dizi = ...`, `bolum` = numara (ör. `6`) ya da boş (sıradaki).
   - Bölüm YouTube'da yoksa iş "Yeni bolum yok" deyip biter, kredi harcamaz.
   - `bolum = bekle`: ~100 dk boyunca 5 dk'da bir bakar.
   - "kontrol" işi bölümün çıkıp çıkmadığını **söylemez** ("YouTube son bolum" satırı hep 1. bölümü gösteriyor).
2. Hazırlık `bolumler/<dizi>/SxxEyy/ceviri_girdi.txt`'yi `main`'e koyar. Çeviri `ceviri/YONTEM.md`'ye göre yapılır.
3. `ceviri.txt` `main`'e push edilince "2 - Yak ve gönder" kendiliğinden başlar, Telegram'a gönderir, Drive'a yazar, temizlik yapar.

## Krediler ve kotalar

- **Scribe (ElevenLabs):** iki anahtar var, kod kredisi olanı seçer. 9 Aralık (Yeraltı S01E11 hazırlığı): kalan 6.871 / 10.000 kredi, yenilenme 06.01.2027 (8 Kasım'da plan 40.000'di). Bölüm başına ~1.600-3.700 kredi (Yeraltı E11: 1.586), yani yenilenmeye kadar 2-4 bölüm. Kalan kredi her hazırlığın `rapor.json`'unda (`kredi`) ve iş logunda yazar.
- **Google Drive:** 25 Ekim'de dolmuştu (yükleme `403 Forbidden`), İsmail depolamayı yükseltti, sonra sorunsuz.
- **Claude:** çeviri İsmail'in plan limitinden harcar. Her bölüm yeni thread'de çevrilir; token kuralları `ceviri/YONTEM.md`'nin başında.

## Son değişiklikler

- **Temizlik daraltıldı (3 Aralık, İsmail):** `temizle()` artık sadece teslim edilen bölümün klasörünü temizler (`ozet.md` kalır) ve sadece o bölümün cache'lerini siler. Eskiden dizinin bütün klasörünü siliyordu (son bölümün `ozet.md`'si hariç), bu yüzden arka arkaya yakılan bölümlerde öbürünün dosyaları da gidiyordu; artık her bölümün `ozet.md`'si kalır. 7 günden eski Actions işlerini silme de kaldırıldı. Kalıntı: `bolumler/yeralti/S01E09/` altında `ceviri.txt` ve `codex/` duruyor (E08 ve E09 yakması üst üste koştu, E09'un temizliği commit atmadı); "1 - Bölüm hazırla", iş = temizlik ile ya da elle silinebilir.
- **Codex akışı (29 Kasım):** yukarıda "Bölüm nasıl başlatılır". Codex önceki bölümün `ozet.md`'si yoksa başlamaz (2 Aralık).
- **Otomatik arama ve çerez kontrolü:** hiçbir workflow'da cron yok (20 Kasım, İsmail: hiç cron kalmasın). "3 - Çerez kontrol" de sadece elle çalışır.
- **Telegram parçaları (26 Kasım):** MA S01E22 (2/2) Telegram'da açılmadı, Drive'daki tam dosya açılıyordu. Drive'daki dosya eski komutla tekrar bölünüp incelendi: iki parçada da `moov` dosyanın sonundaydı (tam dosyada başta), 2. parçada ses eksi zamanla başlıyordu (1. parçada yok). Decode hatası yok. `telegram()`'daki bölmeye `movflags=+faststart:avoid_negative_ts=make_zero` eklendi: iki parça da aynı yapıda, `moov` başta. Drive'daki `pipeline.send_telegram` (yedek yol) aynı eski komutu kullanıyor, dokunulmadı. O tarihten sonra MA E23-E24, BH E09-E10, Yeraltı E07-E10 Telegram'a gitti (yakma işleri yeşil); parçaların Telegram'da açıldığı ayrıca kontrol edilmedi.
- **WARP indirmesi (22 Kasım, BH S01E08):** çerez ölü, WARP'la indirme %22-85'te googlevideo `403` alıp düştü, aynı IP sonra bot engeline girdi (3 deneme, Scribe'a gitmeden). Şimdi `otomasyon.py`: başarısız her turdan sonra `warp.yenile()` ile yeni WARP IP'si, `--continue` yarım dosyadan devam eder; parçalı istek (`--http-chunk-size`) bir tur açık bir tur kapalı. Ayar repo Variables'tan: `WARP_TUR` (boş: 5), `WARP_PARCA` (boş: `10M`, `0`: parçalama yok). Saklanan WARP hesabı silinmez, yeni kayıt tutmazsa son denemede o kullanılır. 4. deneme 1. turda geçti (1,51 GB 35 sn); 9 Aralık Yeraltı S01E11 2. turda geçti (1,93 GB 434 sn), yani tekrar turu gerçek koşuda çalıştı.
- **ffmpeg (20 Kasım):** apt yerine BtbN statik ffmpeg 8.1 (sabit sürüm, libass ve x264 içinde), `.github/actions/ffmpeg/`. Cache'te sabit anahtarla durur (`ffmpeg-statik-8.1-20261119`), yoksa github.com'dan ~10 sn'de iner; o da olmazsa apt (2. denemede bütün mirror'lar `archive.ubuntu.com` olur). Neden: 20 Kasım'da MA S01E22 yakmasında yeni runner image'i (AWS, `us-east-2.ec2` mirror'ı) eski cache anahtarını bulamadı, apt iki denemede 13 dk sonra düştü; aynı gün testte apt 14,5 dk sürüp yine düştü, statik 10 sn. Test: font Liberation Sans seçiliyor, parçalar birleşiyor. Sonraki bütün yakmalar bununla yeşil geçti. `yak.yml`'de `fail-fast: false`: bir parça düşerse diğerleri biter, sadece o tekrar çalışır.
- **YouTube çerezi:** 16 Kasım'dan beri ölü, yenilenmedi. Hazırlık WARP ile çerezsiz indiriyor (MA S01E22: 9 dk, Yeraltı S01E11: 7 dk 14 sn, 2. turda).
- **YONTEM.md (10 Kasım):** parça başına ~450 satır (4-5 ajan), ajanlar sadece kendi `girdi_<k>.txt` dosyasını okur, kontrol ajanı sadece değişen satırları yazar (`ceviri/arac.py`). Kontrol effort'u başta sorulur, cevap beklenmez; yoksa `medium`. Kıyas için iki turda düzeltilen satırlar: E3 95+30, E4 83+62, MA E19 135+22, E5 83+19 (Opus çevirmen, `medium`); BH E6 307+59 (Sonnet çevirmen).

## Bilinen tuhaflıklar

- **YouTube çerezi (15 Kasım, S01E07):** hazırlık "Sign in to confirm you're not a bot" ile düşerse çerez ölmüştür. Girişsiz alınan çerez (~1,2 KB) işe yaramaz, girişli çerez ~20 KB olur. Girişli çerezle arama kişiselleşip bölümü listelemeyebiliyor ("Yeni bolum yok"); `otomasyon.py` bu durumda aramayı çerezsiz tekrarlar. Hazırlığı başlattıktan 2 dk sonra işin durumuna bak, sadece girdi dosyasını bekleme.
- **Hazırlık işi kırmızı ama girdi gelmiş:** commit, Drive yüklemesinden önce yapılıyor. Drive hatası işi kırmızı yapar ama çeviri ve yakma etkilenmez.
- **YouTube Premium akışı:** S01E19 ve S01E05'te "Premium 1080p akışını sunmadı, standart akış iniyor" uyarısı çıktı (h264 ~1,55 Mbps; E3/E4 Premium vp9 ~1,7-1,8 Mbps). Nedeni araştırılmadı.
- **Ses tanıma hataları:** Muhtemel Aşk'ta "Kader" (Ali'nin annesi) ile "Kadir" (dayı) karışıyor. Başkalarının Hayatı'nda "Betiş" diye biri yok, "Mediş" (Mediha). Salih'in Hülya lakabı "kecoak hitam".
- **Başkalarının Hayatı'nda satır az:** dakikada ~60 kelime (Muhtemel Aşk ~86), bölümler daha kısa. E5: 1584 satır, 127 dk. Normal.
- **E5 satır 571** (flashback, "Anne... sen, ben, ablam"): kontrol ajanı kaynağa döndü, ilk çeviri "Kak... kamu, aku, Mama" idi. Sahne izlenerek doğrulanmadı.

## GitHub erişimi

- YONTEM'deki `gh api ...` komutları yerine GitHub MCP araçları da olur (`actions_run_trigger`, `actions_list`, `get_job_logs`).
- Çeviri ve kod değişiklikleri doğrudan `main`'e push ediliyor (İsmail'in tercihi).
