#!/usr/bin/env python3
"""musica.py "Artista Álbum" [servico] [pais]
servico: apple, deezer, spotify, youtube ou nenhum (padrão). pais: código de 2 letras (padrão BR).
Imprime candidatos em JSON: artista, album, ano, link, tipo do link (album ou busca) e apple_id, que o top_faixas.py usa.
Spotify e YouTube Music exigem chave para achar o álbum exato, então o link é de busca."""
import json, sys, urllib.parse, urllib.request
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
termo = sys.argv[1]
servico = sys.argv[2] if len(sys.argv) > 2 else "nenhum"
pais = sys.argv[3] if len(sys.argv) > 3 else "BR"
if servico not in ("apple", "deezer", "spotify", "youtube", "nenhum"): sys.exit("serviço desconhecido: " + servico)
def api(url, **q):
    with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(q), timeout=20) as r: return json.load(r)
def saida(artista, album, ano, link, tipo, apple_id=None): return {"artista": artista, "album": album, "ano": ano, "link": link, "tipo": tipo, "apple_id": apple_id}
if servico == "deezer":
    r = [saida(x["artist"]["name"], x["title"], None, x["link"], "album") for x in api("https://api.deezer.com/search/album", q=termo, limit=5).get("data", [])]
else:
    r = []
    for x in api("https://itunes.apple.com/search", term=termo, country=pais, entity="album", limit=5)["results"]:
        a, b = x["artistName"], x["collectionName"]; q = urllib.parse.quote(a + " " + b, safe="")
        link = {"apple": x["collectionViewUrl"].split("?")[0], "spotify": "https://open.spotify.com/search/" + q,
                "youtube": "https://music.youtube.com/search?q=" + q}.get(servico)
        r.append(saida(a, b, x["releaseDate"][:4], link, "album" if servico == "apple" else "busca" if link else None, x["collectionId"]))
print(json.dumps(r, ensure_ascii=False, indent=1))
