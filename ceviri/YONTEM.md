# Çeviri rutini: Türkçe -> Endonezce altyazı

> **Ana yol (29 Kasım 2026):** Çeviriyi İsmail'in ChatGPT Codex oturumu yapar (`ceviri/CODEX_AKIS.md`: hazırlık isteği, çeviri, tek tur kendi kontrolü, `bolumler/<dizi>/<SxxEyy>/codex/` altına push). Bu projedeki Claude thread'i sadece **"<dizi> <N>. bölümünü Opus ile kontrol et"** isteğinde çalışır: 0. adımdaki çevirmen sorusunu SORMAZ (çevirmen Codex), doğrudan "1B. Codex yolu"nun "bitti gelince" kısmından başlar (Codex'in `codex ceviri` commit'i main'de olmalı, yoksa İsmail'e söyle, kendin çevirme), sonra 2. adım (tek tur Opus medium), 3. ve 4. adım. Opus/Sonnet çevirisi sadece İsmail açıkça isterse.

GitHub hazırlık işi her yeni bölüm için `bolumler/<dizi>/SxxEyy/` altına `ceviri_girdi.txt` (numaralı Türkçe satırlar), `tr_cues.json` (zamanlar), `kaynak.json` ve `talimat.md` (Drive'daki "Çeviri Talimatı.md" kopyası) koyar. Rutinin işi aynı klasöre `ceviri.txt` ve `ozet.md` koymak. Push yakmayı ve Telegram'ı kendiliğinden başlatır.

## Token kuralları (10 Kasım 2026)

Bölüm başına harcamanın çoğu çeviri metninden değil, tekrar okunan bağlamdan ve gereksiz yazılan çıktıdan geliyor. Bu yüzden:

- Her bölüm yeni bir thread'de çevrilir. Teslim ve rapordan sonra o thread'de başka iş yapılmaz.
- Ana oturum Sonnet'te çalışır ve büyük dosyaları (`ceviri_girdi.txt`, `parca_*.txt`, `ceviri_*.txt`, `yan_yana.txt`, `tr_cues.json`) ASLA Read ile açmaz, `cat`/`head` ile de basmaz. Bölme, birleştirme, doğrulama `ceviri/arac.py` ile yapılır; ana oturum sadece komutun kısa çıktısını görür.
- Her ajan sadece kendi dosyasını okur (`girdi_<k>.txt` ya da `yan_yana.txt`), bütün girdiyi değil.
- Kontrol ajanı bütün çeviriyi yeniden yazmaz, sadece değişen satırları yazar.
- Alt ajan sayısı: parça başına ~450 satır (Başkalarının Hayatı 4, Muhtemel Aşk 5 parça). Daha fazla ajan aynı talimatı daha çok kez okutur, kaliteye katkısı yok, parça sınırı sayısını artırır.
- Thread'e kısa notlar: başladı, çeviri bitti, push, rapor. Ajan çıktısını thread'e yapıştırma.

## Modeller

| İş | Model | Effort |
|---|---|---|
| Ana oturum (thread) | Sonnet | varsayılan |
| Çeviri | İsmail seçer: ChatGPT Codex (GPT-6.2 Sol High), Opus ya da Sonnet | Opus/Sonnet ajanlarına effort verme |
| Kontrol ajanı, iki tur (Codex çevirisinde tek tur, 26 Kasım) | Opus | medium (İsmail `high` derse high) |

10 Kasım 2026 testi (BH E06 430-896 ve MA E20 882-1336, toplam 922 satır, kör Opus hakem, önemli hata sayısı): Opus taslak + kontrol 0, Sonnet taslak + kontrol 9, eski akışla teslim edilen 11. Kontrol, Opus taslağın %7-13'ünü, Sonnet taslağın %24-30'unu değiştirdi. Sonnet çevirmen ucuz ama kontrolden sonra da hata kalıyor.

26 Kasım 2026 testi (aynı 922 satır, kör Opus hakem, ciddi hata): Sol 6.2 High ham 4, Sol xhigh ham 10, teslim edilen Opus final 7. 2 turlu Opus kontrol Sol High'ın %5'ini, xhigh'ın %11'ini değiştirdi; kontrolden sonra Sol High 2, xhigh 4, Opus final 3 (hakem gürültüsü ~4). Sonuç: Sol High taslak + Opus kontrol = Opus kalitesi, çevirmen için Claude limiti harcanmaz. Ayrıntı: proje dosyası `notes/chatgpt-deney-sonuc-2026-11-26.md`.

## 0. Hazırlık

- `DURUM.md`'yi oku. Repo `ismailkorkmaz1905/dizi-otomasyon`, dal `main`.
- Bekleyen bölüm: `ceviri_girdi.txt` olan ama `ceviri.txt` ya da `*.ind.srt` olmayan `bolumler/*/*/` klasörü. Yoksa "Bekleyen bölüm yok" de ve bitir. Birden fazlaysa eskisinden başla.
- Son 2 saatte kırmızı biten iş varsa (`actions_list` ya da `gh api 'repos/ismailkorkmaz1905/dizi-otomasyon/actions/runs?status=failure&per_page=5'`) thread'e kısa yaz. Scribe'a tekrar para gidebilecek bir işi kendiliğinden yeniden çalıştırma.
- Böl: `python3 ceviri/arac.py bol bolumler/<dizi>/<SxxEyy> /tmp/ceviri/<dizi>_<SxxEyy>`. Çalışma klasörüne `talimat.md`, `onceki_ozet.md` (varsa), `check.py`, `arac.py`, `girdi_<k>.txt` dosyalarını koyar, parça sınırlarını sahne arası sessizliklere denk getirir ve yazdırır.
- Bölmeden ÖNCE İsmail'e tek soru sor (`request_decision` kartı, cevabı BEKLE): çevirmen kim? Seçenekler: **ChatGPT Codex (Sol 6.2 High)** (önerilen: Claude limiti harcamaz, 26 Kasım testinde Opus ile aynı kalite), **Opus**, **Sonnet**. Kontrol ajanı her zaman Opus medium; İsmail `high` derse high.
  - Opus / Sonnet: aşağıdaki gibi böl ve 1. adıma geç.
  - ChatGPT Codex: 1B'ye geç, 1. adımı atla.

## 1. Çeviri ajanları (paralel, tek mesajda)

Model `opus`, effort verme. Her parça için Agent aracıyla şunu gönder:

> Klasör: <çalışma klasörü>. Türkçe dizi altyazısını Endonezceye çeviriyorsun.
> 1. Sırayla ve birer kez oku: `talimat.md` (her kuralına uy), varsa `onceki_ozet.md`, sonra `girdi_<k>.txt`. Başka dosya okuma.
> 2. `girdi_<k>.txt`'de sadece `=== CEVIR: <BAS>-<SON> ===` başlığının altındaki satırları çevir. `=== BAGLAM ===` altındakiler sadece bağlam.
> 3. Çıktıyı tek seferde `parca_<k>.txt`'ye yaz: her satır `NNNN metin`, aralıktaki her numara tam bir kez, boş satır yok.
> 4. Doğrula: `python3 check.py ceviri_girdi.txt parca_<k>.txt <BAS> <SON>`. `LONG` ya da hata çıkarsa bütün hatalı satırları tek seferde düzelt (tek komut ya da tek düzenleme, satır satır ayrı çağrı yapma), dosyayı baştan yazma, tekrar doğrula. `OK` çıkıp `LONG` kalmayınca bitir.
>
> Başka dosyaya ve git'e dokunma. Bitince kısa döndür: check sonucu; emin olmadığın en fazla 10 satır (birer cümle); bu aralıktaki önemli olaylar ve yeni hitaplar (3-6 madde, Türkçe).

Dönen raporları `raporlar.md`'ye yaz. Sonra `python3 arac.py birlestir <çalışma klasörü>`: parçaları `ceviri_v1.txt` ve `ceviri_tum.txt` yapar, doğrular, `yan_yana.txt`'yi üretir. Hata verirse ilgili ajana düzelttir.

## 1B. ChatGPT Codex yolu (İsmail Codex'i seçtiyse)

- `python3 ceviri/arac.py codex bolumler/<dizi>/<SxxEyy>`. Parçaları, talimatı, önceki özeti ve görev dosyası `CODEX.md`'yi `bolumler/<dizi>/<SxxEyy>/codex/` altına koyar. Commit `<Dizi adı> <SxxEyy> - codex girdisi` (tek satır), `main`'e push.
- İsmail'e tek mesajla ne yapacağını yaz:
  1. chatgpt.com/codex'te yeni task aç, repo `dizi-otomasyon`, model **GPT-6.2 Sol**, effort **High**.
  2. Şu satırı yapıştır: `bolumler/<dizi>/<SxxEyy>/codex/CODEX.md dosyasını oku ve aynen uygula.`
  3. Bitince (bir bölüm ~10-15 dk) thread'e "bitti" yaz.
- "bitti" gelince: `git fetch origin` ve Codex'in commit'ini bul (`main` ya da `git branch -r` içinde `<Dizi> <SxxEyy> - codex ceviri` mesajlı yeni dal). `codex/` klasörünü çalışma klasörüne kopyala (`/tmp/ceviri/<dizi>_<SxxEyy>`), içine `ceviri/arac.py`'yi koy, `codex_rapor.md`'yi `raporlar.md` olarak kopyala, `python3 arac.py birlestir <çalışma klasörü>`. Hata verirse eksik parçayı İsmail'e söyle; kendin çevirme.
- Sonra 2. adım (Opus kontrol) aynen. Teslimde `ozet.md`'yi `raporlar.md`'den yaz. Codex'in açtığı dal kalırsa İsmail'e söyle. `codex/` klasörünü `temizle()` bölüm bitince kendisi siler.
- Rapora ekle: kontrolün değiştirdiği satır oranı. %15'i geçerse İsmail'e "Sol bu bölümde zayıftı" diye yaz (26 Kasım testinde %5).

## 2. İki turlu kontrol (1 Opus ajan, effort İsmail'in cevabı)

> Klasör: <çalışma klasörü>. Türkçeden Endonezceye çevrilmiş dizi altyazısını kontrol ediyorsun.
> - Oku: `talimat.md`, varsa `onceki_ozet.md`, `raporlar.md`, sonra `yan_yana.txt` (her satır: `NNNN [süre|sınır] Türkçe => Endonezce`). Başka dosya okuma.
> - Baştan sona oku ve şunlara bak: anlam hataları; hitap tutarlılığı (aynı iki kişi her yerde aynı hitap); isim yazımları ve talimattaki karıştırılan isimler; parça sınırları (<sınırlar>) çevresinde kopukluk ya da tekrar; `(?)` ve `[kelime?]` işaretli ve raporlarda şüpheli denen satırlar; "Yalancı eşdeğerler" tablosu; kitap dili. `|` eksikliği hata değil, sadece bunun için satır değiştirme.
> - Bütün çeviriyi yeniden YAZMA. Sadece değiştirdiğin satırları `duzeltme_1.txt`'ye yaz (`NNNN yeni metin`, satırın tamamı). Sonra `python3 arac.py uygula . duzeltme_1.txt`. Hata verirse düzeltme dosyasını onar ve tekrar çalıştır. `DEGISEN n satir` çıkınca `ceviri_tum.txt` ve `yan_yana.txt` güncellenmiştir.
> - İkinci tur (Codex çevirisinde YOK, İsmail 26 Kasım'da tek tura indirdi; E02'de 2. tur 10, E03'te 6 satır yakaladı): güncel `yan_yana.txt`'yi baştan sona bir kez daha oku; kaçan anlam hatalarını, hitap/isim tutarsızlıklarını ve doğal olmayan satırları `duzeltme_2.txt`'ye yaz ve aynı şekilde uygula. Üçüncü tur yok. Codex çevirisinde sadece 1. turu yap ve `duzeltme_2.txt` yazma.
> - Döndür: iki turun `DEGISEN` sayıları ve en önemli 10 değişiklik.

45 dakika içinde dönmezse ajanı durdur; `ceviri_tum.txt` her zaman doğrulanmış son hâldir, onu kullan.

## 3. Teslim

- `ceviri_tum.txt`'yi repoda `bolumler/<dizi>/<SxxEyy>/ceviri.txt` olarak kopyala (`cp`).
- Aynı klasöre `ozet.md` yaz: Türkçe, 8-15 madde. Olaylar, kim kime ne hitap etti, yeni isimler. Kaynak: `raporlar.md`. Sonraki bölümün çevirmenleri okuyacak.
- İkisini tek commit'te `main`'e push et, mesaj tek satır: `<Dizi adı> <SxxEyy> - çeviri (<N> satır)`. Önce `git pull --rebase`.
- Drive'a yazma, workflow tetikleme. Thread'e kısa not: bölüm, satır sayısı, iki turda düzeltilen satır sayıları.

## 4. Rapor

- Limit ölçümü (İsmail dolar değil limit yüzdesi ister): thread'in başında ve push'tan sonra birer kez `mcp__claude-code-remote__get_session` (kendi oturum id'si) ve `list_events` (`kinds: ["rate_limit_event"]`, `limit: 100`) çağır, son olaydaki `unifiedWindows.five_hour.utilization` ve `seven_day.utilization` değerlerini not et. Rapora "5 saatlik limit %x -> %y, haftalık %x -> %y" satırını ekle. Araç yoksa "ölçülemedi" yaz, tahmin etme.

- Push'un başlattığı "Yak ve gonder" işini bul (`head_sha=<push sha>`), bitmesini arka planda bekle (Bash `run_in_background`, 60 sn'de bir durum, timeout 3 saat) ve turu bitir.
- Yeşil bittiyse `birlestir` işinin logundan `===== RAPOR =====` bloğunu al (`get_job_logs`, `tail_lines` 60) ve thread'e tek mesajla Türkçe harflerle yaz; bu oturumun sürelerini (başladı, çeviri bitti, kontrol bitti, push) ve commit linklerini ekle.
- Kırmızı bittiyse: hangi iş ve adım, logdaki hata, ne yapılacağı. Kendiliğinden yeniden çalıştırma. İstisna: sadece `birlestir` Telegram hatasıyla düştüyse ve logda hiç "gitti" satırı yoksa bir kez `rerun-failed-jobs` çalıştır ve onu da bekle (yakılmış parçalar saklı, para tutmaz).
