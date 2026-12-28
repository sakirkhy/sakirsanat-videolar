#!/usr/bin/env python3
"""polyhaven.py - Poly Haven'dan CC0 (telifsiz, atıf gerekmez) taranmış doku, 3B model ve ortam ışığı.

  python3 polyhaven.py ara models candle            tür: textures | models | hdris
  python3 polyhaven.py indir <ad> <klasör> [--boy 1k|2k|4k]
Doku: renk, normal (gl), pürüzlülük. Model: tek parça .gltf (K3D/three GLTFLoader.parse ile açılır). HDRI: .hdr
"""
import base64, json, os, sys, urllib.request
A = "https://api.polyhaven.com/"
def al(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "sakirsanat-video/1.0"}), timeout=90).read()
def yaz(u, p):
    os.makedirs(os.path.dirname(p), exist_ok=True); b = al(u); open(p, "wb").write(b); print("  %s  %d KB" % (p, len(b) // 1024))
def main():
    a = sys.argv[1:]
    if len(a) < 3: sys.exit(__doc__)
    if a[0] == "ara":
        q = [x.lower() for x in a[2:]]
        r = json.loads(al(A + "assets?t=" + a[1]))
        for k, v in sorted(r.items(), key=lambda x: -x[1].get("download_count", 0)):
            m = " ".join([k, v["name"]] + v.get("tags", []) + v.get("categories", [])).lower()
            if all(x in m for x in q): print("%-34s %s" % (k, ", ".join(v.get("tags", [])[:8])))
        return
    ad, kl = a[1], os.path.join(a[2], os.path.basename(a[1])); boy = a[a.index("--boy") + 1] if "--boy" in a else "2k"
    f = json.loads(al(A + "files/" + ad))
    tur = json.loads(al(A + "info/" + ad))["type"]   # 0 hdri, 1 doku, 2 model
    if tur == 0: return yaz(f["hdri"][boy]["hdr"]["url"], os.path.join(kl, ad + ".hdr"))
    if tur == 2:
        g = f["gltf"][boy if boy in f["gltf"] else "1k"]["gltf"]; d = json.loads(al(g["url"])); ek = {}
        for yol, x in g.get("include", {}).items(): ek[yol] = al(x["url"])
        for n in d.get("buffers", []) + d.get("images", []):   # tek dosya: 3B motor dışarıdan dosya açamaz
            if n.get("uri") in ek:
                m = "application/octet-stream" if n["uri"].endswith(".bin") else "image/png" if n["uri"].endswith("png") else "image/jpeg"
                n["uri"] = "data:%s;base64,%s" % (m, base64.b64encode(ek[n["uri"]]).decode())
        p = os.path.join(kl, ad + ".gltf"); os.makedirs(kl, exist_ok=True); open(p, "w").write(json.dumps(d))
        return print("  %s  %d KB (tek dosya)" % (p, os.path.getsize(p) // 1024))
    for n, adlar in (("renk", ("diff", "col")), ("normal", ("nor_gl",)), ("puruz", ("rough",))):
        h = next((k for k in f if k.lower().startswith(adlar) and isinstance(f[k], dict)), None)
        if h:
            b = f[h].get(boy) or f[h]["1k"]; t = "jpg" if "jpg" in b else "png"; yaz(b[t]["url"], os.path.join(kl, n + "." + t))
main()
