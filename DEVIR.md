# WeeklyFoody — devir notu

## 2026-12-14 — Claude: 15–18 Aralık menüsü (Salı–Cuma, meze yok) uygulamaya

- Kullanıcı (sesle yazdığı için mesajlar karışık geldi; ara adımlarda menü sohbette doğrulatıldı):
  Pazartesi iptal; mezeler iptal; çorbalar tereyağsız, az yağlı; karnıyarık Perşembe, tas kebabı Cuma;
  pırasalı patates çorbası çıktı; tas kebabının yanında pilav yerine daha düşük kalorili bir şey;
  kıymalı ıspanağın yanında sarımsaklı yoğurt yok (yoğurdu kendileri koyuyor).
- Menü: Salı ezogelin / fırında yoğurtlu tavuk şiş / fırında sebze / Akdeniz salatası; Çrş sebze çorbası /
  kıymalı ıspanak / tereyağsız patates püresi / yeşil salata; Prş sebzeli tavuk çorbası / fırında
  karnıyarık / bulgur pilavı + cacık (`dinner_side_2`); Cuma kremasız karnabahar çorbası / tas kebabı /
  limonlu buharda brokoli ve havuç / söğüş.
- Yeni `app/seed/menu-2026-12-14.json` (16 tarif; 14, 19, 20 Aralık boş) + test (çorbalarda tereyağı yok
  denetimi dahil). Kod değişmedi. 534 test geçti.
- Kullanıcıya gönderilen kişisel PDF'ler (beslenme planı, porsiyonlar, Pazartesi alışveriş listesi)
  repoda değil.

## 2026-12-06 — Claude: Pazar işi onaylı menüyü taslağa çeviriyordu (düzeltildi)

- Kullanıcı: sunucu (67479d9) ve uygulama (1.15) güncel ama 7 Aralık menüsü "Onaylı menü"de yok.
  Burada boş veritabanıyla açılış ve API birebir denendi: menü yükleniyor, API doğru dönüyor.
- Neden (kodla yeniden üretildi; canlı günlükle doğrulanmadı): `weekly_plan_job` (Pazar 10:00,
  `misfire_grace_time` 1 saat; sunucu bu arada yeniden başlarsa açılışta çalışır) hafta zaten varsa ve
  içinde `weekly_new_dishes` (2) kadar aday yemek yoksa ajanı "yeni yemek ekle" diye çağırıyordu; ajan
  `ogun_degistir` ile onaylı menüyü değiştirip `AWAITING_APPROVAL`'a çeviriyordu. Yüklenen menülerdeki
  tarifler aday değil, onaylı olduğu için her seferinde tetikleniyordu. 16 Kasım'da güncelleme öğleden
  sonra yapıldığından görünmedi.
- Düzeltme: `app/scheduler/weekly.py` hafta APPROVED/PUBLISHED ise hiçbir şey yapmaz
  (`weekly_plan_skipped_approved`). Test: `test_new_dishes.test_weekly_job_leaves_an_approved_menu_alone`
  (düzeltmesiz başarısız). 533 test geçti.
- `app/seed/menu-2026-12-07.json` id'si `menu-2026-12-07-v2`: güncellemede asıl menü yeniden yüklenip
  onaylanır (ajanın değiştirdiği 2 yemek geri alınır).

## 2026-12-06 — Claude: 7–11 Aralık menüsü (her gün çorba) + kişisel beslenme planı (PDF, repoda değil)

- Kullanıcı kilo vermek için beslenme planı istedi; plan ve PDF'i sohbette verildi. Sağlık bilgisi
  içerdiği için repoya konmadı (repo herkese açık). Özet (genel, gizli olmayan): akşam yemeği tabağında
  yarısı salata, çeyreği protein, çeyreği nişasta; "çorba ya da pilav, ikisinden biri"; menüler
  protein ağırlıklı ve her gün salatalı olsun.
- Menü: her gün çorba + ana + yan + salata, meze yok, hafta sonu boş, sıradan ev yemekleri. Pzt mercimek /
  fırında kekikli tavuk but / bulgur pilavı / çoban; Salı şehriye / etli kuru fasulye / pirinç pilavı /
  turşulu mevsim; Çrş kremasız brokoli / fırında limonlu mezgit / zeytinyağlı pırasa / sumaklı roka;
  Prş domates çorbası / fırında sebzeli köfte (hindi sote kullanıcı isteğiyle çıktı) / cacık / gavurdağı
  usulü cevizli (pul bibersiz); Cuma yayla / kağıt kebabı / şehriyeli pilav / narlı kıvırcık.
- Yeni `app/seed/menu-2026-12-07.json` (20 tarif; çorba öğünü `dinner_soup`) + test. Kod değişmedi.
  532 test geçti. Ortak pilav/salata tarifleri önceki haftalarla aynı ad ve içerikte (kopya oluşmasın).
- Açık: 30 Kasım menüsünün sunucuda uygulanıp uygulanmadığı doğrulanmadı (kullanıcı günlük çıktısını
  göndermedi).

## 2026-11-29 — Claude: 30 Kasım menüsü v2 (meze yok, Çarşamba kinoa); "onaylı menüde bir şey yok"

