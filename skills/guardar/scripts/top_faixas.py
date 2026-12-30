#!/usr/bin/env python3
"""top_faixas.py ID_OU_LINK_DO_ALBUM_APPLE [N] [pais]
As N faixas mais populares do disco (padrão 3), uma por linha: "Artista - Faixa".
Fonte: a ordem das músicas populares do artista na página pública do Apple Music, completada com a estrela do disco.
Serve para qualquer serviço de música, porque a saída é só texto. Não chuta: se faltar, devolve menos e avisa no stderr."""
import json, re, sys, urllib.request
for s in (sys.stdout, sys.stderr):
    if hasattr(s, "reconfigure"): s.reconfigure(encoding="utf-8")
if len(sys.argv) < 2: sys.exit(__doc__)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15"}
def abrir(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20) as r: return r.read().decode("utf-8", "replace")
def nome(t):  # sem "(2018 Remaster)", "[Remastered]" etc.
    return re.sub(r"\s*[\(\[][^)\]]*remaster[^)\]]*[\)\]]|\s+-\s+.*remaster.*$", "", t, flags=re.I).strip()
def chave(t): return re.sub(r"\W+", "", nome(t).lower())
m = re.fullmatch(r"\d+", sys.argv[1]) or re.search(r"/album/(?:[^/?]+/)?(\d+)", sys.argv[1])
if not m: sys.exit("não achei o número do álbum em: " + sys.argv[1])
alb = m[m.lastindex or 0]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
pais = (sys.argv[3] if len(sys.argv) > 3 else "BR").lower()
r = json.loads(abrir(f"https://itunes.apple.com/lookup?id={alb}&entity=song&country={pais}&limit=200"))["results"]
if not r: sys.exit(f"álbum {alb} não encontrado em {pais.upper()}")
faixas = {}
for x in r:
    if x.get("wrapperType") == "track": faixas.setdefault(chave(x["trackName"]), x)
top = []
def anda(o):
    if isinstance(o, dict):
        if o.get("title") and (o.get("contentDescriptor") or {}).get("kind") == "song": top.append(o["title"])
        for v in o.values(): anda(v)
    elif isinstance(o, list):
        for v in o: anda(v)
if r[0].get("artistViewUrl"):  # coletâneas de vários artistas não têm
    pag = re.search(r'<script[^>]*id="serialized-server-data"[^>]*>(.*?)</script>', abrir(r[0]["artistViewUrl"].split("?")[0]), re.S)
    if pag: anda(json.loads(pag[1]))
escolha = [k for k in dict.fromkeys(map(chave, top)) if k in faixas]
if len(escolha) < n:
    for i in re.findall(r'"storeAdamID":"(\d+)"(?:(?!"showPopularityIndicator").)*?"showPopularityIndicator":true', abrir(f"https://music.apple.com/{pais}/album/{alb}"), re.S):
        k = next((k for k, x in faixas.items() if str(x["trackId"]) == i), None)
        if k and k not in escolha: escolha.append(k)
for k in escolha[:n]: print(f'{faixas[k]["artistName"]} - {nome(faixas[k]["trackName"])}')
if len(escolha) < n: print(f"FALTAM {n - len(escolha)}", file=sys.stderr)
