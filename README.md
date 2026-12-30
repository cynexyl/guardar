# Guardar
Você vê um Reel, um TikTok ou um link bom no celular, toca em **Compartilhar**, e ele vira uma nota organizada no seu app de notas.

| Você compartilha | Vira |
|---|---|
| Vídeo de receita | receita com ingredientes e preparo |
| "5 discos para ouvir" | linhas na lista de álbuns, com link do seu serviço de música |
| Os mesmos discos, se você quiser | as 3 faixas mais populares de cada um, numa [playlist](PLAYLIST.md) |
| Vídeo de jogo | linha na lista de jogos |
| Post com produtos | nota com link e preço de cada item |
| Dica, projeto, artigo | nota com resumo, na lista de links |

## Como funciona
```
celular (Compartilhar) → fila de links → agente no computador, a cada 15 min → suas notas
```

## Funciona com

| Parte | Opções |
|---|---|
| Celular | iPhone ou Android |
| Computador | macOS, Windows ou Linux |
| Notas | Obsidian, Logseq ou uma pasta de Markdown; Notion e outros, se o seu agente tiver conector |
| Música | Apple Music e Deezer (link do álbum), Spotify e YouTube Music (link de busca) ou nenhum |
| Agente | [OpenBot](https://openbot.run), ou outro que leia skills e rode comandos |

Precisa também de Python 3, `curl` e `ffmpeg`. O agente confere e diz como instalar o que faltar.

## Instalar
Peça ao seu agente:

> Clone o repositório https://github.com/cynexyl/guardar em ~/guardar, leia skills/guardar/SKILL.md, instale como skill e me ajude a configurar.

Ele pergunta o que você usa, ajuda a montar a [entrada de links no celular](ENTRADA.md) e testa com um link. Nada é gravado nas suas notas antes do seu sim.

Se o repositório estiver privado, aceite antes o convite do GitHub e entre com a sua conta no computador (`gh auth login`).

## Atualizar
> Atualize ~/guardar com git pull e reinstale a skill guardar.

Suas configurações ficam em `~/.guardar/` e não são tocadas.

## Limites conhecidos
- A playlist automática só existe para Apple Music com Mac; nos outros casos, as faixas saem num arquivo para importar.
- O computador precisa estar ligado para arquivar. Com o Telegram, os links esperam até 24 horas.
- Post privado ou apagado não dá para ler. Após três tentativas, o agente desiste e avisa.
- Carrossel de fotos do Instagram pode vir incompleto; a nota diz quando isso acontece.
- Algumas lojas pedem login ou verificação; o item fica como "link pendente".
- TikTok e Instagram mudam de vez em quando, e a leitura pode parar até um ajuste.