- Kullanıcı: "Onaylı menüde bir şey yok" + "mezeleri iptal et, mezgitle pilav yerine kinoa". Hafta
  hesabı doğru (Pazar 29 Kasım'da gelecek hafta = 30 Kasım), uygulamanın seçimi de doğru; boş görünmesi
  yüklemenin sunucuda yapılmadığını ya da hata verdiğini gösteriyor. Doğrulanmadı: kullanıcıdan
  güncelleme sonrası `./deploy/sunucu-gunluk.sh 300 | grep -i seed` çıktısı istendi.
- `app/seed/menu-2026-11-30.json` artık id `menu-2026-11-30-v2` (ilk sürüm sunucuda uygulandıysa da
  üzerine yazar): 9 tarif, Çrş Limonlu-Maydanozlu Kinoa, `mezeler: []`.
- `app/seed_import.py`: `"mezeler": []` o haftanın mezelerini kaldırır (önceden boş liste dokunmuyordu).
- Test, önce mezeli/pilavlı eski sürümü uygulayıp v2'nin temizlediğini denetliyor. 531 test geçti.

## 2026-11-29 — Claude: 30 Kasım – 2 Aralık menüsü (3 gün) uygulamaya

- Kullanıcı: Perşembe–Cuma yok; bir gün çevirme gibi fırında bütün tavuk; Silivri köftesi gibi yaylanan
  köfte tarifi; "biraz salata olsun"; ilk önerdiğim egzotik yemekleri (Toskana hindi, hawawshi, Peru
  tavuğu, gulaş) beğenmedi. Seçilen: Pzt Silivri usulü köfte + közlenmiş biber-domates + tahinli piyaz;
  Salı çevirme usulü fırında bütün tavuk + fırında kıtır patates + narlı kıvırcık salata; Çrş mezgit
  buğulama + tereyağlı pirinç pilavı + sumaklı roka salatası. Mezeler: mast-o musir, badrijani, yoğurtlu
  kırmızı turp, kırmızı lahana-nar-ceviz salatası, hardallı-dereotlu doldurulmuş yumurta. 3–6 Aralık boş.
- Yeni `app/seed/menu-2026-11-30.json` (14 tarif) + test. Kod değişmedi. 531 test geçti.
- Kontrol: ev kurallarına takılan yok, tabak uyumu notu yok, alışveriş listesi temiz.
- Canlıda: kullanıcı sunucuyu güncelleyince açılışta bir kez uygulanır (`seed_applied menu-2026-11-30`);
  1.15'te Cumartesi'den itibaren "Onaylı menü"de görünür.
- Not: kullanıcı yeni bir menüde daha tanıdık yemekler + her günde salata istiyor.

## 2026-11-15 — Claude: Foody 1.15 — hafta bitince gelecek haftanın onaylı menüsü

- Kullanıcı: "Güncelledim ama onaylı menü aynı kaldı" (Pazar). Neden: uygulamadaki `bolumSec`
  "Onaylı menü"de önce bu haftayı seçiyordu; 9–15 Kasım onaylı olduğu için yeni yüklenen 16–20 Kasım
  menüsü (ve alışveriş listesi, tarifler) Pazartesiye kadar görünmüyordu. Sunucu tarafında yükleme
  doğrulanmadı (erişim yok); kod yolu doğru.
- Düzeltme: bu haftanın yemekli son gününden sonra (`bugun` > son dolu gün; hafta sonu boşsa
  Cumartesi'den itibaren) gelecek haftanın onaylı menüsü öne geçer. Gelecek hafta onaylı değilse
  bitmiş hafta kalır. `AnaViewModel.kt` + `PdfTest.haftaBitinceGelecekHaftaninOnayliMenusuGorunur`.
  Sürüm 1.15 (16). Yerelde Android ortamı yok; doğrulama CI'da (uygulama.yml birim testleri).
- Sıradaki: CI yeşilse kullanıcı `uygulama-son/foody.apk`'yı kurar.

## 2026-11-15 — Claude: 16–20 Kasım menüsü (kolay hafta) uygulamaya

- Kullanıcı: "Bu sefer yapması kolay olsun, yapacak kişi yoğun." Sohbette seçildi: Pzt ballı-hardallı
  kemiksiz piliç tava + tereyağlı bulgur pilavı; Salı ekmeksiz smash burger kasesi + yoğurtlu coleslaw;
  Çrş parmesan kabuklu fırın mezgit + dereotlu patates salatası; Prş fırında sebzeli kuzu incik (10 dk
  hazırlık, 2,5 saat fırın) + şehriyeli pirinç pilavı; Cuma Asya usulü hindi kıymalı marul dürüm +
  susamlı salatalık. Mezeler (4; marine beyaz peynir kullanıcı isteğiyle çıktı): labne topları, tavada
  hellim, yoğurtlu avokado ezmesi, yoğurtlu brokoli tarator. Hafta sonu boş, onaylı, alkolsüz.
- Yeni `app/seed/menu-2026-11-16.json` (14 tarif) + `tests/test_seed_import.py` testi. Kod değişmedi.
- Kontrol: ev kurallarına takılan yok, tabak uyumu notu yok, alışveriş listesi tek satırlarda toplanıyor
  (yalnız tuz/karabiber miktarsız). 530 test geçti.
- Canlıda: kullanıcı sunucuyu güncelleyince açılışta bir kez uygulanır (`seed_applied menu-2026-11-16`).
- Not: alışveriş kategorisinde mezgit ve hellim "Diğer"e düşüyor (sınıflandırıcı); ayrı iş.

## 2026-11-07 — Claude: 9–13 Kasım menüsü uygulamaya (tek seferlik yükleme), alkol kuralı

- Kullanıcı: "Uygulama olmadı" (yenileriyle değiştir hâlâ sonuç vermedi; canlıda ayrıca bakılmadı).
  Menüyü sohbette seçtik: Pzt Tavuk Marbella + kinoa; Salı Vietnam usulü titreyen dana + hindistan cevizli
  yasemin pilavı; Çrş mezgit meunière + rezene-portakal salatası; Prş osso buco usulü kuzu incik + polenta;
  Cuma Lübnan usulü şiş tavuk (toum) + fattoush. Mezeler: kashk-e bademjan, pkhali, yoğurtlu fırın
  karnabahar, yoğurtlu enginar, kereviz rémoulade. Hafta sonu boş, onaylı. "Alkol kullanmıyoruz": şarap yok.
- Yeni `app/seed/menu-2026-11-09.json` (15 tarif). Yükleme dosyası artık `kurallar` alır (yoksa ekler;
  bu dosyada "alkol kullanma").
- `app/memory/rules.py`: "alkol"/"içki" yasağı şarap, bira, rakı, votka, mirin vb.'ni de kapsar
  ("rom/rum/cin/porto" yok: "roma domatesi", "Rum/Çin usulü" yanlışlıkla yasaklanırdı). Şarap sirkesi de
  yasağa takılır; tariflerde elma sirkesi kullanıldı.
- Hata düzeltmesi: o haftanın taslağı yokken `apply_seed` planı kaydetmiyordu (menü boş kalırdı; geçen
  hafta taslak vardığı için görünmedi). Test artık veritabanından sayıyor.
- 529 test geçti. Canlıda: kullanıcı sunucuyu güncelleyince (`./deploy/sunucu-guncelle.sh` ya da uygulama
  Ayarlar > Sunucuyu güncelle) açılışta bir kez uygulanır; günlükte `seed_applied menu-2026-11-09`.
- Açık: yenileriyle değiştirin canlı teşhisi (günlük: `./deploy/sunucu-gunluk.sh 200`); Gemini kodunun
  tamamen silinmesi (Groq doğrulanınca).

## 2026-11-02 — Claude: "yenileriyle değiştir" kaynak doğrulamasında takılıyordu

- Groq'la menü kuruldu (sohbet çalıştı). 3 yemek "Yenileriyle değiştir": "Kaynağı ve tarifi doğrulanmış
  yeni yemek bulunamadı". Olası neden: genel Tavily sorgusu liste sayfaları getiriyor; sayfa metni başta
  menü/reklamla doluyor; ad birebir eşleşme şartı katı.
- Yapılan: GroqBackend.search_text araştırmada önce Groq'tan hedef başına somut yemek adı alır, sonra
  "<ad> tarifi malzemeler" (yemek başına 1 Tavily sorgusu, sorgu başına 1 sayfa); Tavily metni
  "malzeme"den başlar; research.named_in ana kelimelerle eşleştirir; kaynaklı tarif bulunamayan hedefler
  hata yerine aramasız öneriyle (OFFLINE_SOURCE, OFFLINE_NOTE) dolar — eski kütüphaneden asla değil.
  Codex'in "does_not_invent" testi bu karara göre güncellendi.
- 527 test geçti. Canlıda doğrulanmadı.

## 2026-11-02 — Claude: Groq 413 (istek dakikalık sınırdan büyük) düzeltmesi

- Kullanıcı sohbette "Groq isteği başarısız oldu (413)" aldı. Neden: Groq dakikalık sınırı (gpt-oss 8K)
  girdi + istenen cevap uzunluğuyla denetliyor; girdi ~6K + max_completion 4096 > 8K.
- Yapılan (app/agent/groq_backend.py): cevap alanı kalan bütçeye göre (TPM_BUDGET 7600), gpt-oss'ta
  reasoning_effort=low, araç şemaları sıkıştırıldı (compact_schema), mesaja göre araç seçimi
  (pick_tools: çekirdek + anahtar kelimeyle ek), geçmiş 4×600, araç sonucu 2000/eski 300, 413'te
  geçmişsiz yeniden deneme. Groq bağlamında kısa plan özeti (tools.compact_plan). Tavily toplam
  metin 7000 karakter; araştırma yapılandırmasında hedef başına en fazla 2 tarif. İlk istek ~3,8K token.
- Testler +4 (tests/test_groq_backend.py). Canlıda doğrulanmadı; kullanıcı sunucuyu güncelleyip dener.

## 2026-11-02 — Claude: Groq canlıda çalışıyor

- Kullanıcı GROQ_API_KEY + TAVILY_API_KEY ekledi, Gemini anahtarlarını sildi (.env yedeği sunucuda
  `.env.yedek-<tarih>`). check-agent: gpt-oss-120b ve gpt-oss-20b OK; check-search: Tavily OK.
- groq-models: açık sohbet modelleri gpt-oss-120b, qwen/qwen3.8-27b, gpt-oss-20b; görüntü modeli yok.
  Varsayılan GROQ_MODELS bu üçü; GROQ_VISION_MODEL boş → fotoğraflı mesajda hata yerine açıklama.
- Sıradaki: kullanıcı uygulamada çoklu "Yenileriyle değiştir" ve sohbeti dener. Groq doğrulanınca
  Gemini kodu tamamen silinecek (kullanıcı istedi).

## 2026-11-02 — Claude: Groq + Tavily, Google kapalı (canlıda henüz anahtar yok)

- Kullanıcı Google'ı tamamen istemiyor; Cal Track kotası da kullanılmayacak. Ayrıntı PROJE.md
  "Groq + Tavily, Google kapalı". Yeni: app/agent/{ai,groq_backend,tavily}.py, GROQ_SYSTEM_PROMPT;
  değişen: runner, research, nutrition, scheduler/weekly, api, cli, llm/__init__, recipes/discovery,
  config, .env.example, tests/conftest.py (eski testler Gemini sahtesiyle), yeni tests/test_groq_backend.py (9).
- Kontrol: 523 test geçti. Groq/Tavily'ye gerçek istek atılmadı; model adları (GROQ_MODELS) canlıda
  check-agent ile doğrulanmalı.
- Sıradaki: kullanıcı GROQ_API_KEY ve TAVILY_API_KEY'i sunucu .env'ine gizli ekler, Gemini
  anahtarlarını siler, sunucuyu günceller, check-agent + check-search çıktısını yollar.

## 2026-11-02 — Claude: kurallara uygun menü + sohbette Cal Track 2.5-flash

- `check-search` (kullanıcı çalıştırdı): arama yalnız GEMINI_SEARCH_API_KEY (Cal Track anahtarı)
  + gemini-2.5-flash ile çalışıyor; ana anahtarda tüm modeller KOTA DOLU, 2.5-flash 404.
- Uygulamada "yeni menü hazırla" adım sınırına takıldı (3.8 günlük kota dolu → lite). Artık zincir:
  3.8-flash (ana) → `ara:gemini-2.5-flash` (arama anahtarı) → ana anahtarın diğerleri. Cal Track
  ile aynı kotayı paylaşır. Değişen: app/agent/gemini_backend.py (chain_for/_client_for), test +1.
- Ev kuralları (ekran görüntüsünden): zencefil, zerdeçal, somon, zahter, kabak, acı yok. 2–6 Kas
  menüsünde zencefil (Pzt tavuk), kabak (noodle), pul biber vardı → düzeltildi (tatlı toz biber,
  bezelye, limon). app/seed/menu-2026-11-02-kurallar.json yalnız tarifleri günceller
  (`yalniz_tarifler`), planı değiştirmez. Test: yasaklarla hiçbir tarif çelişmiyor.
- Kullanıcı sonraki: sunucuyu güncelle; "gemini 2.5 da hata verdi" ekranı henüz gelmedi.

## 2026-11-02 — Claude: sunucu günlüğü teşhisi + ayrı arama anahtarı

- Kullanıcının gönderdiği günlük (01–02 Kas): Google aramalı her istek tüm modellerde anında 429,
  ayrıntısız ("check your plan and billing"), yeni günde de sürüyor → bu projede arama kotası
  yok/dolu. gemini-2.5-flash sunucu anahtarında 404. 3.8-flash'ın ücretsiz günlük istek kotası
  doluyor (GenerateRequestsPerDayPerProjectPerModel-FreeTier), sohbet lite modellere düşüyor.
  Aramasız yedek yol devreye girdi ama `fresh_ideas_failed` ile bitti (ayrıntı istendi). Ayrıca
  19:58'de bir "Exception in ASGI application" var (ayrıntı istendi).
- Menü yüklendi (seed_applied, onaylı) ama ev kuralı uyarısı: "Kalıcı yasakla çelişen tarif:
  Ballı-Soyalı Susamlı Fırın Tavuk" → hangi yasak olduğu kullanıcıya soruldu, Pazartesi değişecek.
- Yapılan: `GEMINI_SEARCH_API_KEY` (isteğe bağlı, yalnız Google araması; ayrı bekleme listesi) ve
  `python -m app.cli check-search` (her anahtar/model için gerçek aramalı deneme). Testler +2.
- Kullanıcı Remote Control'ü kullanamadı (kredi istedi); komutları kullanıcı çalıştırıp çıktıyı
  yapıştırıyor. Sıradaki: kullanıcı sunucu .env'ine anahtarı kendisi ekler, check-search çıktısı.

## 2026-11-01 — Claude: 2–6 Kasım menüsü uygulamaya (tek seferlik yükleme)

- Kota sürerken kullanıcıya sohbette Pzt–Cum menüsü, 5 meze, tarifler ve alışveriş listesi
  hazırlandı (3 PDF gönderildi). Kullanıcı bunları uygulamada görmek istedi.
- Yapılan: app/seed/menu-2026-11-02.json (16 tarif, 5 gün, 5 meze, hafta sonu boş, onaylı) +
  app/seed_import.py + açılışta bir kez uygulama (app/main.py). Mevcut 2 Kas taslağının
  Pzt–Paz günleri ve mezeleri bu menüyle değişir; tarifler kütüphaneye onaylı yazılır.
  "Naneli Bezelye Püresi" adı bilerek: "ezme" adı meze rolüne düşüyor.
- Testler: tests/test_seed_import.py (2); tam koşu geçti. Canlı sunucuda uygulanmadı.
- Kullanıcı: Ayarlar > Sunucuyu güncelle. Uygulama "Onaylı menü"de önce içinde bulunulan
  haftayı gösterdiği için 1 Kasım gecesi eski hafta görünebilir; 2 Kasım'dan itibaren bu
  menü, tarifleri (Tarifler > Bu hafta) ve alışveriş listesi görünür.

## 2026-11-01 — Claude: 429 sürdü → aramasız yedek öneri

- Sunucu güncellendikten sonra da 9 yemekte "429 (son denenen: gemini-3.1-flash-lite)": zincirin
  tamamı (2.5-flash dahil) Google aramasında 429 verdi; günlük/dakikalık ayrıntı yoktu.
- Yapılan: Google araması kota/erişim hatasında menü araştırması aramasız sürüyor (model bilgisi,
  aynı denetimler; kaynak "Foody yapay zekâ önerisi", mesajda not). Aramasız öneri de yetmezse
  arama kotası nedeniyle birlikte söylenir, menü değişmez. Her modelin kota adları günlüğe yazılıyor.
- Değişenler: app/planner/research.py, app/agent/tools.py, app/agent/gemini_backend.py,
  tests/test_gemini_quota.py (+4), tests/test_search_provider_errors.py (bir beklenti yeni
  davranışa göre). Android/APK değişmedi.
- Kontrol: 508 Python testi geçti. Canlı Gemini çağrılmadı; gerçek kota türü doğrulanmadı.
- Sonraki: kullanıcı Sunucuyu güncelle → tekrar dene. Kesin teşhis için
  `./deploy/sunucu-gunluk.sh 300 | grep -E "agent_model_|menu_research_offline"`.

## 2026-11-01 — Claude: Google araması 429 kota hatası (yalnız sunucu)

- Kullanıcı 1.14'te "Google araması: Gemini/Google arama kotası aşıldı (429)" ekranını gönderdi;
  Cal Track'te 2.5-flash'ın iyi çalıştığını söyledi, model seçmek istemedi.
- Önce Codex'in 1.13, 1.14 ve arama hatası düzeltmesi (f6e37bd) incelendi: hepsi dalda, 497 test
  geçti, 1.14 APK yayında (759229e).
- Neden (koddan): arama zinciri 3.8-flash → iki lite; 2.5-flash yoktu; her arama isteğine
  ~26 bin karakter liste ekleniyordu ve 8 yemekte 4-8 aramalı istek art arda gidiyordu.
- Yapılan: arama önce 2.5-flash, sohbette 3.8'den sonra 2.5-flash; dakikalık 429'da bekleyip
  aynı modeli yeniden deneme, günlük 429'da 3 saat atlama; net hata mesajı; kısa istemler.
  Ayrıntı PROJE.md "Gemini kota hataları ve model sırası".
- Değişenler: app/config.py, app/agent/gemini_backend.py, app/planner/research.py,
  app/agent/daily_discovery.py, .env.example, tests/conftest.py (eski zincir testleri yeni
  yedeği görmez), yeni tests/test_gemini_quota.py (7 test). Android/APK değişmedi.
- Kontrol: 504 Python testi geçti. Canlı Gemini çağrılmadı; sunucu anahtarında 2.5-flash'ın
  ve onun arama kotasının çalıştığı doğrulanmadı. Sunucu .env'inde GEMINI_SEARCH_MODELS /
  GEMINI_BACKUP_MODEL tanımlı değilse varsayılanlar geçerli.
- Kullanıcı: Ayarlar > Sunucuyu güncelle; sonra menüde yeniden dene. Yine 429 olursa mesaj
  günlük/dakikalık ve modeli söyler; `./deploy/sunucu-gunluk.sh` ile `agent_model_*` satırları.

## 2026-11-01 — Codex: web araması hatası (kontroller sürüyor)

- Kullanıcı 1.14'te sekiz yemeği değiştirirken genel internet araştırması hatası
  gördü. Ekran görüntüsü Google/Gemini asıl nedenini göstermiyor; canlı sunucu
  günlüğü/sağlayıcı erişimi olmadan özgül neden doğrulanmadı.
- Genel mesajın asıl hatayı gizlediği ve 400 model özelliği hatasında başka
  modelin denenmediği kodda doğrulandı. Google Search/JSON desteği özelinde
  geçiş ve önbellek; kota hatasını uyumsuz yedek hatasıyla gizlememe eklendi.
- Araştırma dörder hedeflik gruplara ayrıldı; ana yemekler önce, yanlar yeni
  ana yemek bağlamıyla. Başarısızlıkta onay/menü ve kaynak denetimleri korunur.
- Hata mesajı Google araması/JSON aşamasını ve güvenli gerçek hata sınıfını
  gösterir (429 kota, 403 erişim, anahtar, ücretlendirme, model, ağ/zaman aşımı).
- Dal codex/fix-web-search-failures, temel 75d2494. APK/izin/imza değişmedi;
  kullanıcı yalnız Ayarlar > Sunucuyu güncelle yapacak.
- Kontrol: son tam Python koşusunda 497 test geçti; 15 yeni SDK sınırı/hata/grup
  regresyonu da geçti. GitHub CI bekleniyor.
- Canlı Oracle/Gemini değiştirilmedi veya çağrılmadı. Gerçek kullanıcı hatasının
  kota mı model desteği mi başka neden mi olduğu doğrulanmadı. Sonraki adım:
  CI sonrası kullanılan dala birleştir; kullanıcı sunucuyu güncelleyip dener.
  Önceki açık bakım/güvenlik işleri korunur.

## 2026-11-01 — Codex: 1.14 — internetten yeni menü (CI geçti, APK yayını sürüyor)

- Kullanıcı planı onayladı: yeni menü için internet araştırması; kütüphane geçmiş
  ve favori arşivi. Ana yemekler önce, uyumlu yanlar ve haftalık mezeler sonra.
- Dal codex/foody-1.14-web-menus, temel 3590e7c; ilk çalışan bölüm e63bbc6 ile
  GitHub'a kaydedildi. Ayrıntı PROJE.md son bölümde.
- WebMenuResearch: grounded kaynak URL + arama metnindeki ad + miktarlı malzeme/
  hazırlanış/gerekçe/rol/ev kuralı denetimi; geçmişle benzerlik ve alternatif arama.
  Arama başarısızsa eski havuza dönüş yok; aday ve plan yazımı atomik.
- Otomatik plan, sohbet plan hazırlama/kaydetme ve tekli/toplu yeni yemek aynı
  araştırmayı kullanır. Kayıtlı menü yalnız kutuphaneden=true ile açık istekte.
  Başarısız araştırma veya hatalı kayıt onaylı menüyü taslağa döndürmez.
- API/Android kaynak ve gerekçe görünümü eklendi; örnek sözleşmeler yenilendi.
  Android 1.14/15, aynı imza/paket/izinler. Menü seçim penceresi kaydırılabilir.
- Doğrulanan CI 41305574398 (2b88448): 482 Python/API testi; Android 70 test,
  0 hata, 5 canlı test atlandı; assembleRelease ve APK izin denetimi başarılı.
  Kaynak düğmesi doğru HTTPS adresiyle ACTION_VIEW gönderiyor. APK ikili
  manifesti com.foody 1.14/15; debug/testOnly yok, yedekleme ve açık HTTP kapalı.
  İzinler INTERNET + AndroidX iç imza izni. Menü ekranı incelendi; yeni Dialog
  içeriği ayrı görsel olarak yakalanmadı, metin/bağlantı davranışı testle doğrulandı.
- PR #6 kullanılan dala birleştirildi: 759229ea3033871963409c6468526ff41ac5c545.
  APK yayın akışı 41306317412 çalışıyor; henüz yayın başarısı doğrulanmadı.
- Canlı bot/sunucu/veritabanı ve gerçek Gemini/Google arama çalıştırılmadı.
  Gerçek tarif arama kalitesi/kota ve telefon kurulumu henüz doğrulanmadı.
- Sonraki adım: 41306317412 APK yayınını doğrula. Kullanıcı APK üzerine kurup Ayarlar >
  Sunucuyu güncelle yapacak ve menüyü internetten yeniden hazırlatacak.
  Önceki açık bakım/güvenlik işleri korunur.

## 2026-11-01 — Codex: 1.13 — gerçek ana yemekler ve kesilmeyen yemek adları

- Kullanıcı 1.12 taslağında siyez pilavı, köz patlıcan salatası ve mantarın ana yemek
  seçildiğini; uzun yemek adlarının üç noktayla kesildiğini bildirdi.
- 1.12'nin yayımlanmış f242f15 kaynağı üzerine çalışıldı; Claude'un günlük keşif,
  çoklu seçim ve tabak uyumu uygulaması korundu. Eski yerel Codex taslağı kullanılmadı.
- Ortak tarif rolü denetimi eklendi: yeni kayıtlar normalleştirilir; eski yanlış
  etiketler seçimde elenir. Yeni öneri ve doğrudan değiştirme ana yemek rolünü
  atlayamaz; onay/yayın geçersiz ana yemeği reddeder. Uygun tarif yokken başka
  rolden doldurma kaldırıldı. Eski hatalı menü adım adım düzeltilebilir.
- Android 1.13 / versionCode 14: ana/yan/meze adları tam ve çok satırlı; kalori ve
  yeni rozeti altta. Seçim ve uzun basma korunur. Paket/imza/manifest değiştirilmedi.
- Doğrulanan CI 41294704060 (86c214f): 463 Python/API testi geçti; Android 69 test,
  0 hata, 5 canlı test atlandı; assembleRelease ve APK izin denetimi başarılı.
  Dar 320 dp ekranda ana/yan/meze adlarının seçimde de çok satırlı ve taşmasız
  olduğu test edildi; 4_tam_yemek_adlari ve 5_tam_adlar_coklu_secim görüntüleri
  üretildi, seçim görüntüsü incelendi. Yeni 36 Python rol regresyonu da geçti.
  Yerel TestClient için ortamın ağ izni gerektiği doğrulandı. Eksik yerel snapshot
  deploy betiği tamamlandıktan sonra updater'ın 11 testi ayrıca geçti.
- PR #5 kullanılan dala birleştirildi: eb20b96c1ee6b6aa75b3d8f9c7f4b84cca8e903a.
  1.13 APK yayın akışı 41295191636 çalışıyor; tamamlandığı henüz doğrulanmadı.
- Canlı sunucu/veritabanı/bot ve gerçek Gemini değiştirilmedi veya denenmedi.
  Kullanıcı APK'yı üzerine kurup Ayarlar > Sunucuyu güncelle yapmalı; mevcut
  hatalı taslağı çoklu seçimle düzeltmeli veya yeniden oluşturmalı.
- Sıradaki adım: 41295191636 yayın işinin tamamlanmasını ve uygulama-son APK kaynağını doğrulama.
  Önceki açık bakım/güvenlik işleri korunur.

## 2026-10-31 — Claude: 1.12 — günlük 10 tarif, çoklu seçim, tabak uyumu, kararlılık

- Bağlam: kullanıcı bu dört isteği Codex'e verdi; Codex "1.12 derlendi" dedi ama kredisi bitti ve
  hiçbir şey GitHub'a gönderilmemişti (uzak dallarda en yüksek sürüm 1.11). İş 1.11
  (a3aa41f) üzerine baştan yapıldı. Codex'in yerelde kalan çalışması varsa bununla çakışabilir.
- Yapılanlar ve ayrıntı: PROJE.md "Günlük tarif keşfi, tabak uyumu, çoklu seçim, kararlılık (1.12)".
- Değişen sunucu: app/agent/daily_discovery.py (yeni), app/planner/pairing.py (yeni),
  app/agent/{tools,fresh,prompts,gemini_backend}.py, app/llm/{rule_based,gemini,openai}.py,
  app/planner/service.py (aday sözlüğüne `cuisine`), app/scheduler/weekly.py, app/api.py,
  app/main.py, app/config.py. Testler: test_pairing, test_bulk_edit, test_daily_discovery,
  test_startup (yeni); test_p0_hardening ve test_recipe_discovery yeni davranışa göre güncellendi.
- Değişen Android (1.12 / versionCode 13): Sunucu.kt (yeniden deneme, bağlantı havuzu,
  topluBaslat, gunlukKesfiBaslat), AnaViewModel (seçim, toplu işler, günlük keşif),
  MenuEkran (seçim simgesi, SecimCubugu, pencereler), MenuTablosu (seçim işaretleri, uzun
  basma), TariflerEkran (günlük keşif kartı). Testler: EkranTest'e 3 test, YenidenDenemeTest (yeni),
  GoruntuTest'e çoklu seçim görüntüsü.
- Kontroller (yerel): Python 427 test geçti. Android 68 test (5 canlı test atlandı), 0 hata;
  assembleRelease başarılı; APK manifesti com.foody 1.12/13, yalnızca INTERNET + AndroidX iç izni.
  Çoklu seçim ekran görüntüsü incelendi. Canlı sunucu, gerçek Gemini/Google arama ve telefon
  denenmedi; günlük keşfin gerçek arama kalitesi ve ücretsiz kotada çalışması doğrulanmadı.
- Yayın: uygulama.yml run 41234997331 başarılı (92c92f3); uygulama-son/foody.apk asset 696306772,
  2026-10-31T19:41:01Z, 3 515 830 bayt (yerel imzalı derlemeyle aynı boyut).
- Etkinleştirme: APK'yı üzerine kur; Ayarlar > Sunucuyu güncelle. İlk günlük keşif ertesi sabah
  çalışır ya da Tarifler > Adaylar > "Bugünün tariflerini getir".
- Açık: "5 kez bağlanamadı"nın gerçek nedeni sunucu günlüğüyle doğrulanmadı
  (`./deploy/sunucu-gunluk.sh` ile `telegram_start_failed` / yeniden başlama izlenebilir).
  Bellek (1 GB) ve bellekte tutulan işlerin yeniden başlamada kaybolması sürüyor. Önceki
  açık işler (public repodaki imza anahtarı vb.) korunur.

## 2026-10-26 — Codex: Foody ve Cal Track APK yayınları tamamlandı

- Foody PR #4 kullanılan dala birleştirildi: 23938f0d1af9670c288271d228b7a549ff612906. CI 40389966383: 407 Python/API testi ve Android test/derleme/izin denetimi başarılı. Yayın akışı 40391325049 başarılı; uygulama-son/foody.apk asset 679304272, güncelleme 2026-10-26T20:01:11Z. Android 1.11 / versionCode 12.
- Cal-Track PR #1 kullanılan claude/caltrack-android-app-RBhZu dalına birleştirildi: ab8a78cdafabbdd08aea2e617f57046e99ae9785. Kaynak CI 40390344422'de 29 test, 0 hata/atlama; imzalı APK'nın ikili manifesti com.caltrack, 1.1 / versionCode 2 doğrulandı. Son yayın 40391981791 başarılı; latest/cal-track.apk asset 679322402, güncelleme 2026-10-26T20:08:16Z.
- İki uygulamanın paketleri, imza düzenleri ve cihaz izinleri korundu; yeni cihaz izni eklenmedi. Yayımlanan Foody APK izin denetimi INTERNET + AndroidX iç imza izniyle geçti.
- Etkinleştirme: iki APK'yı eski uygulamaları silmeden üzerine kur; Foody > Ayarlar > Sunucuyu güncelle; Foody > Ayarlar > Cal Track bağlantı kodunu kopyala; Cal Track > Bugünkü yemekler > bağlantı simgesi > kodu yapıştır > Bağlan. Sonra takvimden gün, yemek, gram/adet/porsiyon ve öğün seçerek gösterilen kaloriyi aynı güne ekle.
- Canlı sunucu, kullanıcı verisi, gerçek Gemini veya fiziksel telefon değiştirilmedi/denenmedi. Kalori/gram/adet dönüşümleri tahmini olarak gösterilir. Önceki açık bakım/güvenlik işleri korunur. Sonraki somut adım kullanıcının cihazda bu kabul akışını denemesidir.
- Bu son commit yalnızca devir notudur; APK'ların yukarıda doğrulanan ürün kaynaklarını değiştirmez.


## 2026-10-26 — Codex: Cal Track bağlantısı ve yemek takvimi

- Tarihli, salt okunur Cal Track API'si eklendi. Yalnızca ilgili haftanın onaylı/yayımlanmış menüsü; günlük tarifler + haftalık mezeler; yinelenen tarifler tek satır. Eksik tarih/yanlış anahtar reddedilir, okuma veriyi değiştirmez ve model çağırmaz.
- Yönetici anahtarı paylaşılmadan Foody Ayarlar'dan `FOODYCal1.` bağlantı kodu kopyalanır (HMAC-SHA256 türetilmiş dar yetkili anahtar + HTTPS/SPKI). Bu anahtar yönetim API'sinde geçersizdir. Menü'de takvim simgesi seçilen günün aynı listesini gösterir.
- Android 1.11 / versionCode 12; imza, paket ve izinler korunur. Cal-Track'teki eş özellik 1.1'dir. Canlı sunucu ve kullanıcı veritabanları değiştirilmedi.
- Kontroller: Python sözdizimi ve diff kontrolü geçti; tarih/hafta sınırları, taslak gizliliği, yetki ayrımı ve kod paritesi testleri eklendi. Tam CI 40389966383 başarılı: Python/API 407 test geçti (5 mevcut uyarı); Android birim/ekran testleri, assembleRelease ve APK izin denetimi geçti. Test edilen ürün commit’i bd31ad4d2f3b22bd2cedfe6cc37dd104fbdb8f5a.
- Sonraki adım: kullanılan dala birleştir ve 1.11 APK yayınını doğrula; Cal Track CI/yayın sonucu henüz bekleniyor. Kullanıcı Foody'de Sunucuyu güncelle, iki APK'yı üzerine kur ve kodu Cal Track'e bir kez yapıştır. Önceki açık bakım/güvenlik işleri korunur.

Son güncelleme: **2026-10-31 — Claude**. Önce [PROJE.md](PROJE.md) dosyasını okuyun.





## 2026-10-25 — Codex: alışverişte aynı malzemeyi tek satırda toplama

- Kullanıcının 1.10 ekran görüntülerindeki farklı isimli aynı malzemeler ele alındı: dana kuşbaşı + kuşbaşı dana eti + kuşbaşı et; kuşbaşı tavuk göğsü + tavuk göğsü; adetle verilen limonun suyu + limon; doğrama/ezme notları; Türkçe/ASCII yazım ve boşluklar.
- Ortak `app/shopping/names.py` yalnızca alışveriş kimliğini normalleştirir. Kaydedilmiş tarifler ve malzemeler değiştirilmez. Servis miktarı normalleştirip porsiyona göre ölçekler; kiler eşleşmesi de aynı adları kullanır.
- Toplama kg/g ve l/ml çevriminden sonra, satın alma yuvarlamasından önce yapılır. Farklı birimler tek malzeme satırında ayrı miktarlar olarak korunur (4 adet + 14 diş sarımsak); baş/diş veya gram/adet oranı uydurulmaz. Taze/kuru, dana/kuzu, tavuk eti/tavuk suyu gibi farklı ürünler korunur. Belirsiz kuşbaşı et yalnızca listede tek açık et türü olduğunda o gruba katılır.
- Değişenler: app/shopping/{names,aggregator,units,service}.py; tests/test_shopping.py; yeni tests/test_shopping_aliases.py ve tests/test_shopping_grouped_api.py. Android kodu, APK, imza ve izinler değişmedi; API alanları aynı. Uygulama/PDF/metin aynı sunucu listesini kullanır.
- Yerel kontrol: 21 bağımsız normalleştirme/toplama testi başarılı; Python sözdizimi ve git diff --check geçti. Tam CI 40203035762 üzerinde Python/API 403 test başarılı; Android test/derleme ve izin denetimi de başarılı. PR #3 kullanılan dala birleştirildi: 789c65f0f70c7159153a29c84a1d451301b60726. Canlı veritabanı veya sunucu değiştirilmedi.
- Sonraki adım: kullanıcı Ayarlar > Sunucuyu güncelle ve Alışveriş > Yenile ile etkinleştirebilir; APK yeniden kurulmaz. Önceki açık güvenlik/bakım işleri korunur.


## 2026-10-25 — Codex: banka uygulamalarıyla uyum için APK güvenlik kontrolü

- Kullanıcının talebiyle 1.10 izin/imza düzeni yeniden kontrol edildi. Yayımlanan kaynak `4889823`; son release işinin (40200902266) izin denetimi ve yayın adımları başarılı. Yayın günlüğünde yalnızca `android.permission.INTERNET` ve `com.foody.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION` var.
- Önceden doğrulanmış imzalı 1.10 derlemesinin ikili manifesti ayrıca okundu: debuggable/testOnly bayrakları yok (varsayılan kapalı); yedekleme ve açık HTTP kapalı; dosya ve AndroidX başlangıç sağlayıcıları dışa kapalı. Kamera, depolama, erişilebilirlik, ekran üstü gösterim, SMS, rehber vb. cihaz izinleri eklenmedi. Paket com.foody; versionCode 11, versionName 1.10.
- 1.9 kaynak commit'i 7ce67cd ile yayınlanan 1.10 kaynak commit'i karşılaştırıldı: android/app/release.keystore blob'u aynı; imza yapılandırması korunuyor. Anahtar dosyasının içeriği bu kontrolde okunmadı. CI, izin listesi dışındaki izinlerde yayını durdurmayı sürdürüyor.
- Açık gerçek risk: depo public ve release imza anahtarı Git'te izleniyor (PROJE.md'de de belgelenmiş). Anahtarı sadece son commit'ten kaldırmak geçmişteki ifşayı çözmez. Güvenli anahtar saklama ve gerekiyorsa imza geçişi, mevcut cihazlara güncelleme uyumluluğu planlanarak ayrı ele alınmalı; bu kontrolde imza döndürülmedi veya cihaz kurulumu değiştirilmedi.
- Bankaların özel taramaları/gerçek banka uygulamaları cihazda denenmedi; evrensel uyum veya sıfır risk garantisi verilmez. APK, yayın dosyası ve canlı sunucu bu kontrol sırasında değiştirilmedi. Önceki açık işler korunur.


## 2026-10-25 — Codex: Foody 1.10 GitHub APK yayını tamamlandı

- Kullanıcı açıkça GitHub'daki APK'nın güncellenmesini istedi. PR #2 kontrolleri geçtikten sonra kullanılan `claude/weeklyfood-bot-review-08wbec` dalına squash ile birleştirildi: `488982310d9c33e9eb2adb290f4c03692c1b26b5`.
- Son PR kontrolü 40200440855 başarılı (Python ve Android; APK izin denetimi dahil). Ardından mevcut yayın akışı 40200902266, API sözleşmesi + Android test/derleme + izin denetimi + yayın adımlarını başarıyla tamamladı.
- `uygulama-son` sürümündeki `foody.apk` yeni dosyayla değiştirildi. Asset kimliği 675219455; güncelleme zamanı 2026-10-25T14:13:35Z. Yayın açıklaması yukarıdaki kaynak commit'ini doğruluyor. Kaynaktaki Android sürümü 1.10, versionCode 11; paket ve imza yapılandırması korundu.
- İndirme: https://github.com/mtasci89/WeeklyFoody/releases/download/uygulama-son/foody.apk . Eski uygulama silinmeden üzerine kurulabilir.
- Canlı sunucuda komut, servis yeniden başlatma veya veri değişikliği yapılmadı. Kullanıcı APK kurulumundan sonra Ayarlar > Sunucuyu güncelle ile sunucu değişikliklerini etkinleştirebilir; bu işlem henüz kullanıcı tarafından doğrulanmadı.
- Gerçek telefonda güncelleme kurulumu ve canlı Gemini davranışı doğrulanmadı. Önceki açık bakım işleri korunur.


## 2026-10-25 — Codex: APK kaynak dalına uygun menü düzenleme ve asistan kullanımı (1.10)

- Kaynak doğrulandı: yayınlanan `foody.apk`, `claude/weeklyfood-bot-review-08wbec` dalındaki `7ce67cd` sürümünden üretilmiş. `main` eski Telegram uygulamasıdır. Önceki Codex PR #1 bu nedenle telefon uygulamasını güncellemez; onun web ekranı Android ekranı değildir.
- Android menü tablosundaki `onaylanabilir` düzenleme kilidi kaldırıldı: onaylı yemek ve haftalık mezeler için de tarif/değiştir/asistana yaz/çıkar seçenekleri açılır. Onay işleminden sonra değiştirilemeyeceğini söyleyen ekran ve araç açıklamaları düzeltildi.
- Asistan önerileri sohbet başladıktan sonra da görünür; dokunmak mesajı otomatik göndermek yerine yazı alanını doldurur. Düzenlenen menü doğru Taslak bölümüne geçer ve yerel haftalık önbellek güncellenir.
- Sohbet kartı onayı Android'de güncel menüyle karşılaştırılır; API isteği isteğe bağlı `plan_id` ve `versiyon` alır, eski kartı 409 ile reddeder (eski istemciler korunur). Onaylı menü yeniden taslak yapılırken önceki kesin menü oturum bağlamına kaydedilir ve `published_at` sıfırlanır.
- Ayarlar'da uygulama sürümü ve resmi APK indirme sayfası bağlantısı; APK ile sunucu güncellemesinin ayrı olduğu açıklandı. Android 1.10 / versionCode 11, mevcut imza korunur.
- Kontroller: kaynak Python sözdizimi ve `git diff --check` geçti. CI 40199881385 üzerinde Python 379 test geçti; Android raporunda 60 test, 0 hata, 5 canlı test atlandı (55 başarılı). assembleRelease başarılı; iki yerel Android ekran görüntüsü üretildi ve Asistan görüntüsü incelendi. APK manifesti ayrıca okundu: com.foody, versionCode 11, versionName 1.10; yalnızca INTERNET ve AndroidX iç izni. APK SHA-256: 331cda9f616d49e86058a9b842d73bc4fadbe7fffb14db7f0dea342338cfcd32. Bu sonuçlar 1371258 commit’i için doğrulandı; son belge/açıklama ve CI izin denetimi eklemeleri işlevi değiştirmez. Canlı sunucu/bot/gerçek Gemini çağrılmadı, `.env` veya gerçek veritabanı değiştirilmedi.
- Sonraki adım: hazırlanan APK'yı ve kurulum adımlarını kullanıcıya ver; PR #2 gerçek Android kaynak dalını hedefler. Sunucuya dağıtım ve mevcut `uygulama-son` yayınını değiştirme yapılmadı. Önceki açık bakım işleri korunur.


## Son tamamlanan iş (Claude, 2026-10-25): "listeyi sıfırladı", 3 gün nohut, Kore tavuğu (1.9)

Kullanıcı (sinirli, "yapamazsan Codex'e vereceğim"): "Komple listeyi sıfırladı; yeni tarifler
yap deyince 3 gün nohutlu bir şey, Kore tavuğu değişmemiş." Bulunan kök nedenler:
1. Gelecek hafta (26 Eki–1 Kas) onaylanınca `active_session` bitmekte olan bu haftaya
   (19–25 Eki) düşüyordu; ajan o eski taslağı `plan_kaydet` ile baştan yazdı, uygulama da onu
   Taslak diye gösterdi.
2. `yenisiyle_degistir` her öğün için ayrı/paralel çağrılıyordu; öneriler birbirini görmediği
   için "Nohutlu Ispanaklı Frittata" ve "...Tagine" çıktı. Çeşitlilik notu yalnızca proteini
   sayıyordu (nohut yakalanmadı).
3. Ajan istenen her değişikliği yapıp yapmadığını denetlemiyordu.
Düzeltmeler:
- Araçlarda "aktif" = gelecek hafta (onaylı olsa bile), yoksa bu hafta. Onaylı menü
  düzenlenirse yeniden taslağa döner (`_reopen`, notla). `plan_kaydet`, dolu bir haftayı ancak
  `uzerine_yaz=true` ile siler; yoksa ogun_degistir/yenisiyle_degistir'e yönlendirir.
- `yenisiyle_degistir(ogunler=[...])`: tüm öğünler TEK JSON isteğinde (`build_batch_prompt`:
  öneriler birbirinden ve haftanın geri kalanından farklı ana malzemeli, `icin`/`ana_malzeme`
  alanları); seçimde ana malzeme sözcükleri (`key_words`) çakışan öneri atlanır; `FRESH_LOCK`
  ile sıralı. API `/menu/yenisi` aynı aracı tek öğünle çağırır.
- `variety_notes`: farklı yemeklerde ortak ana malzeme ("'nohut' 3 ana yemekte ...").
- İstem: "yeni tarifler"de haftayı silme, tek çağrı; cevaptan önce istenen her değişikliği
  denetle; onaylı menü değişince kullanıcıya tekrar onaylatmayı söyle.
- Uygulama 1.9 (versionCode 10): gelecek haftanın menüsü varsa bu haftanın eski taslağı
  Taslak'ta gösterilmez (`bolumSec`).
- Kontroller: pytest 377 geçti; Android 58 test geçti; assembleRelease tamam.
- **Doğrulanmadı:** gerçek Gemini ile uçtan uca (anahtar sunucuda; burada canlı çağrı yok).
- Not: 19–25 Eki taslağının eski içeriği ajan tarafından üzerine yazıldı (geri alınamaz; hafta bitti).

## Son tamamlanan iş (Claude, 2026-10-25): boş tarifler tamamlanıyor

Kullanıcı ekran görüntüsü: Tarifler > Bu hafta'da bazı tarifler boş (Brokoli Çorbası,
Mercimek Çorbası, Fırında Püreli Tavuk). Sebep: kütüphanenin çoğu eski menü Excel'inden
yalnızca adlarıyla geldi (`HistoricalMenuExcelImporter`: "ingredients can be taught later");
bu tarifler alışveriş listesine de hiçbir şey eklemiyordu.
- `app/agent/recipe_fill.py` `fill_recipes`: malzemesi olmayan tarifleri 6'şarlı tek JSON
  isteğiyle (4 kişilik, miktarlı malzeme + 3-7 adım) tamamlar, not düşer; her tarif bir kez;
  eşzamanlı istekler kilitle sıraya girer. Çağrıldığı yerler: ajanın `_ensure_nutrition`'ı
  (menüye koyarken), API `/menu/tarifler`, `/alisveris`, `/tarifler/{id}`, `/menu/onayla`,
  pazar `weekly_plan_job`.
