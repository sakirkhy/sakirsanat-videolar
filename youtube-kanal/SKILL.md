---
name: youtube-kanal
description: Şakir'in sanat tarihi shorts kanalını kendi YouTube verisiyle inceler - izleyicinin hangi saniyede çıktığı, hangi videonun neden tuttuğu, haftalık kanal raporu, yayından önce metin ve başlık kontrolü, benzer kanallardan konu fikri, yorumlara cevap taslağı. "kanalımı incele", "video nasıl gitti", "neden izlenmiyor", "nerede çıkıyorlar", "başlık öner", "metni kontrol et" denince kullan. Video üretimi için sakirsanat kullanılır.
---

# Şakir Kahya kanalı

Türkçe konuş, soru sormadan ilerle, sonunda **tek** düzeltme öner. Yirmi sorun sayma. Şakir'in verisini kendin çek; ondan dosya indirmesini isteme.

**Kanal:** "Şakir Kahya" (ad değişmeyecek). Haftada 5 sanat, 2 dünya tarihinden ilginç hikâye; güne denk gelen güçlü konu dengeyi bozabilir. 30-40 sn dikey short, Şakir'in kendi sesi, her gün 11:00. Türkiye konusu zorunlu değil. Osman Hamdi ve sahte Vermeer önerilmez.

## Kanalın iki ölçüsü

- **DURMA** = `engaged_views / views`. Akışta kaydırmayıp duranlar. İlk kare ve ilk cümle belirler.
- **TUTMA** = 10. saniyedeki izleyici / 3. saniyedeki. 4-10. saniye arasındaki cümleler belirler.

28 Aralık 2026 tablosu (sekiz video, YouTube):

| Video | İzlenme | Durma | Tutma |
|---|---|---|---|
| Üç Gemi, Aynı Kadın (Violet) | 2.493 | %57 | %65 |
| Gökten Düşen Kız (Juliane) | 2.012 | %43 | %70 |
| Tablodaki Leke (Medusa) | 1.328 | %62 | %39 |
| Kanuni Öldü | 1.302 | %34 | %70 |
| Mona Lisa | 1.262 | %43 | %57 |
| Petrov | 1.231 | %34 | %64 |
| Van Gogh'un Kulağı | 1.214 | %51 | %52 |
| 585 Yıl | 939 | %46 | %55 |

Buradan çıkan çalışma varsayımları (örnek küçük, kesin kural değil; yeni veri tersini derse değiştir ve söyle):

1. **En çok izlenen iki videoda iki ölçü birlikte iyi.** Tek başına durma (Medusa) ya da tek başına tutma (Kanuni) yetmedi.
2. **Bütün videolarda en sert düşüş 5-8. saniyede.** İlk cümlenin merakı burada bitiyor.
3. **Medusa dersi:** "Şu lekeyi görüyor musunuz? O bir gemi." En çok kişiyi durdurdu, ama soruyu hemen cevapladı ve en çok kişiyi kaybetti. Kancadaki soruyu ilk 10 saniyede cevaplama.
4. **Tutan videolarda sonu belli olmayan bir ölüm kalım durumu var** (Juliane, Kanuni, Violet, Petrov). Sanat konusunda da aynısını kur: ressamın başına bir şey geliyor ve ne olacağı bilinmiyor.
5. İzlenmenin neredeyse tamamı Shorts akışından geliyor; abonelerin payı video başına on izlenmeyi bulmuyor. Etiket ve açıklama küçük kaldıraçtır, ilk 10 saniye büyüktür.

**Hedef (10 Ocak 2027):** Tutma %70, en az bir videoda 5.000 izlenme.

## 1. Video nasıl gitti

YouTube Analytics 2-3 gün geç gelir. Son iki üç günün `views` değeri 0 görünür; bu "izlenmedi" demek değildir. O videolar için yalnızca `video_view_count` söyle.

1. Windsor `get_data`, connector `youtube`, tarih videonun yayın gününden bugüne:
   - Liste: `video, video_title, published_at, video_length, video_view_count, views, engaged_views, average_view_percentage, likes, shares, comments, subscribers_gained`
   - Eğri: `video, elapsed_video_time_ratio, audience_watch_ratio`, filtre `[["video","eq","<ID>"]]` (100 satır). Sonucu dosyaya kaydettir.
   - Kota dolduysa söyle, ertesi gün dene.
2. `yeni.json` oluştur (biçim `scripts/tutma.py` başında), sonra `python3 scripts/tutma.py yeni.json --srt <altyazı>`. Altyazı varsa izleyicinin çıktığı cümleyi gösterir.
3. Sonucu üç satırda anlat: ne iyi gitti, nerede ve hangi cümlede çıktılar, sonraki metinde neyi değiştireceğiz.

