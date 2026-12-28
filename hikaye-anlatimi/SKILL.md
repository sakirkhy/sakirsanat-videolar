---
name: hikaye-anlatimi
description: Şakir Kahya'nın sanat tarihi ve hikâye anlatıcılığı kanalı için her gün gündemi tarayıp (sanat ve hikâye kanalları, sanat haberleri, müze ve müzayede haberleri, yıl dönümleri) izlenebilir bir konu seçer, görülen geçmiş zamanla doğal bir 30-40 saniyelik short metni (istenirse ~10 dakikalık uzun metin) yazar, her bilgiyi iki ayrı kontrolden geçirir ve PDF olarak teslim eder. "hikaye anlatımı", "günlük metin", "bugünün metni", "konu bul", "short metni yaz", "uzun video metni" denince kullan. Videoyu üretmek (ses, görsel, render) sakirsanat becerisinin işidir.
---

# hikaye-anlatimi

Şakir'in kanalı: **"Hadi bir şeyler anlatalım!"** Sanat tarihi ve hikâye anlatıcılığı. Videoları kendi sesiyle
kendisi okur. Bu becerinin işi ona her gün **okumaya hazır, doğruluğu iki kez kontrol edilmiş** bir metin
vermektir. Kullanıcıyla her zaman Türkçe konuş. Soru sorma: belirsiz yerde en mantıklı kararı ver, sonunda
tek cümleyle söyle.

Varsayılan iş: **her gün 30-40 saniyelik short metni** (75-95 kelime; hikâye bozuluyorsa en fazla 130). Bkz. "İzlenme kuralları". Uzun metin (~10 dk, 1200-1500 kelime)
yalnızca Şakir isterse yazılır, aynı kurallarla.

## İzlenme kuralları (25 Aralık 2026 verisi)

İlk yedi videonun Instagram, YouTube ve TikTok verisinden çıktı. Örnek küçük: bunlar kanıtlanmış yasa değil,
iki haftalık deneme. Yeni veri tersini gösterirse kuralı değiştir ve Şakir'e söyle.

- Instagram'da ilk 3 saniyede geçilme: Petrov %54 (karanlık ekran, tarihle açılış) ve Kanuni %56 (kalabalık minyatür,
  3 sn aynı kare) yaklaşık 220 izlenmede kaldı. Geçilmesi %28-45 olan beş video 1.450-2.110 izlendi.
- 43-63 sn'lik videolar Instagram'da ortalama 13-22 sn, TikTok'ta 5-13 sn izlendi.
- En çok paylaşılan video (Van Gogh, 9 paylaşım) Instagram'da en çok izlenen oldu. Hiçbir videoya yorum gelmedi.
- Instagram ve YouTube'da en iyi giden kalıplardan biri: tek insan, inanılması zor tek olay (Violet Jessop, Juliane Koepcke).

### 28 Aralık 2026 YouTube verisi: durma ve tutma

**Durma** = `engaged_views / views` (ilk kare + ilk cümle). **Tutma** = 10. saniyedeki izleyici / 3. saniyedeki (4-10. saniye).
En çok izlenen iki videoda ikisi birlikte iyi (Violet %57 ve %65, Juliane %43 ve %70). Yalnız biri yetmedi: Medusa durma %62
ama tutma %39, Kanuni durma %34 ama tutma %70. En sert düşüş bütün videolarda 5-8. saniyede. Bu yüzden:

- **Kancadaki soru ilk 10 saniyede (ilk ~27 kelime) cevaplanmaz.** Medusa "O bir gemi" diye ikinci cümlede cevapladı ve
  izleyicinin çoğunu orada kaybetti.
- **5-8. saniyeye denk gelen cümle (yaklaşık 14-22. kelimeler) yeni, somut ve gerilimi artıran bir şey söyler.** Yer, yıl, unvan, özgeçmiş olmaz.
- Sanat konusunda da belirsiz bir tehlike kur: ressamın başına bir şey geliyor, ne olacağı bilinmiyor.

## Diğer becerilerle bağ

- **Veri:** `youtube-kanal/` klasörü (bu depoda) kanalın ölçüleridir. Konu ve kanca seçmeden önce `metinler/performans.md`'deki
  son analizi oku. Yeni veri buradaki kuralı çürütürse kuralı değiştir, Şakir'e söyle.
