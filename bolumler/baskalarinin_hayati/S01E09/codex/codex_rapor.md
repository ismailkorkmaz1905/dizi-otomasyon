# Başkalarının Hayatı S01E09 çeviri raporu

- Model **Codex (GPT-6)**. Çalıştırmanın effort ayarı oturumda görünmüyordu.
- Yaklaşık süre **10 dakika**. Çeviri ve Türkçe kaynakla karşılaştırmalı son okuma dahil.

## Doğrulama

| Parça | Satır aralığı | Son `check.py` sonucu | Son okumada değişen satır |
|---|---|---|---:|
| `parca_1.txt` | 0001–0451 | `OK 451 lines` | 15 |
| `parca_2.txt` | 0452–0865 | `OK 414 lines` | 15 |
| `parca_3.txt` | 0866–1325 | `OK 460 lines` | 15 |
| `parca_4.txt` | 1326–1767 | `OK 442 lines` | 14 |
| **Toplam** | **0001–1767** | **1.767 satır** | **59** |

Son çalıştırmalarda `MISSING`, `DUP`, `FORMAT` veya `LONG` çıkmadı. İki konuşmacılı satırlarda her ekran satırı en çok 42 karakter ve diğer uzun satırlar 42 karakterlik iki satıra bölünebiliyor.

## Emin olunamayan satırlar

- **0155** Son sözcükler belirsiz olduğu için su isteğini kısa verdim.
- **0338** Gönderinin teslim edildiği anlaşılıyor, son hitap belirsiz.
- **0503** Portre sahnesinde Hülya, Gülizar'la konuştuğu için kaynakta geçen Gülseren'i Gülizar olarak okudum.
- **0842** Hülya'nın Orhan'dan anlaştıklarını teyit etmesini istediği varsayımıyla çevirdim.
- **0862** Bozuk duyulan lakabın alaycı tonunu `si nyonya itu` ile verdim.
- **0986** Duyuş belirsiz olduğu için ifadeyi aralarında söylenmemiş sözlere gönderme olarak çevirdim.
- **1302** Karşılama sahnesindeki bozuk hitabı bağlama göre `Nesli` olarak yorumladım.
- **1376** Kaynakta `Hande` duyuluyor, yanıtın Jale'den gelmesi nedeniyle bunun bir hitap hatası olması mümkün.
- **1438** Belirsiz fiil yerine sonraki açık tehdidin anlamını korudum.
- **1439** Hülya'nın Sema'ya söylediği `Albay` hitabını kaynakla ve önceki bölümdeki `Kolonel` karşılığıyla tutarlı bıraktım.
- **1506** Belirsiz sözcüğü isim saymadan Jale'nin Erim'e seslenişini `Nak` ile verdim.
- **1604** Üst üste binen selamlaşmayı kısa bir hâl hatır sorusuyla verdim.

## Olaylar, isimler ve hitaplar

- Fikret, Nisan'ın yangından sonra hastaneden kaybolduğunu ve el yazısıyla gönderilen bir mektupla aranmamasını istediğini Hülya'ya anlatır. Neslihan annesini ölü sanmaktadır.
- Hülya, Nisan dönerse evliliğini kaybedeceğinden korkar. Gülizar, Fikret için `Fiko`, Hülya için `Dek` der.
- Mediha, geçmişte Nisan'ı gözetlerken yakaladığı Salih'in sakladığı bir olayı koz olarak kullanır. Salih, Mediha'yı eve döndürmesi için Hülya'yı Sarp üzerinden tehdit eder.
- Hülya Orhan'ın Salih'i mezardan çıkardığını öğrenir ve onu Neslihan'a aşkını açıklamaya zorlar. Orhan'ın soyadı `Yüksel` olarak geçer. Orhan, ev halkına `Nona Neslihan`, `Nona Hülya` ve `Pak Sarp` diye hitap eder.
- Sarp, Neslihan'ı eski uğrak yerine götürür. Balık ekmekçi `Kak İsmail` ve Sarp'ın üniversiteden arkadaşı `Murat` ilk kez adlarıyla geçer. Sarp, Murat'a `Murti` der.
- Mediha eve dönünce Hülya, Nisan'ın giyim ve yemek tercihlerini ondan öğrenir ve Fikret'e bir akşam sürprizi hazırlar. Neslihan, Mediha'ya `Medi` veya `Mediş` der. Mediha da ona `Nesli` ve `Nak` diye seslenir.
- Nermin, Sema ile Erim'in evlenmesini ister. Özkaranların evindeki görüşmede Jale, Fikret'in ilk aşkı olduğunu açıklar. Sema evlilik beklerken Erim herkesin önünde nikâh istemediğini söyler.
- Son sahnelerde bir kadın kızının götürüldüğünü söyler. Bir ziyaretçi Fikret'i görmek ister ve son repliklerde Nisan'ın adı tekrarlanır.
