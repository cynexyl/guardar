#!/usr/bin/env python3
"""Fila do atalho Guardar. O arquivo da fila só é lido, nunca alterado.
fila.py               lista links novos (JSON)
fila.py --feito URL   marca como tratado
fila.py --falhou URL  conta uma falha; na terceira sai da fila (imprime DESISTIU)
fila.py --checar      para a rotina: {"wakeAgent": true|false}
Configuração e estado: ~/.guardar/ (config.json, feitos.txt, falhas.txt)."""
import json, os, re, sys
from pathlib import Path
from urllib.parse import urlparse
CASA = Path(os.environ.get("GUARDAR_CASA") or Path.home() / ".guardar")
CASA.mkdir(parents=True, exist_ok=True)
CONF = json.loads((CASA / "config.json").read_text(encoding="utf-8")) if (CASA / "config.json").exists() else {}
FILA = Path(CONF.get("fila") or "~/Library/Mobile Documents/iCloud~is~workflow~my~workflows/Documents/guardar.txt").expanduser()
FEITOS, FALHAS = CASA / "feitos.txt", CASA / "falhas.txt"
def limpo(u):
    h = urlparse(u).hostname or ""
    if any(h == d or h.endswith("." + d) for d in ("instagram.com", "tiktok.com")): u = re.split(r"[?#]", u)[0].rstrip("/")
    return u
def linhas(f): return f.read_text().split() if f.exists() else []
def soma(f, u):
    with f.open("a") as a: a.write(u + "\n")
def novos():
    if not FILA.exists(): return []
    fora = set(linhas(FEITOS))
    achados = re.findall(r'https?://[^\s<>"]+', FILA.read_text(errors="replace"))
    return [u for u in dict.fromkeys(map(limpo, achados)) if u not in fora]
op = sys.argv[1] if len(sys.argv) > 1 else ""
if op == "--feito": soma(FEITOS, limpo(sys.argv[2]))
elif op == "--falhou":
    u = limpo(sys.argv[2]); soma(FALHAS, u)
    if linhas(FALHAS).count(u) >= 3: soma(FEITOS, u); print("DESISTIU")
    else: print("TENTAR DE NOVO")
elif op == "--checar": print(json.dumps({"wakeAgent": bool(novos())}))
else: print(json.dumps(novos(), indent=1))
