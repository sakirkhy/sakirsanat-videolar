#!/usr/bin/env python3
"""tutma.py - Şakir'in shortlarında izleyici nerede çıkıyor, kanalın diğer videolarına göre nasıl.

  python3 tutma.py                              kanalın kayıtlı videoları, tablo
  python3 tutma.py yeni.json [--srt x.srt]      yeni videoyu kanal ortancasıyla karşılaştır
  python3 tutma.py yeni.json --ekle             sonucu bu kopyadaki kanal-verisi.json'a ekle

yeni.json: {"id","baslik","sure"(sn),"izlenme","ilgili"(engaged_views),"egri":[audience_watch_ratio, 0.01..1.00 sırayla]}
DURMA   = ilgili / izlenme : akışta durup izleyenler (ilk kare + ilk cümle)
TUTMA   = 10. saniye / 3. saniye : duranların kaçı kaldı (5-10. saniye)
"""
import json, os, re, statistics as st, sys
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "kanal-verisi.json")

def olc(v):
    e, s = v["egri"], float(v["sure"]); n = len(e)
    if n < 20 or not v["izlenme"]: sys.exit("veri eksik: %s (YouTube verisi 2-3 gün geç gelir)" % v["baslik"])
    at = lambda t: e[max(0, min(n - 1, round(t / s * n) - 1))]
    kay = [(at(t) - at(t + 2), t) for t in range(2, int(s) - 3)]
    return dict(durma=100 * v["ilgili"] / v["izlenme"], tutma=100 * at(10) / at(3), son=100 * at(s - 1) / at(3), kayip=sorted(kay, reverse=True))

def srt(p):
    out = []
    for b in re.split(r"\n\s*\n", open(p, encoding="utf-8-sig").read()):
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)\s*\n(.*)", b, re.S)
        if m:
            g = m.groups(); f = lambda h, m_, s, k: int(h) * 3600 + int(m_) * 60 + int(s) + int(k) / 1000
            out.append((f(*g[:4]), f(*g[4:8]), " ".join(g[8].split())))
    return out

def main():
    a = sys.argv[1:]; db = json.load(open(DB, encoding="utf8")); vs = db["videolar"]
    m = {v["id"]: olc(v) for v in vs}
    if not a:
        print("%-44s %7s %6s %6s %5s" % ("video", "izlenme", "durma", "tutma", "son"))
        for v in sorted(vs, key=lambda v: -v["izlenme"]):
            x = m[v["id"]]; print("%-44s %7d %5.0f%% %5.0f%% %4.0f%%" % (v["baslik"][:44], v["izlenme"], x["durma"], x["tutma"], x["son"]))
        print("ortanca: durma %.0f%%, tutma %.0f%%  (%d video)" % (st.median(x["durma"] for x in m.values()), st.median(x["tutma"] for x in m.values()), len(vs))); return
    y = json.load(open(a[0], encoding="utf8")); x = olc(y); es = [m[v["id"]] for v in vs if v["id"] != y["id"]]
    print(y["baslik"])
    for k, ad, h in (("durma", "DURMA (ilk 2-3 sn)", 55), ("tutma", "TUTMA (3 -> 10 sn)", 70)):
        o = st.median(z[k] for z in es); print("  %-20s %3.0f%%   kanal ortancası %3.0f%%   hedef %d%%" % (ad, x[k], o, h))
    cum = srt(a[a.index("--srt") + 1]) if "--srt" in a else []
    print("  en sert kayıplar:"); sec = []
    for d, t in x["kayip"]:
        if d > 0 and all(abs(t - q) > 2 for q in sec):
            sec.append(t); ne = next((c for b, s, c in cum if b < t + 2 and s > t), "")
            print("    %2d-%2d. sn  -%.0f puan  %s" % (t, t + 2, 100 * d, ("| " + ne) if ne else ""))
        if len(sec) == 3: break
    dg, tg = x["durma"] / 55, x["tutma"] / 70
    print("  tek düzeltme: " + ("iki ölçü de hedefte, aynı kalıbı sürdür" if min(dg, tg) >= 1 else "ilk kare ve ilk cümle" if dg < tg else "4-10. saniye: soruyu açık tut, yeni ve daha somut bir şey söyle"))
    if "--ekle" in a:
        db["videolar"] = [v for v in vs if v["id"] != y["id"]] + [y]; json.dump(db, open(DB, "w", encoding="utf8"), ensure_ascii=False); print("  eklendi")
main()