- Kontroller: pytest 373 geçti (`tests/test_recipe_fill.py`). Uygulama değişmedi (1.8).
- **Doğrulanmadı:** gerçek Gemini'nin ürettiği tariflerin kalitesi; ilk açılışta (çok boş
  tarif varsa) birkaç saniyelik gecikme.

## Son tamamlanan iş (Claude, 2026-10-25): yasak yerine düşünen model

Kullanıcı tekrar yasağına: "Kural değil, modelin bunu düşünmesini bekliyorum, böylesi çok
aptalca!" Değişiklik (yalnızca sunucu; uygulama 1.8 aynı):
- `NO_REPEAT_MEALS` varsayılanı false: araçlar tekrar yüzünden reddetmez.
- `variety_notes` / `variety_block` (`app/agent/tools.py`): ogun_degistir, ogun_ekle,
  plan_kaydet ve plani_getir sonucuna "Çeşitlilik gözlemleri (kural değil...)" ekler; uygulamaya
  giden mesajlardan API keser.
- İstemde "## Düşünerek seç" bölümü; Gemini isteklerinde `ThinkingConfig(thinking_level=HIGH)`
  (`GEMINI_THINKING_LEVEL`), 400 "thinking" hatasında o model için ayarsız tekrar ve hatırlama.
