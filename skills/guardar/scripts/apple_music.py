#!/usr/bin/env python3
"""apple_music.py "Artista Álbum": candidatos no Apple Music Brasil (JSON: artista, album, ano, link)."""
import json, subprocess, sys
r = subprocess.run(["curl", "-sSG", "-m", "20", "https://itunes.apple.com/search", "--data-urlencode", "term=" + sys.argv[1],
                    "-d", "country=BR", "-d", "entity=album", "-d", "limit=5"], capture_output=True, text=True, check=True)
print(json.dumps([{"artista": x["artistName"], "album": x["collectionName"], "ano": x["releaseDate"][:4],
                   "link": x["collectionViewUrl"].split("?")[0]} for x in json.loads(r.stdout)["results"]], ensure_ascii=False, indent=1))