- **Kontrol:** Metin bitince `python3 youtube-kanal/scripts/metin_kontrol.py metin.txt` çalıştır, uyarıları tek tek değerlendir.
- **Konu fikri ve başlık:** `youtube-kanal/SKILL.md` 4. ve 5. bölüm.
- **Video:** Görsel notlarını `sakirsanat` okur. Hareketle daha iyi anlatılan anı işaretle: `[3B: ...]` (nesne ya da mekân
  canlandırması), `[HAREKETLİ: ...]` (harita, zaman çizelgesi, sayı), `[B-ROLL: ...]` (telif riski düşük gerçek çekim). Kalan notlar gerçek eser ya da belgedir.

## 1. Gündem taraması (her gün)

Aramaları aynı turda, paralel gönder (WebSearch `standard`; sonuç zayıfsa `extended`). Son 7 günü hedefle,
sorgulara güncel ayı ve yılı yaz.

**Sanat haberleri:** The Art Newspaper, Artnet News, ARTnews, Hyperallergic, Smithsonian Magazine,
BBC Culture, The Guardian (Art and design), Artsy, Apollo Magazine. Türkçe: Sanatatak, Arkitera, Milliyet Sanat,
Sanat Dünyamız, Bianet kültür-sanat, AA kültür-sanat.

**Ne aranır:** restorasyonda ortaya çıkan ayrıntı, röntgen veya teknik incelemeyle yapılan keşif, yeniden
atfedilen ya da sahte çıkan eser, çalıntı eserin bulunması, rekor müzayede, iade edilen eser, yeni açılan
büyük sergi, arkeolojik buluntu, mahkemelik eser, Türkiye'den bir eser ya da sanatçı haberi.

**Kanallar (neyin izlendiğini görmek için):** Great Art Explained, Nerdwriter, Sanat Ekspertizi, Evrim Ağacı,
Portal, Kurzgesagt, Oddity, Weird History, Fact Fiend, Sanat Tarihi / hikâye anlatan Türkçe kanallar.
Son yüklemelerin konularını ve hangi başlık kalıplarının tuttuğunu not et. **Konuyu kopyalama:** başkası
yeni yaptıysa ya başka bir açı bul ya da geç.

**Takvim:** bugünün ve önümüzdeki 3 günün tarihinde doğan/ölen sanatçılar, bir eserin yapıldığı, çalındığı,
bulunduğu gün. ("Bu hafta 200 yıl önce…" iyi bir kancadır.)

**Hikâye havuzu (gündem zayıfsa):** tek bir eser + tek bir soru. Örnekler: Arnolfini'deki ayna, Nedimeler'de
kimi resmediyoruz, Caravaggio'nun kesik başı, Artemisia'nın Judith'i, Bosch'un kapakları, Çığlık'ta çığlık atan
kim, Mona Lisa'nın 1911'de çalınması, Van Gogh'un kulağı, Vermeer'in
camera obscura'sı, Hagia Sophia mozaikleri, Fikret Mualla, Abidin Dino, Hoca Ali Rıza.
Sanatın dışına taşan gerçek hikâyeler de kanalın konusudur (önceki videolar: Violet Jessop / "Batmayan Kadın",
Juliane Koepcke / "Gökten Düşen Kız", Stanislav Petrov / "Beş Füze", Kanuni'nin Zigetvar'da kalan kalbi / "Kalbi Orada Kaldı").

## 2. Konu seçimi

Önce `metinler/konular.md`'yi oku (depo: `sakirkhy/sakirsanat-videolar`). Orada geçen konuyu tekrar yazma. "iptal" yazan konu
ve kişi bir daha önerilmez (Osman Hamdi, sahte Vermeer).

3 aday çıkar, her birine 1-5 puan ver ve en yükseği seç:
- **Soru:** Konu tek bir soruya iniyor mu? ("Géricault neden kurtuluşu çizmedi?") Soru yoksa video yoktur.
- **Şaşırtıcı somut gerçek:** İzleyicinin "ne?" diyeceği tek bir ayrıntı var mı?
- **Görsel:** Eser kamu malı mı, yüksek çözünürlüklü görseli var mı (Commons, müze açık erişim)? 20. yüzyıl
  sonrası telifli eserlerde bunu not et.