**Ortak veri depoda.** `sakirkhy/sakirsanat-videolar` deposunun `youtube-kanal/` klasöründe bu becerinin canlı kopyası durur. Depoya erişim varsa oradaki `scripts/` ve `references/kanal-verisi.json` kullanılır, yeni video `tutma.py yeni.json --ekle` ile oraya eklenip depoya kaydedilir; `metinler/performans.md` de güncellenir. Erişim yoksa bu klasördeki kopya kullanılır.

**Diğer becerilerle bağ:** Metni `hikaye-anlatimi` (depoda) yazar, videoyu `sakirsanat` üretir. Buradan çıkan ders ikisine de işlenir: metinle ilgiliyse depodaki `hikaye-anlatimi/SKILL.md`'nin izlenme kurallarına, görüntüyle ilgiliyse `sakirsanat` için beceri önerisine.

## 2. Haftalık rapor ("kanalımı incele")

Yeni videoları 1. bölümle ölç, `python3 scripts/tutma.py` tablosuyla yan yana koy. Instagram ve TikTok verisini de çek; Instagram'da ilk 3 saniyede geçilme oranı durma ölçüsünün karşılığıdır. Teslim: işe yarayan bir şey, tek büyük düzeltme, sonraki hafta için üç konu. Video sayısı 10'un altındayken kesin konuşma.

## 3. Yayından önce metin kontrolü

`python3 scripts/metin_kontrol.py metin.txt`: uzunluk, ilk cümle, erken özgeçmiş, şimdiki zaman, uzun cümle, tarih yığını. Sonra gözle şu dört soruya bak:

1. Ses kapalıyken ilk kare merak uyandırıyor mu? (tek yüz, tek nesne, işaret edilen ayrıntı)
2. İlk cümledeki soru 10. saniyede hâlâ açık mı?
3. 5-8. saniyedeki cümle yeni ve somut bir şey söylüyor mu? Burada yer, yıl, unvan ve özgeçmiş olmaz.
4. Hikâyeyi hiç bilmeyen biri her cümlede kimin ne yaptığını anlıyor mu? Şakir anlamadığı metni reddediyor: tek kişi, tek olay, kısa ve bağlı cümle.

Metin yazım kuralları (geçmiş zaman, iki kez doğrulama) `hikaye-anlatimi` ve `sakirsanat`'ta; onlar önceliklidir.

## 4. Başlık

Beş başlık yaz, en iyi ikisini göster. Shorts'ta en fazla 50 karakter, sonuna `#shorts`. Kalıplar:
- Tuhaf eylem: "Kesik Başa Kendi Yüzünü Çizen Ressam"
- Cevabı saklayan soru: "Van Gogh Kulağını Kime Verdi?"
- Sayı ve çelişki: "Üç Gemi, Üç Felaket, Aynı Kadın"

Başlık cevabı vermez, ansiklopedi maddesi gibi durmaz, videoda olmayan şeyi söylemez. Instagram açıklamasının ilk satırı da cevabı saklar.

## 5. Konu fikri: benzer kanallar

- `yt-dlp --flat-playlist --playlist-end 20 --print "%(view_count)s|%(duration)s|%(channel)s|%(title)s" "ytsearch20:<konu>"` izlenmeleri verir.
- Kanal sayfasındaki shortların izlenmesi yt-dlp'de boş gelir; bulut tarayıcıda `youtube.com/@SanatEkspertizi/shorts` gibi sayfayı açıp oku. En yakın kanal bu; ayrıca @GreatArtExplained, TRT 2 "Bir Resim Bir Hikaye".
- Topladığını `scripts/benzer_kanal.py liste.json --min 2.0` ile sırala: kendi kanalının ortancasını ikiye katlayan video ilginçtir, ham izlenme değil. Kanal başına en az dört video gerekir.
- Konuyu ve cümleyi kopyalama, neden merak uyandırdığını al. Giriş ya da robot doğrulaması isterse aşmaya çalışma.

## 6. Yorumlar

Yorumları çek (`comments` tabloları), Şakir'in ağzından kısa ve samimi cevap taslağı yaz, sabitlenecek yorumu öner. Şakir onaylamadan cevap gönderme, hiçbir şey yayınlama.

---
Çıkış noktası: github.com/Jakeschincariol/youtube-agent-skill (MIT, LICENSE dosyasında). İngilizce kanca puanlayıcı ve kanala uymayan bölümler çıkarıldı; `benzer_kanal.py` oradan uyarlandı.
