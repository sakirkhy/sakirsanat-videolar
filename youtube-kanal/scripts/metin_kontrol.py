#!/usr/bin/env python3
"""metin_kontrol.py metin.txt - short metnini kanalın kurallarına göre denetler. Puan vermez, uyarı verir."""
import re, sys
t = open(sys.argv[1], encoding="utf8").read().strip()
c = [x.strip() for x in re.split(r'(?<=[.!?…])["”]?\s+', t) if x.strip()]
kel = lambda s: re.findall(r"[\w'’]+", s)
k = kel(t); u = []; hiz = 2.7   # kelime/sn: Caravaggio, Courbet kayıtları
print("%d kelime, yaklaşık %d sn, %d cümle" % (len(k), round(len(k) / hiz), len(c)))
if len(k) > 130: u.append("130 kelimeyi aşıyor")
elif len(k) > 95: u.append("95 kelimeyi aşıyor: hikâye bozulmadan kısalıyor mu?")
if len(kel(c[0])) > 12: u.append("ilk cümle 12 kelimeden uzun")
if re.search(r"\d{3,}|yüzyıl", c[0]): u.append("ilk cümlede tarih/rakam var")
n = 0; ilk = []
for x in c:
    if n / hiz < 12: ilk.append(x)
    n += len(kel(x))
for x in ilk:
    if re.search(r"\b(doğdu|doğmuştu|babası|annesi|çocukluğu|okulu|eğitim)\b", x.lower().replace("i̇", "i")): u.append("ilk 12 saniyede özgeçmiş olabilir: " + x)
for x in c[2:]:
    if re.search(r"\w+[ıiuü]yor(du)?(lar)?(sun)?(um)?\b", x) and not x.endswith("?") and not re.search(r"yordu", x): u.append("şimdiki zaman: " + x)
for x in c:
    if len(kel(x)) > 17: u.append("uzun cümle (%d kelime): %s" % (len(kel(x)), x))
    if len(re.findall(r"\b\d{4}\b", x)) > 1: u.append("bir cümlede iki tarih: " + x)
if len(set(re.findall(r"\b1\d{3}\b|\b20\d{2}\b", t))) > 2: u.append("ikiden fazla yıl geçiyor")
if re.search(r"(Sizce|Ne düşünüyorsunuz|Siz ne dersiniz)\s*\?$", c[-1]): u.append("genel kapanış sorusu")
print("\n".join("  ! " + x for x in u) if u else "  uyarı yok")
print("Gözle bak: 2-4. cümleler kancadaki soruyu cevaplıyor mu? Cevaplıyorsa kanca 5. saniyede biter.")
print("En baştaki 10 saniye: " + " ".join(c[:max(1, next((i for i in range(1, len(c) + 1) if len(kel(' '.join(c[:i]))) / hiz >= 10), len(c)))]))