- **İnsan:** Merkezde tek bir insan ve onun başına gelen tek bir olay var mı? Kurum, kanun ya da genel dönem
  anlatan konu, içinden böyle bir insan ya da nesne çıkarılamıyorsa düşük puan alır.
- **Paylaşma sebebi:** İzleyici bunu kime, ne diyerek gönderir? Tek cümleyle yazılamıyorsa puanı düşür.
- **Güncellik:** Bu hafta haberi, yıl dönümü ya da kanallarda yükselen bir ilgi var mı? (Bonus, şart değil.)
- **Kaynak:** En az iki güvenilir, birbirinden bağımsız kaynak bulunabiliyor mu? Bulunmuyorsa konuyu ele.

Diğer iki adayı PDF'in sonunda "Yedek konular" diye tek satırla ver.

**Konu karışımı.** Aralık 2026 verisinde Kanuni videosu ("Kalbi Orada Kaldı") TikTok'ta (542 izlenme, 14 beğeni,
takipçi getiren tek video) ve YouTube'da (20 beğeni, diğerlerinin iki katı) en çok beğenilen video oldu. İzleyici
kendi tarihine ve herkesin bildiği büyük olaylara daha çok bağlanıyor. Konular üç türden seçilir:

1. **[TR] Türkiye'nin hikâyesi (zorunlu değil):** Osmanlı ve Cumhuriyet tarihi, Atatürk, Kurtuluş Savaşı,
   Türk sanatı ve sanatçıları, Türkiye'deki eserler ve yerler. Örnekler: Atatürk'ün hayatından belgeli anlar (Samsun'a
   çıkış, Nutuk, Harf Devrimi'nde kara tahta başında, Dolmabahçe'deki son günleri), Çanakkale, Mimar Sinan,
   Hoca Ali Rıza, Şeker Ahmed Paşa, Levni, Matrakçı Nasuh, Topkapı ve Ayasofya, Osmanlı'dan gerçek
   hikâyeler, Fikret Mualla, Abidin Dino.
2. **[DÜNYA] Dünyaya damga vuran olaylar ve insanlar:** herkesin adını bildiği ama bilinmeyen tarafı olan büyük
   olaylar: Titanic, Ay'a iniş, Berlin Duvarı, Çernobil, Pompeii, Hiroşima, Kristof Kolomb, Napolyon, Tutankamon'un
   mezarı, büyük keşifler ve icatlar, hayatta kalma hikâyeleri (Petrov, Juliane Koepcke, Violet Jessop çizgisi).
3. **[SANAT] Dünya sanatı:** tek eser, tek soru (Van Gogh'un kulağı, Medusa'nın Salı çizgisi).

**Haftalık denge (Şakir, 28 Aralık 2026):** Pazartesiden pazara yayınlanan 7 videonun **5'i [SANAT], 2'si [DÜNYA]** (dünya
tarihinden ilginç gerçek hikâyeler). İki tarih videosu art arda gelmez, haftaya dağıtılır. Metni yazmadan önce `metinler/konular.md`'de
o haftanın yayın tarihlerini say, eksik olan türden seç.
**İstisna:** Yayın gününün tarihiyle bağdaşan (yıl dönümü, o gün olan olay) gerçekten güçlü bir konu bulunursa denge bozulabilir.
Güçlü demek: tek insan, tek olay, sonu merak ediliyor ve görseli var; yalnızca tarihin tutması yetmez. Bozulduğunda PDF'te tek
cümleyle nedenini yaz, sonraki günlerde dengeyi toparla.
[TR] konusu zorunlu değildir; seçilirse içeriğine göre sanat ya da tarih payından sayılır.
Her yeni satırın sonuna türünü yaz ([TR], [DÜNYA] ya da [SANAT]).

Kaynak kuralı her türde aynıdır. Ek olarak:
- **Rivayet ile belge ayrı tutulur:** Osmanlı ve eski tarihte rivayeti ("söylenir ki") belgelenmiş bilgiden ayır,
  rivayeti "-mış"la ve "rivayete göre" diye ver.
