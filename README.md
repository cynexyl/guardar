# Guardar
Você vê um Reel, um TikTok ou um link bom no celular, toca em **Compartilhar > Guardar**, e ele vira uma nota organizada no seu Obsidian.

| Você compartilha | Vira |
|---|---|
| Vídeo de receita | receita com ingredientes e preparo |
| "5 discos para ouvir" | linhas na lista de álbuns, com link do Apple Music |
| Vídeo de jogo | linha na lista de jogos |
| Post com produtos | nota com link e preço de cada item |
| Dica, projeto, artigo | nota com resumo, na lista de links |

## Como funciona
```
iPhone (atalho) → guardar.txt no iCloud → agente no Mac, a cada 15 min → Obsidian
```

## O que precisa
- iPhone e Mac na mesma conta do iCloud, com o iCloud Drive ligado
- Obsidian, com o cofre acessível no Mac
- [OpenBot](https://openbot.run), ou outro agente que leia skills e rode comandos
- `ffmpeg` (`brew install ffmpeg`) e Python 3

O Mac precisa estar ligado para arquivar. Se estiver desligado, os links esperam na fila.

## Instalar
Peça ao seu agente:

> Clone o repositório https://github.com/cynexyl/guardar-obsidian em ~/guardar-obsidian, leia skills/guardar/SKILL.md, instale como skill e me ajude a configurar.

Ele pergunta onde fica o seu cofre e o que você quer guardar, ajuda a montar o [atalho no iPhone](ATALHO.md) e testa com um link. Nada é gravado no cofre antes do seu sim.

Se o repositório estiver privado, aceite antes o convite do GitHub e entre com a sua conta no Mac (`gh auth login`).

## Atualizar
> Atualize ~/guardar-obsidian com git pull e reinstale a skill guardar.

Suas configurações ficam em `~/.guardar/` e não são tocadas.

## Limites conhecidos
- Post privado ou apagado não dá para ler. Após três tentativas, o agente desiste e avisa.
- Carrossel de fotos do Instagram pode vir incompleto; a nota diz quando isso acontece.
- Algumas lojas pedem login ou verificação; o item fica como "link pendente".
- TikTok e Instagram mudam de vez em quando, e a leitura pode parar até um ajuste.