- Kontroller: pytest 370 geçti. **Doğrulanmadı:** düşünme seviyesinin gerçek modelde cevap
  süresine etkisi (turlar uzayabilir) ve çeşitliliğe gerçek etkisi.

## Son tamamlanan iş (Claude, 2026-10-25): tekrar yasağı, yepyeni yemek, Telegram'sız onay, PDF (1.8)

Kullanıcı: "Dünyada başka yemek yok mu? 2 gün arka arkaya aynı yemek; yeni tarif diyorum hâlâ
aynı şeyler"; "taslak onaylanmadan PDF paylaşılsın"; "onaylayınca Onaylı menü'de görünmeli,
Telegram'dan gitmiş, Telegram kullanmayacağım"; "onaylı menünün tarifleri Tarifler'de, PDF
ile paylaşılsın"; "onaylı menünün alışveriş listesi Alışveriş'e gitsin, paylaşılsın".

- **Tekrar yasağı (sunucu, ajan + elle düzenleme):** aynı ana yemek haftada bir kez, hiçbir
  yemek arka arkaya iki gün (hafta geçişi dahil). `MealAgentToolset._clash`, plan_kaydet
  denetimi; ayar `NO_REPEAT_MEALS` (varsayılan açık; küçük kütüphaneli eski testlerde kapalı).
  Otomatik planlayıcıya uygulanmaz.