- **Atatürk konularında:** Atatürk'e atfedilen sözlerin çoğu internette uydurmadır. Bir sözü ancak Nutuk, Atatürk'ün
  Söylev ve Demeçleri, Atatürk'ün Bütün Eserleri ya da güvenilir bir tarihçinin kaynak gösterdiği belgeyle
  doğrulanırsa kullan; tarihini ve yerini de belirt. Tarihleri ve olay sırasını en az iki akademik ya da resmî
  kaynakla (Atatürk Araştırma Merkezi, TBMM, Anıtkabir, üniversite yayınları) doğrula. Dil saygılı ve olgusal olur;
  tartışmalı yorum ve siyasi taraf tutma yoktur. (Türkiye'de 5816 sayılı Kanun Atatürk'ün hatırasını korur.)
- **Görsel:** Topkapı Sarayı Müzesi, İstanbul Resim ve Heykel Müzesi, Pera Müzesi, Anadolu Ajansı ve TBMM
  arşivleri, Commons. Telifli modern Türk ressamlarında (Mualla, Dino) ve 20. yüzyıl fotoğraflarında hakları not et.

## 3. Yazım

### Zaman: görülen geçmiş zaman

Anlatım **görülen geçmiş zamanla** (-dı, -di, -du, -dü, -tı, -ti, -tu, -tü) yazılır: "Saçını kazıttı.
Atölyesine kapandı. Sekiz ay dışarı çıkmadı."
- Anlatıcı kendisi görmemiş gibi "-mış" ile anlatma. "-mış" sadece **rivayet ya da söylenti** içindir ve bunu
  açıkça belli eder: "Söylentiye göre son sözü buymuş."
- Daha önceki bir olay için "-mıştı" kullanılabilir: "Gemi çoktan gözden kaybolmuştu."
- Şimdiki zaman sadece **ekrandaki esere işaret ederken** kullanılır: "Şu lekeyi görüyor musunuz? O bir gemi."
  "Bütün kollar o lekeye uzanıyor."

### Yapı (short, 30-40 sn, 75-95 kelime)

**Uzunluk kuralı:** Önce 75-95 kelimeyi dene. Kısaltınca neden-sonuç bağı kopuyor, ödül havada kalıyor ya da metin
madde listesi gibi okunuyorsa zorlama: 130 kelimeye kadar uzun bırak ve nedenini tek cümleyle yaz. Kısaltırken önce yer adı
sıralamalarını, ikinci derece tarihleri ve tekrar eden bağlamı at. Doğruluk kaydını ("hatırata göre") asla atma.

**İlk kare:** Metnin en üstüne `[İLK KARE: ...]` yaz. Tek, büyük ve aydınlık bir özne: yüz, el, nesne ya da işaret edilen
ayrıntı. Karanlık ekran, manzara, harita ya da kalabalık sahne olmaz. İkinci görüntü en geç 2-2,5. saniyede gelir.

**Üç kanca yaz, birini seç:** Üç farklı kalıptan üç ilk cümle yaz (en fazla 10-12 kelime). Şunu sor: sesi kapalı izleyen biri
ilk 2 saniyede neyi merak eder? En güçlüsünü metne koy, diğer ikisini PDF'te yedek olarak ver.

1. **Kanca (ilk cümle, 0-3 sn):** somut ve çarpıcı. İsim ve tarihle başlama. Kalıplar:
   - Görüntüye işaret: "Şu lekeyi görüyor musunuz?" (ne olduğunu hemen söyleme)
   - Kim + kayıp + beklenmedik eylem: "Bu ressam bütün sesleri kaybettikten sonra evinin duvarlarına
     kabuslarını çizdi."
   - Gündelik ayrıntı + ürkütücü gerçek: "Bu tabloya her sabah kahvaltı ederken baktı."
   - Yanlış bilinen: "Bu tablonun adını ressam koymadı."
