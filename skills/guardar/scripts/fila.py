#!/usr/bin/env python3
"""Fila de links do Guardar. Funciona em macOS, Windows e Linux.
fila.py               lista links novos (JSON)
fila.py --por URL     põe um link na fila à mão
fila.py --feito URL   marca como tratado
fila.py --falhou URL  conta uma falha; na terceira sai da fila (imprime DESISTIU)
fila.py --checar      para a rotina: {"wakeAgent": true|false}
fila.py --parear      mostra quem escreveu ao bot do Telegram, para achar o telegram_chat
Estado em ~/.guardar/: config.json, telegram_token, fila.txt, feitos.txt, falhas.txt.
Entradas: fila.txt, o arquivo sincronizado em "fila" (só lido) e o bot do Telegram."""
import json, os, re, sys, urllib.request
from pathlib import Path
from urllib.parse import urlparse
CASA = Path(os.environ.get("GUARDAR_CASA") or Path.home() / ".guardar")
CASA.mkdir(parents=True, exist_ok=True)
def ler(f): return f.read_text(encoding="utf-8", errors="replace") if f.exists() else ""
CONF = json.loads(ler(CASA / "config.json") or "{}")
CAIXA, FEITOS, FALHAS, OFFSET = (CASA / n for n in ("fila.txt", "feitos.txt", "falhas.txt", "telegram_offset"))
def limpo(u):
    h = urlparse(u).hostname or ""
    if any(h == d or h.endswith("." + d) for d in ("instagram.com", "tiktok.com")): u = re.split(r"[?#]", u)[0].rstrip("/")
    for c, x in (("'", "%27"), ("`", "%60"), ("$", "%24"), ("\\", "%5C")): u = u.replace(c, x)  # o link vai parar num comando do agente
    return u
def urls(t): return re.findall(r'https?://[^\s<>"]+', t)
def soma(f, u):
    with f.open("a", encoding="utf-8") as a: a.write(u + "\n")
def telegram():
    """Mensagens novas do bot. Nunca imprime o token, nem em erro."""
    token = ler(CASA / "telegram_token").strip()
    if not token: return []
    base = os.environ.get("GUARDAR_TELEGRAM_API") or "https://api.telegram.org"
    try:
        with urllib.request.urlopen(f"{base}/bot{token}/getUpdates?offset={ler(OFFSET).strip() or 0}", timeout=20) as r:
            return json.load(r)["result"]
    except Exception as e:
        print(f"Telegram não respondeu ({type(e).__name__} {getattr(e, 'code', '')})", file=sys.stderr); return []
def receber():
    dono = CONF.get("telegram_chat")
    if not dono: return
    for m in telegram():
        msg = m.get("message") or {}
        if str((msg.get("chat") or {}).get("id")) == str(dono):
            for u in urls((msg.get("text") or "") + " " + (msg.get("caption") or "")): soma(CAIXA, u)
        OFFSET.write_text(str(m["update_id"] + 1))
def novos():
    receber()
    texto = ler(CAIXA) + "\n" + (ler(Path(CONF["fila"]).expanduser()) if CONF.get("fila") else "")
    fora = set(ler(FEITOS).split())
    return [u for u in dict.fromkeys(map(limpo, urls(texto))) if u not in fora]
op = sys.argv[1] if len(sys.argv) > 1 else ""
if op == "--por": soma(CAIXA, sys.argv[2])
elif op == "--feito": soma(FEITOS, limpo(sys.argv[2]))
elif op == "--falhou":
    u = limpo(sys.argv[2]); soma(FALHAS, u)
    if ler(FALHAS).split().count(u) >= 3: soma(FEITOS, u); print("DESISTIU")
    else: print("TENTAR DE NOVO")
elif op == "--parear":
    for m in telegram():
        c = (m.get("message") or {}).get("chat") or {}
        print(json.dumps({"telegram_chat": c.get("id"), "nome": c.get("first_name"), "tipo": c.get("type")}))
elif op == "--checar": print(json.dumps({"wakeAgent": bool(novos())}))
else: print(json.dumps(novos(), indent=1))