- **`yenisiyle_degistir` aracı** (`app/agent/fresh.py`): kütüphane + bu hafta + son 4 haftanın
  yemeklerini ve ev kurallarını vererek tek JSON isteğiyle 3 farklı mutfaktan tarifli öneri
  alır; kütüphanede olmayan ve kurala uyan ilkini aday kaydedip `ogun_degistir` ile koyar.
  API `POST /menu/yenisi`; uygulamada yemeğe dokun → "Yerine yepyeni bir yemek bul" (sohbetsiz).
  Web araması yok (yapılandırılmış JSON ile birlikte kullanılamıyor); model bilgisinden.
- **Telegram'sız:** `TELEGRAM_MENU_MESSAGES=false` (varsayılan): onay (uygulama ve ajan),
  pazar taslağı ve keşif mesajları Telegram'a gitmez. Bağlantı kodu/güncelleme bildirimi sürer.
- **Uygulama 1.8 (versionCode 9):** Taslak/Onaylı bölümleri uygulamada `bu_hafta` +
  `gelecek_hafta` menülerinden seçilir (`bolumSec`; eski sunucuyla da çalışır — kullanıcının
  ekranında eski sunucu "onayli"yi tanımadığı için taslak görünüyordu). Onaydan sonra Onaylı
  menü açılır. Menü, tarifler (Tarifler > "Bu hafta", `GET /menu/tarifler`) ve alışveriş
  listesi PDF olarak paylaşılır (`ui/Pdf.kt`, PdfDocument + FileProvider `cache/pdf`, izin yok).
  Alışveriş onaylı menüyü (yoksa taslağı) izler ve kaynağını yazar.
- **Kontroller:** pytest 365 geçti; Android 58 test (5 canlı atlandı) geçti.
- **Doğrulanmadı:** PDF dosyasının cihazda yazılması (Robolectric PdfDocument'i taklit etmiyor;
  içerik satırları test edildi); gerçek Gemini'nin `yenisiyle_degistir` önerilerinin kalitesi.
- **Sıradaki adım:** kullanıcı `/guncelle` (ya da Ayarlar) + 1.8 APK.

## Son tamamlanan iş (Claude, 2026-10-24): "Bunu anlayamadım" düşmeleri, ** işaretleri (1.7)

Kullanıcı ekran görüntüsü: "pancarı da değiştirelim son olarak" -> kırmızı "Bunu anlayamadım".
Kod incelemesi: bu metin anlama hatası değil; Gemini boş aday döndürünce (araç sonucundan
sonra ara sıra, MALFORMED_FUNCTION_CALL vb.) ya da adım sınırına (12) gelince
`_finish` boş metni "anlayamadım" yapıyordu. Sunucu günlüğü görülmedi; hangisi olduğu
doğrulanmadı.