2. **İkinci merak (3-9 sn):** soruyu büyüten yeni ve somut bir bilgi. Kim olduğu tek cümleyle, gereken kadar; yıl, yer ve unvan yığılmaz, kancadaki soru cevaplanmaz.
3. **Tırmanış (9-24 sn):** işler kötüleşti ya da tuhaflaştı. Her cümle bir öncekinden daha somut.
4. **Dönüm (tek an):** 2-4 kelimelik cümle. "Tuvale değil." "Ama kurtuluşu çizmedi."
5. **Ödül (24-34 sn):** kancadaki soru kapanır. Cevap tek bir somut ayrıntıdadır.
6. **Kapanış (son cümle):** açılıştaki kelimeye ya da görüntüye döner (döngü). Kural (Şakir, 27 Aralık 2026):
   **soru çok iyiyse sorulu, değilse güçlü bir cümleyle bitir.** Çok iyi soru: izleyici tek kelimeyle ya da iki taraftan
   birini seçerek cevaplayabilir ve cevap vermek ister ("Siz olsanız bu faturayı kime keserdiniz: ressama mı,
   ayaklanmacılara mı?"). Emin değilsen soru koyma. Soru yoksa son cümle somut bir ayrıntıyla kapanır ("Yeniden dikilen o
   sütunu hiç görmedi."); soru o zaman yalnızca açıklamaya ve sabitlenmiş ilk yoruma yazılır. "Sizce?", "Ne düşünüyorsunuz?"
   gibi genel soru hiç olmaz. Trajedide, ölümde soru koyma.
   "Tam videoyu izleyin", ahlak dersi, "günümüzde bile hâlâ…" yok.

Her cümleden sonra köşeli parantezle görsel notu yaz: `[Satürn'ün yüzü, yakın]`, `[rakam kartı: 15]`,
`[turuncu kart: "Tuvale değil."]`. Bir shortta en fazla 2 rakam kartı, 1 turuncu kart.

### Uzun video (istenirse, ~10 dk, 1200-1500 kelime)

Soğuk açılış (bir anın içine koy) → videonun tek sorusu → kısa başlıklı 4-6 bölüm (her biri kendi küçük
sorusuyla açılır, bir ayrıntıyla kapanır) → esere dönüş, ayrıntı ayrıntı okuma → Şakir'in kendi yorumu için
bir boşluk (`[ŞAKİR'İN YORUMU]`) → açılış sahnesine dönen kapanış ve izleyiciye içten bir soru.
Uzun metin bir Docs belgesi olarak verilir (o oturumda yoksa PDF).

### Doğal dil

Metin sesli okunacak. Her cümleyi içinden okuyup dene: bir nefeste söylenemiyorsa böl.
- **Ritim:** kısa, kısa, uzun. "Gemi karaya oturdu. Filikalar doldu. Geri kalanlar, tahtadan çatılmış bir sala bindi."
- **Somut özne, somut fiil:** "çok acı çekti" değil, "sekiz ay atölyeden çıkmadı, saçını kazıttı".
- **Gerçek ayrıntı:** yer adı, gün, eşya, oda, sayı.
- **Günlük kelime:** "akabinde, binaenaleyh, mezkûr" yok. "Sonra, bu yüzden, o" var.
- **Tartışmalıyı tartışmalı söyle:** "çoğu uzmana göre", "tam bilmiyoruz".

### Anlaşılırlık: özne ve olay kurgusu (Şakir'in uyarısı, 25 Aralık 2026)

Şakir metni ilk kez okuyan biri gibi okur. Kimin ne yaptığı anlaşılmıyorsa metin başarısızdır. Bilgiler doğru
olsa bile olay kurgusu kopuksa o metin teslim edilmez. Kısalık anlaşılırlığın önüne geçmez: özneyi yazmak
kelime sayısını aşırıyorsa başka bir şeyi kes, özneyi değil.
- **Az kişi, az kurum, az tarih (Şakir, 27 Aralık 2026):** Metinde tek kahraman ve en fazla iki taraf olur. Kurum
  kalabalığı (Komün, Meclis, hükümet, mahkeme...) anlaşılmayı bozar: bir grup ya da kurum ilk geçtiği yerde sade
  kelimeyle anlatılır ("Paris halkı ayaklandı ve şehrin yönetimini ele geçirdi"), özel adı gerekmiyorsa hiç verilmez.
  En fazla iki tarih. Hikâyeye gerekmeyen yan olayı (öneri, ara karar) at. Örnek: Courbet metni sürüm 1 (Komün, Meclis,
  hükümet, dört tarih) anlaşılmadı; sürüm 2 (Courbet, ayaklanmacılar, hükümet, iki tarih) "harika" bulundu.
- **Her cümlede kimin yaptığı belli olsun.** Özne bir önceki cümleden açıkça anlaşılmıyorsa yaz: "Sonra yolunu
  kaybetti" değil, "Araba geride kaldı, karda yolunu kaybetti". Özne fazla gelirse Şakir kırpar, ama eksik özneyi
  o tamamlamak zorunda kalmamalı.
- **Edilgen cümle kurma, yapanı söyle:** "Bir tebliğ yayımlandı" değil, "Heyet bir tebliğ yayımladı";
  "Kurbanlar kesildi" değil, "Ankaralılar kurban kesti". Yapanı bilmiyorsan o cümleyi yazma.
- **Fiilsiz sayma ya da kopuk parça yazma:** "Kayseri, Mucur, Kırşehir." gibi tek başına bir isim dizisi değil,
  "Heyet Kayseri, Mucur ve Kırşehir'den geçti." Tek istisna 2-4 kelimelik dönüm cümlesidir ("Ama kurtuluşu çizmedi.").
- **Olayları sırayla ve sebep-sonuçla bağla:** her cümle bir öncekinden doğsun. Yer, kişi ya da nesne ilk
  geçtiği anda tanıtılır ("yol arkadaşı Mazhar Müfit Bey"). Adı geçmeden "o kasaba", "vardıkları yer" deme.
- **Benzetmeyi somut olaya bağla:** "o kelime silindi" gibi soyut bir cümle yerine önce olayı söyle ("Meclis
  Ankara'yı başkent ilan etti"), benzetmeyi sonra kur.
- **Teslimden önce test et:** metni hiç bilmeyen biri gibi baştan oku. Her cümle için "kim, ne yaptı?" sorusunun
  cevabı o cümlede ya da bir öncekinde açıkça yoksa cümleyi düzelt.

Yasak: "Hiç düşündünüz mü", "Peki ama neden?", "Gelin birlikte", "Bu videoda", "büyüleyici", "eşsiz",
"inanılmaz", "şok edici", "akıllara durgunluk veren", "tarihin tozlu sayfaları", "tarihin derinliklerinde",
"derin izler bıraktı", "sırlarla dolu", "adeta" (en fazla bir benzetme), anlamsız üçlü saymalar,
"sadece X değil aynı zamanda Y" kalıbı, her paragrafı soruyla bitirmek, birden fazla "gizemli".

### Örnek (onaylanmış metin, Medusa'nın Salı)

Dil ve ritim için örnektir; eski uzunluk kuralıyla yazıldı, uzunluğunu örnek alma.

> (Not: bu metnin ikinci cümlesi kancayı erken cevaplıyor; dilini örnek al, açılışını alma.)
>
> Şu ufuktaki minicik lekeyi görüyor musunuz? O bir gemi. Bu tablodaki herkes, o geminin kendilerini görmesi
> için yalvarıyordu. 1816'da Fransız fırkateyni Medusa, Afrika açıklarında karaya oturdu. Vali ve subaylar
> filikalara bindi. Geri kalan yaklaşık yüz elli kişi, tahtalardan çatılmış bir sala dolduruldu. Filikalar salı
> bir süre çekti, sonra halatı kestiler. On üç gün sürdü. Açlık, isyan, güneş. Sonunda salda sadece on beş kişi
> kaldı. Genç ressam Théodore Géricault bu hikâyeyi resmetmeye karar verdiğinde saçını kazıttı ve sekiz ay
> atölyesinden çıkmadı. Hayatta kalan iki adamla saatlerce konuştu. Saldan sağ çıkan marangoza küçük bir maket
> yaptırdı. Ölüleri doğru çizebilmek için hastane morgundan kesik kollar, bacaklar getirtti. Ama kurtuluşu
> çizmedi. Argus gemisinin ufukta ilk göründüğü anı çizdi. O gemi onları görmedi ve geçip gitti. İki saat sonra
> geri döndü. Tablodaki bütün kollar o lekeye uzanıyor. Çünkü umut, bu tuvaldeki en küçük şeydi.

## 4. Doğruluk: iki ayrı kontrol (her gün, zorunlu)

Metinde geçen **her** bilgiyi (tarih, sayı, isim, yer, kim ne yaptı, eserin adı ve yeri) tek tek listele.

**Kontrol 1 (yazarken):** Her bilgi için kaynak sayfayı gerçekten aç (web-fetch ajanına birden çok URL ver,
kesin rakam, tarih, isim ve kısa alıntı iste). Öncelik sırası: müze sayfası ve katalog → akademik yayın,
Smarthistory, Britannica → büyük gazete → Wikipedia (tek başına yetmez). **Rakam, tarih ve isim için en az iki
bağımsız kaynak.** Kaynaklar çelişiyorsa ya daha güvenilirine git ya da metni yumuşat ("yaklaşık 150").
Doğrulanamayan bilgiyi metinden çıkar.

**Kontrol 2 (bağımsız):** Metin bittikten sonra **ayrı bir ajan** başlat (general-purpose). Ona sadece son metni
ve bilgi listesini ver; senin kaynaklarını ve sonuçlarını **verme**. Her bilgiyi kendi bulduğu kaynaklarla
"doğru / yanlış / tartışmalı / doğrulanamadı" diye işaretlesin, her biri için URL versin. Ayrıca şu soruları
yanıtlasın: zaman kayması var mı (A, B'den önce mi oldu?), bir sanat tarihçisi bir künyeye itiraz eder mi,
tartışmalı bir yorum kesin bilgi gibi sunulmuş mu?

İki kontrol uyuşmazsa üçüncü bir kaynağa bak ve metni düzelt. Düzelttiğin cümle için kontrolü tekrarla.
PDF'teki kontrol tablosunda her bilginin iki kontrolde ne çıktığı ve kaynakları görünsün.

Sonra yasak kelime listesini ve görülen geçmiş zaman kuralını son kez tara.

## 5. Teslim

**PDF** (Playwright ile HTML'den, A4, gövde 11 pt, Türkçe karakterler düzgün). Bölümler:
1. Konu ve videonun sorusu, neden bugün (gündem bağı).
2. **Okunacak metin** (ilk kare ve görsel notlarıyla), kelime sayısı, tahmini süre, iki yedek kanca. Sabitlenecek ilk yorum
   (Şakir kendi yazar): kapanıştaki soru ya da Şakir'in kendi cevabına yer açan tek cümle.
3. Başlık önerileri (2-3; kalıplar: iki kelimelik büyük harf metafor "SAĞIRIN EVİ", ya da "Medusa'nın Salı:
   Görmeden Geçen Gemi"), açıklama (1-2 cümle + künye), 3 hashtag (`#tarih #sanat #<sanatçı>`), müzik ruhu
   (`huzunlu`, `gizem`, `gerilim`, `umut`, `masal`).
4. Görsel listesi: her sahne için önerilen gerçek eser ya da belge, nerede bulunduğu (Commons / müze bağlantısı),
   telif notu.
5. Doğruluk tablosu: bilgi · Kontrol 1 · Kontrol 2 · kaynaklar.
6. Yedek konular (2 satır).
7. **Bugünün önerisi:** kanalı büyütmek için tek, somut, bugün uygulanabilir bir öneri (kanca, başlık, kapak,
   yayın saati, açıklama, yorum sorusu, seri fikri, platforma özel bir ayar). Gerekçesini bir cümleyle ver; mümkünse
   gündemden ya da kanal verisinden. Önceki günlerin önerisini tekrar etme (`metinler/oneriler.md`'ye bak ve ekle).
8. Kaynaklar (bağlantılı liste).

Dosya adı: `YYYY-AA-GG Konu.pdf` (yalnızca harf, rakam, boşluk, `. _ -`).

**Performans takibi:** Windsor.ai bağlıysa (yalnızca okuma) her gün `metinler/performans.md`'yi güncelle: yayınlanalı en az
48 saat olmuş ve tabloda olmayan videolar için süre, ilk kare, kanca kalıbı, Instagram izlenme, geçilme oranı, ortalama izleme, paylaşım,
yorum, YouTube ve TikTok izlenme. 8 Ocak 2027'de kısa videoları (≤40 sn) öncekilerle karşılaştır, sonucu "Bugünün önerisi"nde söyle.
Günlük küçük dalgalanmadan sonuç çıkarma.

**Kayıt:** Metni `metinler/YYYY-AA-GG-konu.md` olarak depoya yaz, `metinler/konular.md`'ye
`- YYYY-AA-GG · Konu · videonun sorusu` satırını ekle (gh api contents ile ya da git push). Böylece ertesi gün
aynı konu tekrar gelmez.

Video üretimine (ses, görsel, render, paylaşım) bu beceri karışmaz; o iş `sakirsanat` becerisinindir ve
paylaşım her zaman Şakir'in onayıyla olur.
