#!/usr/bin/env python3
"""Lê um post público do TikTok (vídeo ou carrossel, link curto ou longo).
Uso: ler_tiktok.py URL PASTA_NOVA. Imprime JSON: título, autor, fala, imagens salvas."""
import json, re, subprocess, sys
from pathlib import Path
from urllib.parse import urlparse
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15"

def host_ok(u, donos=("tiktok.com",)):
    p = urlparse(u); h = p.hostname or ""
    return p.scheme == "https" and any(h == d or h.endswith("." + d) for d in donos)

def baixar(url, saida, ck):
    r = subprocess.run(["curl", "-sSL", "--proto", "=https", "--proto-redir", "=https", "-m", "40", "--max-filesize", "80000000",
                        "-A", UA, "-b", ck, "-c", ck, "-e", "https://www.tiktok.com/", "-o", str(saida),
                        "-w", "%{http_code} %{url_effective}", "--", url], capture_output=True, text=True, encoding="utf-8", errors="replace")
    cod, _, final = r.stdout.partition(" ")
    if r.returncode or cod != "200": raise SystemExit(json.dumps({"erro": f"TikTok não respondeu ({cod or r.returncode})"}))
    return final

def post(url, pasta, ck):
    final = baixar(url, pasta / "p.html", ck)
    if not host_ok(final): raise SystemExit(json.dumps({"erro": "o link saiu do TikTok"}))
    if "/photo/" in final:
        final = baixar(final.split("?")[0].replace("/photo/", "/video/"), pasta / "p.html", ck)
    m = re.search(r'__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', (pasta / "p.html").read_text(encoding="utf-8", errors="replace"), re.S)
    d = json.loads(m[1])["__DEFAULT_SCOPE__"] if m else {}
    v = d.get("webapp.video-detail") or {}
    return final.split("?")[0], (v.get("itemInfo") or {}).get("itemStruct"), v.get("statusMsg")

def main():
    url, pasta = sys.argv[1], Path(sys.argv[2])
    if not host_ok(url): raise SystemExit(json.dumps({"erro": "não é link do TikTok"}))
    pasta.mkdir(parents=True); ck = str(pasta / "ck")
    final, i, aviso = post(url, pasta, ck)
    if not i: raise SystemExit(json.dumps({"erro": f"post privado, apagado ou bloqueado ({aviso or 'sem dados'})"}))
    video, fala, imgs = i.get("video") or {}, "", []
    legs = sorted(video.get("subtitleInfos") or [], key=lambda c: c.get("Source") != "ASR")
    if legs:
        baixar(legs[0]["Url"], pasta / "fala.vtt", ck)
        fala = " ".join(l for l in (pasta / "fala.vtt").read_text(encoding="utf-8", errors="replace").splitlines()
                        if l.strip() and "-->" not in l and l.strip() != "WEBVTT")
    for n, x in enumerate((i.get("imagePost") or {}).get("images", [])):
        f = pasta / f"foto-{n+1:02}.jpg"; baixar(x["imageURL"]["urlList"][0], f, ck); imgs.append(str(f))
    if not imgs and video.get("playAddr"):
        baixar(video["playAddr"], pasta / "v.mp4", ck)
        passo = max(1, (video.get("duration") or 60) / 8)
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(pasta / "v.mp4"), "-vf", f"fps=1/{passo},scale=432:-2", "-frames:v", "8", str(pasta / "quadro-%02d.jpg")])
        (pasta / "v.mp4").unlink(); imgs = sorted(map(str, pasta.glob("quadro-*.jpg")))
    for n in ("p.html", "ck", "fala.vtt"): (pasta / n).unlink(missing_ok=True)
    a = i.get("author") or {}
    print(json.dumps({"url": final, "autor": a.get("uniqueId") if isinstance(a, dict) else a, "legenda": i.get("desc"),
                      "duracao": video.get("duration"), "fala": fala, "imagens": imgs}, ensure_ascii=False, indent=1))
main()