- `gemini_backend.run_turn`: boş aday / yalnızca düşünce parçası -> en fazla 2 kez "(Sistem
  notu) ..." ile dürtme; adım sınırında araçsız (`FunctionCallingConfig(mode="NONE")`) son
  istekle özet. `runner._finish`: metin yine boşsa ama plan değiştiyse "Taslağı güncelledim"
  (ok=True, uygulama Taslak'a geçer); değişmediyse dürüst "model boş döndü" mesajı.
- İstem: kısa takip mesajlarını ("pancarı da", "onu da çıkar") konuşma + plandan anla;
  uygulama kanalında düz metin (** yok). Uygulama 1.7: `sadeMarkdown` ** kalın gösterir.
- Kontroller: pytest 352 geçti; Android 53 test (5 canlı atlandı) geçti; assembleRelease tamam.

## Son tamamlanan iş (Claude, 2026-10-24): Menü > Taslak bölümü (uygulama 1.6)

Kullanıcı (1.5 kurulu, sunucu güncel): "Taslağı her değişiklik sonrası bu tabloda görmek
istiyorum; menü içine Taslak bölümü yap, şu an hiçbir yerde göremiyorum."

- Sunucu: `/menu`, `/menu/onayla` için `hafta=taslak|onayli` (`draft_session`,
  `approved_session` in `app/api.py`); test `test_app_sections_draft_and_approved`.
- Uygulama 1.6 (versionCode 7): Menü sekmesi "Taslak" / "Onaylı menü"; asistan taslağı
  değiştirince otomatik Taslak'a geçiş + "Son değişiklik" kutusu + vurgu; elle düzenlemede
  de aynı kutu. Alışveriş listesi "aktif" haftayı izler (bölümden bağımsız).
- Düzeltme: uygulama düzenleme uçlarına "taslak" gönderiyordu (sunucu bunu kabul etmez);
  artık planın kendi haftası gider.
- Kontroller: Android testleri geçti (EkranTest 14, MetinTest 7), pytest 349 geçti;
  Robolectric ekran görüntüsü gözle kontrol edildi.
- Sıradaki adım: kullanıcı sunucuyu `/guncelle` ile güncelleyip 1.6'yı kursun.

## Son tamamlanan iş (Claude, 2026-10-24): haftalık meze listesi, asistan ana ekran (1.5)

Kullanıcı 1.4'ü beğenmedi: asistan menünün altında küçük kalıyordu, değişiklikler ekrandaki
menüye yansımıyordu, "mezeleri öğünlere ekleme" (= EKLEME) ve "mezeler günlere bölünmesin"
istekleri yapılamıyordu. Not: önceki turda "ekleme" yanlışlıkla "ekle" diye okunmuştu.
İki tasarım taslağı (claude.ai artifact) reddedildi; kullanıcı "asistan ön planda" ve
"menü tek bakışta" seçti.

- **Sunucu:** haftalık meze listesi, `ogun_ekle`/`ogun_cikar`, tarihten hafta bulma,
  `hafta` parametresi, sohbet cevabında `menu` + `degisiklikler`, uygulama kanalı istemi.
  Ayrıntı: PROJE.md > Haftalık meze listesi.
- **Uygulama 1.5 (versionCode 6):** Asistan ana ekran (tam ekran sohbet; plan değişince
  "Değişenler" + kompakt hafta tablosu kartı, Menüyü aç / Onayla). Menü sekmesi tek bakışta
  tablo + haftalık mezeler; yemeğe dokun → tarif / asistan yenilikçi koysun / asistana yaz /
  listeden değiştir / güne ekle / çıkar. Yeni dosyalar `ui/MenuTablosu.kt`, `ui/Asistan.kt`
  (yeniden yazıldı), `ui/GoruntuTest.kt` (yalnızca `GORUNTU` ortam değişkeniyle çalışır).
- **Kontroller:** `pytest -q` 348 geçti; Android `testDebugUnitTest` 50 test (5 canlı test
  atlandı) geçti; `assembleRelease` başarılı; ekran görüntüleri Robolectric ile çizilip
  gözle kontrol edildi.
- **Doğrulanmadı:** gerçek Gemini'nin yeni araçları (ogun_ekle/ogun_cikar) doğru seçmesi.
- **Kullanıcıya not:** sunucudaki mevcut taslak eski biçimde (günlerde meze) kalır; asistana
  "gelecek haftanın menüsünü yeniden hazırla" demek ya da pazar planını beklemek gerekir.
  Eski "her güne tek meze" gibi bir kural varsa Kurallar'dan silinmeli.

## Son tamamlanan iş (Claude, 2026-10-24): haftalık yeni yemekler + asistan menünün içinde

Kullanıcı: "Asistanla da olsa tarif listesinden dışarı çıkmıyor, her hafta sıradışı şeyler
de eklesin; menü ayrı sekme olunca güzel olmadı, asistan menüye gömülü olsun." Ardından:
"Haftalık menü otomatik gelsin; x, y, z olmamış daha yenilikçi şeyler ekle deyince tariflere
de internetteki sıradışı tariflere de bakıp öneride bulunsun, kuralları baz alsın."

- **Sunucu:** adaylar menüye "yeni yemek" olarak girebilir (`plan_kaydet`, `ogun_degistir`;
  pasifler hâlâ giremez). `WEEKLY_NEW_DISHES=2` + ev kuralı ("her hafta 3 sıradışı yemek
  olsun" / "yeni yemek ekleme"). Pazar otomatik planı denenmemiş adayları yerleştirir
  (`app/planner/novelty.py`), yine eksikse ajan internetten bulup ekler. İstemde "bunlar
  olmamış, daha yenilikçi koy" akışı (kütüphane + zorunlu web araması + kurallar). Menü
  JSON'unda `yeni`, Telegram'da "✨ yeni". Ayrıntı: PROJE.md > Haftalık yeni yemekler.
- **Uygulama 1.4 (versionCode 5):** alt menü 4 sekme (Menü, Alışveriş, Tarifler, Kurallar);
  asistan Menü ekranının altında (`ui/Asistan.kt`: panel, seçim çubuğu, yazı alanı). Öğüne
  dokununca seçilir → "Daha yenilikçi bir şey koy" / "Listeden seç" / yaz; giden mesaj seçili
  yemekleri tarih+slotla taşır (`seciliMesaj`). Tarif kitabı simgesi tarifi açar.
- **Değişen dosyalar:** app/agent/{prompts,tools}.py, app/memory/rules.py, app/config.py,
  app/planner/{novelty,service}.py, app/scheduler/weekly.py, app/api.py, app/formatting.py,
  tests/test_new_dishes.py (yeni), tests/test_agent_tools.py, Android ui/* + Modeller.kt +
  testler + örnek JSON'lar, belgeler.
- **Kontroller:** `pytest -q` → 326 geçti. Android `testDebugUnitTest` geçti (EkranTest 12,
  MetinTest 4, ModelTest 8…), `assembleRelease` başarılı. Ekran görüntüsü Robolectric'te
  çizilip gözle kontrol edildi (menü + asistan paneli, seçim çubuğu).
- **Doğrulanmadı:** gerçek Gemini'nin "daha yenilikçi" isteğinde gerçekten web araması
  yapıp kurala uygun yemek koyması; pazar işinde ajan yedeğinin gerçek süresi.
- **Sıradaki adım:** kullanıcı sunucuyu güncellesin (telefondan `/guncelle` ya da uygulamada
  Ayarlar → Sunucuyu güncelle; bu özellik henüz kurulmadıysa bir kez bilgisayardan
  `./deploy/sunucu-guncelle.sh`), 1.4 APK'yı kursun, bir taslakta yemek seçip denesin.

## Son tamamlanan iş (Claude, 2026-10-24): sunucuyu telefondan güncelleme

Kullanıcı telefondaydı ve sunucuyu güncelleyemedi (SSH anahtarı Mac'te). Artık:
Telegram `/guncelle`, `/surum`; uygulama 1.3 Ayarlar → "Sunucuyu güncelle" (sürüm de görünür);
API `POST /api/v1/guncelle`, `/durum`'da `surum`, `aciklama`, `guncelleniyor`.
Ayrıntı PROJE.md > Canlı ortam. Testler: `tests/test_updater.py` betiği gerçek git
depolarıyla, sahte python/sudo ile çalıştırır (zaten güncel / güncelle+etiketle+yeniden başlat /
`git pull` hatası → bildir, yeniden başlatma yok). `pytest` 306 geçti, Android testleri geçti.

**Doğrulanmadı (ilk gerçek kullanımda görülecek):** sunucuda `sudo -n systemd-run` ve
servis içinden sudo'nun çalışması. Bu özelliğin sunucuya ilk kurulumu için bir kez
bilgisayardan `./deploy/sunucu-guncelle.sh` gerekiyor (kullanıcıya söylendi).

## Son tamamlanan iş (Claude, 2026-10-24): uzun asistan işleri arka planda

- **Sorun (kullanıcı ekran görüntüsü):** mobil veride uzun bir meze listesi fotoğrafıyla
  "bunları mezelere ekle" → uygulamada "Sunucuya ulaşılamadı". Sunucu günlüğü görülmedi;
  en olası sebep: tek bir uzun bekleyen HTTPS isteği (dakikalarca veri akmıyor) mobil
  operatör / Honor arka plan kısıtlaması yüzünden kopuyor, sunucu ise işi bitiriyor.
- **Düzeltme:** API'ye arka plan işleri: `POST /sohbet/baslat`, `POST /kesif/baslat` →
  `{"is": id}`, `GET /is/{id}` → `calisiyor|bitti|hata`. İş bellekte (1 saat), süre sınırı
  `AGENT_JOB_TIMEOUT_SECONDS=600`. Eski `POST /sohbet` (uygulama 1.1 için) duruyor.
  Uygulama 1.2: `IsBekleyici` işi başlatır, 2,5 sn'de bir sorar, ağ hatasında sessizce
  yeniden dener (12 dk'ya kadar), sunucu eskiyse (404) eski yola düşer; geçen süreyi gösterir.
- Ayrıca: `AGENT_MAX_TOKENS` 8000 → 16000 (toplu tarif ekleme uzun cevap), istek zaman aşımı
  60 → 90 sn.
- Kontroller: `pytest` 290 geçti; Android testleri geçti (`IsBekleyiciTest`: kopma, eski
  sunucu, kayıp iş, süre aşımı); `CanliSunucuTest` 5/5 (gerçek istemci ↔ gerçek HTTPS API,
  6 sn'lik iş sorularak alındı).
- **Doğrulanmadı:** sunucu günlüğüyle asıl kopma sebebi; gerçek Gemini'nin uzun listeyi
  600 sn içinde bitirmesi.

## Son tamamlanan iş (Claude, 2026-10-24): asistana görsel, her şey asistanla

Kullanıcı: "AI asistana görüntü ekleme getir (yemek listesini fotoğraflayıp 'bunları
database'e ekle' diyeceğim); her şeyi asistanla yapmak istiyorum."

- **Görsel:** `MealPlannerAgent.reply(..., images=[Gorsel(mime, data)])`; Gemini'ye satır içi
  parça, Claude'a base64 görsel bloğu. Geçmişe bayt değil "[N görsel eklenmişti]" notu.
  API `/sohbet` `gorseller` (en fazla 4, tür ve base64 denetimi); Telegram'da fotoğraf ve
  görsel dosyası `handlers.photo` ile asistana gider. İstemde görsel bölümü (liste → tarif_ara,
  yoksa tarif_ekle, "ekle" dendiyse tarif_onayla; tarif sayfası → okunduğu gibi kaydet).
- **Eksik araçlar:** `menuyu_onayla` (yalnızca kullanıcı o mesajda açıkça isterse; Telegram
  varsa alıcılara gönderir — eskiden ajanın bu yetkisi yoktu, kullanıcı istedi) ve `kiler`.
- **Uygulama 1.1:** Asistan'da 📷 düğmesi (galeriden seç / fotoğraf çek), önizleme ve
  silme, metinsiz gönderme. Fotoğraf 1600 px JPEG'e küçültülür. Yeni izin yok (PROJE.md).
- Kontroller: `pytest -q` → **285 geçti**; Android `testDebugUnitTest` geçti (görsel ölçek,
  gövde biçimi, ekran akışı); `CanliSunucuTest` 4/4 — gerçek istemciden 200 KB görsel gerçek
  HTTPS API'ye bozulmadan (SHA-256 aynı) ulaştı; release APK izinleri yalnızca INTERNET.
- **Doğrulanmadı:** gerçek Gemini'nin gerçek bir liste fotoğrafını okuyup tarifleri eklemesi;
  telefonda kamera akışı. Sunucuya kurulum: `./deploy/sunucu-guncelle.sh`.

## Son tamamlanan iş (Claude, 2026-10-19): Foody Android uygulaması

Kullanıcı: "Bu Telegram'da olmuyor, app haline getir; Financia ve Cal-Track'i baz al."
Financia (`mtasci89/Financia`, `android/`) ve Cal-Track incelendi; Financia'nın yapısı,
teması, derleme ayarları, imza/CI düzeni ve **yalnızca INTERNET izni** kuralı alındı.
Fark: veri ve ajan sunucuda kaldı, uygulama HTTPS API'nin ince istemcisi.

- Sunucu: `app/api.py` (JSON API, bearer anahtar), `app/api_tls.py` (sertifika, SPKI pini,
  `FOODY1.` kodu, `.env` güncelleme), `app/main.py` API'yi TLS ile ayrı uvicorn sunucusunda
  başlatır (eksik ayar botu durdurmaz, günlüğe `app_api_not_started` yazar), CLI
  `uygulama-hazirla`, Telegram `/uygulama`. Ayarlar: `APP_API_*` (`.env.example`).
- Uygulama: `android/` (paket `com.foody`, ad "Foody"); ekranlar Menü, Alışveriş, Asistan,
  Tarifler (+detay), Kurallar, Ayarlar. Ayrıntı PROJE.md > Foody uygulaması.
- CI: `.github/workflows/uygulama.yml` (sözleşme + API testleri → Android testleri + APK →
  izin denetimi → `uygulama-son` sürümü).
- Kurulum betiği: `deploy/uygulama-ac.sh` (güncelle → anahtar/sertifika → firewalld 8443 →
  yeniden başlat → dışarıdan dene; ulaşılamazsa Oracle VCN kuralını tarif eder).

**Kontroller:** `pytest -q` → **274 geçti** (16 API + 11 sözleşme testi dahil); yerel HTTPS +
`curl --pinnedpubkey` (doğru pin 200, yanlış pin ve düz HTTP red); Android
`testDebugUnitTest` **21 geçti**; `assembleRelease` 3 MB imzalı APK, `aapt2` izinleri yalnızca
INTERNET (+ AndroidX iç izni); `CanliSunucuTest` gerçek Kotlin istemcisi ↔ gerçek Python HTTPS
API (3/3: veri okundu, yanlış pin ve yanlış anahtar reddedildi).

**Doğrulanmadı:** gerçek telefonda kurulum ve kullanım; Oracle'da 8443'ün dışarıya açık
olduğu (VCN kuralı kullanıcının işi olabilir); CI'nın GitHub'da ilk koşusu (push sonrası bakılacak).

**Durum (2026-10-24, kullanıcının çıktısıyla doğrulandı):** `./deploy/uygulama-ac.sh` çalıştı:
anahtar ve sertifika üretildi, firewalld'da 8443 açık, `app_api_started host=0.0.0.0 port=8443`,
sunucu içinden istek 401 (beklenen). Mac'ten internet üzerinden istek **000 (ulaşılamadı)**:
Oracle VCN güvenlik listesinde (ya da NSG'de) 8443 giriş kuralı eksik; kullanıcı ekleyecek.
Kullanıcı kuralı ekledi ve dışarıdan erişimin çalıştığını bildirdi ("oldu"). Telefonda APK
kurulumu ve `/uygulama` ile bağlanma henüz doğrulanmadı.

**Sıradaki adım:** kullanıcı Mac'te `git pull` → `./deploy/uygulama-ac.sh`; gerekirse Oracle
VCN'de 8443 giriş kuralı; GitHub Releases'tan `foody.apk` kur; Telegram `/uygulama` kodunu
Ayarlar'a yapıştır.

## Son tamamlanan iş (Claude + kullanıcı, 2026-10-15): bot Oracle sunucusuna taşındı

**Doğrulandı (kullanıcının çalıştırdığı komut çıktılarıyla):** `@weeklyfoodybot`
artık Oracle sunucusunda çalışıyor; Mac'teki bot kapatıldı ve **bir daha
başlatılmamalı** (aynı anahtarla iki polling çakışır).

- Sunucu: Oracle Linux 9.8, 1 GB RAM, SELinux **Enforcing**. Kullanıcı `opc`,
  bağlantı bilgisi README'deki SSH tüneli satırında. Kod
  `/home/opc/WeeklyFoody`, dal `claude/weeklyfood-bot-review-08wbec` (upstream
  izli), Python 3.11 sanal ortamı `.venv`.
- Servis: `weeklyfoody.service`; ek ayar
  `/etc/systemd/system/weeklyfoody.service.d/override.conf` →
  `ExecStart=/home/opc/WeeklyFoody/.venv/bin/python -m app.cli run`,
  `Restart=always`, `RestartSec=15`; `enable` edildi (sunucu açılınca başlar).
- **SELinux tuzağı:** servis ev klasöründeki `.venv/bin/python`'u `203/EXEC
  Permission denied` ile çalıştıramadı. Çözüm: `sudo chcon -R -h -t bin_t
  .venv/bin`. `chcon` kalıcı değildir; `.venv` yeniden kurulursa ya da sistem
  yeniden etiketlenirse tekrar gerekir (güncelleme betiği her seferinde yapar).
- Veri: Mac'teki `.env` ve `data/mealplanner.db` kopyalandı. Sunucunun eski
  verisi (eski bot `@lez_zet_bot`, 180 tarif) ve eski `.env`:
  `~/yedek-20261015-1358/` (sunucuda). Eski `.venv` `.venv.eski-*` olarak duruyor.
- `check-agent` (14:02): `gemini-3.8-flash` KOTA DOLU, `3.5-flash-lite` ve
  `3.1-flash-lite` çalışıyor; bot yedekle cevap veriyor.
- Web paneli açık ama yalnızca `127.0.0.1:8000`; erişim SSH tüneliyle (README).
- İkinci "Scheduler started" satırı python-telegram-bot JobQueue'sunun boş
  zamanlayıcısı; görevler tek kez çalışır.
- **Güncelleme:** Mac'te `./deploy/sunucu-guncelle.sh` (DB yedeği →
  `git pull --ff-only` → pip → `chcon` → restart → durum). Günlük:
  `./deploy/sunucu-gunluk.sh [satır]`. Yedekler `~/yedekler/`, 30 günden eskisi silinir.

**Açık işler:** dal `main`'e birleştirilince sunucu `main`'e geçirilmeli;
düzenli (günlük) DB yedeği yok, yalnızca güncellemede alınıyor; Telegram ve
Gemini anahtarlarının yenilendiği doğrulanmadı.

## Son tamamlanan iş (Claude, 2026-10-15): kalori, alışveriş listesi, yeni tarifler

- **Sorun (kullanıcı ekran görüntüsü):** "kalorileri yaz, kural olarak ekle"
  isteğine ajan (büyük ihtimalle yedek model) **ters** kural ekledi: "Her akşam
  bir kişinin toplam kalorisi yazılmasın". Kalori hiç gösterilmedi; tariflerde
  değer de yoktu. Kullanıcının DB'sinde bu yanlış kural duruyor; kullanıcı
  `/kural_sil` ile silmeli.
- **Kural tanıma (`app/memory/rules.py`):** serbest "kalori ... yaz/göster"
  yazımları gösterim kuralı (olumsuzlar hariç); "Bir kişi için bir öğün 1000
  kaloriyi geçmesin" ve "Her akşam 3 farklı yemek olsun" artık denetlenen kural.
- **Otomatik tahmin (`app/agent/nutrition.py`):** `NutritionEstimator` eksik
  kalori/proteini tek JSON istekle (`GeminiBackend.generate_json`, model
  zinciriyle) tahmin eder, `estimated=True` kaydeder, elle girileni ezmez.
  Ajan araçları (`plan_kaydet`, `ogun_degistir`, `plani_getir`), `/menu`,
  `/regenerate` ve haftalık plan kural varsa bunu çağırır (`fill_for_rules`;
  kalori sınırı varsa otomatik planlayıcı için tüm kütüphane).
- **Özeti sistem ekler:** ajan turu planı okuduysa/değiştirdiyse
  (`AgentReply.plan_session_id`) ve gösterim kuralı varsa `calorie_summary`
  cevabın altına eklenir (`app/bot/handlers.py::_agent_turn`).
- **Alışveriş listesi:** miktarlar alınabilir değere yukarı yuvarlanır (350 g,
  1 adet, 1,5 yemek kaşığı; ondalık virgül), miktarsız tekrarlar düşer,
  kategori kelime başında eşleşir (ketçap artık "Et" değil) ve her seferinde
  güncel kuralla hesaplanır. `tarif_detay` kişi sayısına göre ölçekler.
- **Yeni tarifler:** istem artık ajanın önerdiği her kütüphane dışı yemeği aynı
  turda `tarif_ekle` ile aday kaydetmesini, kullanıcı beğenince
  `tarif_onayla` ile onaylamasını ister; kuralı tersine çevirmeyi açıkça yasaklar.
- Testler: `pytest -q` → **246 geçti**. Canlı Gemini ile denenmedi.

## Son tamamlanan iş (Claude, 2026-10-15): zaman aşımı ve web'de tarif keşfi

- **Sorun (kullanıcı logu):** "haftalık yemek listesi oluştur" turu
  `gemini-3.8-flash`'ta 90 sn bekleyip `504 DEADLINE_EXCEEDED` aldı; SDK aynı
  modeli 504'te tekrar denediği için bir 90 sn daha gidiyordu → tur zaman aşımı.
- **Düzeltme (`app/agent/gemini_backend.py`, `app/config.py`):** SDK artık
  yalnızca 500'ü tekrar dener (504 zincirde sonraki modele geçer); meşgul/zaman
  aşımı/kota veren model `COOLDOWN_SECONDS` boyunca **sonraki turların başında**
  atlanır (tur ortasında model değiştirilmez: `ModelCursor.started`); istek
  zaman aşımı 90 → 60 sn.
- **Keşif artık web'de:** `/discover <konu>`, haftalık zamanlanmış keşif ve
  `python -m app.cli discover-now` ajan + web araması (`discovery_prompt`)
  kullanıyor; bulunanlar kaynağıyla ADAY kaydedilir. Ajan yoksa eski
  (modelden fikir isteyen) yol çalışır. Haftalık sonuç yöneticinin sohbet
  geçmişine düşer, "şunu onayla" diye cevap verilebilir.
- Testler: `pytest -q` → **218 geçti**; `pyflakes` temiz.
  Canlı Gemini ile denenmedi.

## Son tamamlanan iş (Claude): iki kural çalışmasının birleştirilmesi

Aynı istek ("kurallarımı bir yerde yazayım") Claude ve Codex tarafından paralel
ve farklı biçimde yapılmıştı. `codex/telegram-rules` dalı
`claude/weeklyfood-bot-review-08wbec` dalına birleştirildi; tek kayıt kaynağı
Codex'in tasarımı oldu:

- **Kurallar:** yalnızca `preferences` tablosu + `app/memory/rules.py`
  (`MealRules`). Claude'un ayrı `house_rules` tablosu/belgesi kaldırıldı.
  `app/agent/rules.py` artık yalnızca Telegram komutları ve ajan araçları için
  `PreferenceService` üzerine ince bir giriş (`HouseRules`).
- **Besin değeri:** yalnızca `recipe_nutrition` tablosu. Claude'un
  `recipes.calories_per_serving/protein_g_per_serving` sütunları ve
  `ensure_columns` kaldırıldı (hiçbir canlı ortama gitmemişti).
- **Telegram (modelsiz):** `/kurallar` (liste + sistemin neyi denetlediği),
  `/kural_ekle`, `/kural_sil <no|ifade>`, `/kurallari_yaz` (tüm listeyi yaz;
  geçersiz/çelişen girişte liste değişmez).
- **Ajan araçları:** `kurallari_goster`, `kural_ekle`, `kural_sil`,
  `besin_degeri_kaydet`. Son araç eksik değerleri `estimated=True`,
  kaynak "ajan tahmini" olarak yazar; `estimated=False` (elle girilmiş) kaydın
  üzerine yazmaz. Codex isteminin "eksik sayıları tahmin etme" kuralı bu
  araçla değiştirildi: tahmin serbest ama tahmin olarak işaretli.
- **Davranış değişikliği:** yemek sayısı kuralında ajan planında (ve onayda)
  tamamen boş gün serbest ("pazar dışarıdayız"); yazılan her öğün kurala uymak
  zorunda. Otomatik planlayıcı yine her günü doldurur (`PlanValidator`).
  Kullanıcı daha önce "sistem izin vermiyor" katılığından şikâyet etmişti.
- `PreferenceService.delete("")` artık hiçbir şey silmiyor (önce en yeni
  kuralı sessizce pasifleştiriyordu).
- Kontrol: `pytest -q` → **213 geçti**; `pyflakes app tests` temiz
  (`tests/test_meal_rules.py`deki bilinçli `toolset` fikstür içe aktarımı hariç).
  Canlı Telegram/Gemini ve Oracle sunucusu bu işte denenmedi.

## Sıradaki adım

1. Kullanıcı Mac'te bu dalı çekmeli. Yerelde commit edilmemiş Codex
   değişiklikleri artık bu dalda; `dist/` Git dışında bırakıldı (Python
   uygulamasıyla ilişkisi yok, eski React derlemesi gibi görünüyor).
2. Oracle sunucusuna dağıtım: veritabanı yedeği → dalı çek →
   `pip install -r requirements.txt` → `.env` Gemini ayarları → servisi yeniden
   başlat → `python -m app.cli check-agent`. Aynı bot anahtarıyla Mac'teki bot
   kapatılmalı.
3. **Doğrulandı (kullanıcı, 2026-10-15):** kullanıcının telefonda kullandığı tek
   bot `@weeklyfoodybot` ve **Mac'te** çalışıyor (Mac'teki bot durunca cevap
   vermiyor). Oracle sunucusundaki eski kurulum başka bir bot anahtarı
   kullanıyor. Karar: `@weeklyfoodybot` sunucuya taşınacak; sunucu `.env`'deki
   Telegram anahtarı Mac'teki anahtarla değiştirilecek (değer gösterilmeden).
   Kullanıcının BotFather'da iki botu var: `@weeklyfoodybot` (WeeklyFoody) ve
   `@lez_zet_bot` (Lez). Sunucudaki eski kurulumun `@lez_zet_bot` olduğu
   kullanıcının tahmini — **doğrulanmadı** (sunucuda getMe ile kontrol edilmeli).
   `@lez_zet_bot` 26 Ağustos'taki ve 15 Ekim'deki `/start`'a hiç cevap vermedi:
   sunucudaki servis bu anahtarla çalışmıyor ya da hata veriyor. Sunucuda
   servis durumu ve günlüğü incelenmeli; plan değişmez (sunucuya
   `@weeklyfoodybot` anahtarı konacak).
   **Karar (kullanıcı):** Mac'teki bot ve verisi esas; sunucuya Mac'teki
   veritabanı taşınacak. Sunucudaki 180 tarif yalnızca başlangıç yönelimi —
   yedeklenip saklanacak, gerekirse sonra ayrıca içe aktarılır. Sıra: önce Mac
   birleşik dalda denenir, sonra aynı kod + Mac `.env` + Mac veritabanı sunucuya. Sunucu bot başladıktan sonra Mac'teki bot kalıcı kapatılmalı
   (aynı anahtarla iki bot polling çakışması yapar).

---

## Önceki iş (Codex)

Kullanıcının “kurallarımı bir yerde yazayım ve her seferinde tekrar söylemeyeyim”
talebi uygulandı. Ortak çalışma düzeni önceki işte kurulmuştu; kullanıcı bu
sonraki işte ürün kodu geliştirmesini açıkça yetkilendirdi. Claude ile devam
edebilmek için mevcut servisler genişletildi, yeni bağımlılık eklenmedi.

Tamamlanan küçük işler:

1. **Kalıcı kurallar:** mevcut `preferences` tablosu üzerinde metin editörü,
   güncelleme/silme, eski form kontrolü ve ortak yorumlama/denetim katmanı.
2. **Menüye uygulama:** otomatik planlama, ajan araçları, revizyon, onay ve
   yayınlama aynı yasak/yemek sayısı/kalori kurallarını denetliyor. Geçersiz
   revizyonun kısmen kaydedilmesi engellendi. Ajan bağlamı her turda kayıtlı
   kuralları okuyor; tanınmayan metin için otomatik denetim varmış gibi davranmıyor.
3. **Besin değerleri:** porsiyon başına kalori/protein, kaynak ve tahmin durumu;
   panelden düzenleme, YAML/JSON içe aktarma, menüde gösterim ve öğün toplamı.
   Kalori sınırında eksik veri açık hata oluşturuyor. Protein isteği aday
   puanını etkiliyor. Uzayan Telegram menüleri parçalara ayrılıyor.
4. **Kontroller ve devir:** 31 yeni regresyon testi, toplam 193 başarılı test;
   örnek verilerle tarayıcıda masaüstü görünümü incelendi. Kullanım ve şema
   davranışı README, PROJE ve veritabanı notuna işlendi.

Bu özellik yerel kaynakta hazırdır. **Canlı bot yeniden başlatılmadı, kişisel
`.env`/veritabanı değiştirilmedi, kullanıcı adına kural etkinleştirilmedi,
commit/push/dağıtım yapılmadı.** Geçici test/önizleme verileri gerçek veriler değildir.

## Kullanıcı deneyimi ve kapsam

- Panelde **Yemek Kurallarım** (`/preferences`): her satıra bir kural;
  satır düzenleme/değiştirme/silme. Telegram tercih komutları aynı kayıtları kullanır.
- Desteklenen örnekler: `Balık kullanma`, `Her öğünde 3 farklı yemek olsun`,
  `Kalorilerini de yaz yanına`, `Kişi başı öğün en fazla 1000 kcal`,
  `Protein ağırlıklı olsun`. Bunlar canlı tercihlere yazılmadı.
- “3 farklı yemek” için kapsam soruldu; ek yanıt gelmediği için başlangıçta
  belirtilen **her öğünde üç farklı tarif** varsayımı uygulandı ve panelde
  açıklandı. Otomatik şablon üç yemekte ana + meze/salata + yan; sayı 1–6.
- Kayıtlı kesin kurallar ajanın esnek gün şeklinden önceliklidir. Sayı kuralı
  varken yapılandırılmış her gün/öğünde sayı denetlenir; istisna için kural
  düzenlenmelidir. Önceden var olan taslak kendiliğinden değişmez; yeni kurala
  aykırıysa onay/yayın engellenir.
- `Tercih:` öneki yumuşak tercih olarak korunur. Genel doğal dilin tamamı
  otomatik kısıta çevrilmez; tanınmayan kurallar saklanır ve “yalnızca ajana
  iletilir, otomatik denetim yok” olarak gösterilir. Balık türleri ve yaygın
  Türkçe ekler desteklenir; sınırsız bir gıda ontolojisi yoktur.
- Kalori sınırı her yemekten bir porsiyonun **kişi başı** toplamıdır; aile kişi
  sayısıyla çarpılmaz. Kaynak/tahmin durumu korunur. Eksik veri sıfır değildir;
  değerler uydurulmaz. Kontrol kayıtlı değerlere dayanır, gerçek besin ölçümü
  garantisi değildir. Protein gramı yoksa yalnızca kaynak türüyle nitel puan
  verilir; sayısal protein hedefi sağlandığı iddia edilmez.
- Kalori/yemek sayısı için kural tabanlı yedek planlayıcı aday havuzunda sınırlı
  arama yapar; çözüm bulamazsa veya arama sınırına ulaşırsa açık hata döner.
- Panel varsayılan olarak hâlâ kapalıdır; mevcut panel ayarları geçerlidir.
  Panel token'ı artık kural ve besin değeri yazma yetkisi de verir. Formlar
  token/CSRF doğrulaması ve eski form kontrolü içerir; özel yanıtlar önbelleğe alınmaz.

## Değişen dosyalar

| Alan | Dosyalar |
| --- | --- |
| Ortak kurallar | `app/memory/rules.py` (yeni), `app/memory/preferences.py` |
| Besin değeri kaydı | `app/recipes/nutrition.py` (yeni), `app/db/models.py`, `app/recipes/importer.py`, `app/recipes/service.py` |
| Planlama/denetim | `app/planner/candidate_selector.py`, `scorer.py`, `validator.py`, `service.py`, `revision.py`; `app/llm/rule_based.py` |
| Ajan ve kullanıcı akışı | `app/agent/tools.py`, `app/agent/prompts.py`, `app/bot/handlers.py`, `app/formatting.py`, `app/scheduler/weekly.py`, `app/workflow.py` |
| İşlem bütünlüğü | `app/memory/feedback.py` (revizyonda tek işlem için isteğe bağlı commit) |
| Panel | `app/web_panel.py` |
| Test | `tests/test_meal_rules.py` (yeni; mevcut sahte araç test sınırını kullanır) |
| Belgeler | `README.md`, `CLOUD_DEPLOY.md`, `app/db/migrations/README.md`, `PROJE.md`, `DEVIR.md` |

`AGENTS.md` ve `CLAUDE.md` önceki kurulumdaki gibi korundu: ikisi de PROJE/DEVIR
okunmasını ve her küçük iş sonunda DEVIR güncellenmesini ister.

## Veri ve sürüm uyumluluğu

`recipe_nutrition` ayrı bir tablodur; `init-db` veya normal uygulama başlangıcı
`create_all` ile ekler. Eski tarif/tercih tablolarında ALTER veya veri silme yok.
Eski şemadan geçiş ve tekrarlı `init-db` SQLite üzerinde test edildi; canlı
PostgreSQL geçişi yapılmadı. Güncellemede normal yedekleme sürecini izleyin.

Besin değeri içermeyen eski YAML/JSON dosyalarını tekrar içe aktarmak mevcut
besin değerini silmez; açık `nutrition: null` siler. Kural silme mevcut
tercih kaydını pasifleştirir. İkinci bir Markdown/JSON kural deposu oluşturulmadı.

## Git ve korunmuş mevcut durum

- Proje: `/Users/mustafa/Documents/GitHub/WeeklyFoody`.
- Dal: `claude/weeklyfood-bot-review-08wbec`; başlangıç HEAD: `3386833`.
- Bu iş başlarken izlenen ürün dosyaları temizdi; önceki işten dört ortak
  Markdown belgesi ve altı `dist/` dosyası Git dışında bulunuyordu.
- `dist/index.html`, `favicon.ico`, `placeholder.svg`, `robots.txt`,
  `dist/assets/index-DDE2pgO5.css`, `dist/assets/index-DzVAM6UF.js` korundu.
  Bu dosyaların Python uygulamasıyla ilişkisi hâlâ doğrulanmadı.
- Önceki belgeler korundu/güncellendi; değişiklikler commit edilmemiştir.
  Fetch yapılmadı; ilk incelemede yerel upstream farkı `0/0` idi, uzak
  sunucunun şu anki durumu doğrulanmadı.

## Kontroller

Kişisel `.env` ve veritabanı içermeyen `/private/tmp/weeklyfoody-rules-work`
kopyasında mevcut sanal ortamın Python 3.12.10'u kullanıldı. Geçici test ve
önizleme yardımcıları projeye eklenmedi. Tekrarlamak için `app/`, `tests/` ve
`data/recipes/` klasörlerini temiz geçici dizine kopyalayıp oradan çalıştırın:

```bash
/usr/bin/env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 \
  /Users/mustafa/Documents/GitHub/WeeklyFoody/.venv/bin/python \
  -m pytest -q -p no:cacheprovider
```

- Son tam test: **193 geçti**, 21,67 saniye, **15.809 uyarı**.
- 31 yeni test: kayıt/restart, ekleme/düzenleme/silme, çelişki ve eski form,
  yasak türler/ekler, ajan ve otomatik plan, kalori/çeşit sınırları, eksik veri,
  modelden geçersiz çıktı sonrası yedek plan, revizyon geri alma, onay/yayın,
  token/CSRF/HTML kaçışları, besin değeri içe aktarma ve eski şema uyumluluğu.
- Önceki 162 test de geçiyor. Bağımlılıklar değiştirilmedi; önceki işte
  `pip check` başarılıydı ve kurulu sürümler requirements.txt ile eşleşmişti.
- Örnek verili panel HTML'i yerel Chrome ile çizildi; masaüstü görünümü
  incelendi. Form kaydetme/düzenleme HTTP testleri TestClient ile doğrulandı.
- Kaynak sözdizimi, belge bağlantıları ve değişiklik kapsamı kontrol edildi.

Mevcut uyarılar devam ediyor: `datetime.utcnow()` kullanımdan kaldırma uyarıları,
dört Gemini testindeki `BaseApiClient.aclose` await uyarısı, başlangıçtaki
pytest-asyncio fixture loop scope uyarısı. Bunlar bu özellikte çözülmedi.

## Açık işler / doğrulanmayanlar

Canlı Telegram/LLM akışı, API kota/model erişimi, gerçek verilerin besin değeri
kalitesi, canlı PostgreSQL, Docker derlemesi ve gerçek mobil tarayıcı henüz
doğrulanmadı. Kullanıcıya verilen örnekler gerçek kalori verisi olarak eklenmedi.

Önceki bakım işleri açık kalıyor: README'deki yalnızca Anthropic anahtarıyla
çalışma ifadesi, 1 saat/5 dakika önbellek çelişkisi, `check-agent` için tek
istek açıklaması ve keşfin etkinliği açıklaması. İlgisiz model/fiyat iddiaları
bu görevde canlı doğrulanmadı. Test uyarıları ve `dist/` incelemesi ayrı işler.

## Claude veya Codex ile sıradaki adım

Özellik yerelde tamamlandı. Kullanıcı botun Mac üzerinde açık bir terminalde
çalıştığını doğruladı ve güncelleme komutlarını kendisi çalıştırmak istedi.
Gizli değerler gösterilmeden yapılan ayar kontrolünde SQLite
`data/mealplanner.db`, kapalı panel, `127.0.0.1:8000` ve henüz tanımlanmamış
panel token'ı görüldü. Terminalde eski botu Ctrl+C ile durdurma, SQLite
backup API ile yedek alma, `init-db`, mevcut `.env` değerlerini koruyarak
paneli/token'ı yapılandırma ve tek bot örneğini başlatma komutları hazırlanıyor.
Bu adımların kullanıcı tarafından çalıştırıldığı henüz doğrulanmadı; canlı
güncelleme tamamlandı diye işaretlemeyin. Panelde gerçek kuralları kullanıcı
seçsin; kalori sınırından önce tariflerin porsiyon bilgileri tamamlansın.

Canlı kabul akışı: bir kural kaydet → yeni konuşmada menü oluştur → aynı kuralın
uygulandığını gör → kuralı değiştir/sil → yeni taslakta etkisini doğrula. Kalori
verisi eksik tarif için açık hata ve bilgisi tamamlanmış öğünde toplamı ayrıca
kontrol edin. Canlı doğrulama tamamlanmadan yapıldı diye yazmayın.

Her küçük iş sonunda bu notu güncelleyin; açık bakım işlerini ve doğrulanmayan
noktaları kanıt olmadan kapatmayın. Değişiklikleri incelemeden reset/temizlik
veya geniş kapsamlı yeniden yazma yapmayın.
