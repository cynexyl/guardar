# Como o link sai do celular
Escolha uma entrada. Dá para usar mais de uma.

| Entrada | Celular | Computador | Trabalho |
|---|---|---|---|
| **A. Telegram** (recomendada) | iPhone ou Android | qualquer um | criar um bot, uns 3 minutos |
| **B. Atalho do iPhone** | iPhone | Mac, ou Windows com iCloud | montar um atalho |
| **C. Arquivo sincronizado** | Android ou outro | qualquer um | depende do app |
| **D. Chat do agente** | qualquer um | qualquer um | nenhum, mas sem fila automática |

## A. Telegram
1. No Telegram, abra o **@BotFather**, mande `/newbot` e siga as perguntas. Ele devolve um **token**, que é como uma senha: não mande no chat do agente.
2. No computador, crie o arquivo `telegram_token` dentro da pasta `.guardar`, na sua pasta de usuário, só com o token.
   No macOS e no Linux, feche o acesso: `chmod 600 ~/.guardar/telegram_token`
3. Abra o seu bot no Telegram e mande "oi".
4. O agente roda `fila.py --parear`, acha a sua conversa e grava o número em `telegram_chat`. Mensagens de outras pessoas são ignoradas.

**Para usar:** Compartilhar > Telegram > seu bot.

O Telegram guarda as mensagens por até 24 horas. Se o computador ficar desligado mais que isso, mande os links de novo. Use um bot só para isto: outro programa lendo o mesmo bot tira links da fila.

## B. Atalho do iPhone
Ele acrescenta o link ao arquivo `guardar.txt`, no iCloud Drive. Os nomes das ações podem mudar um pouco conforme a versão do iOS.

1. Abra o app **Atalhos**, toque em **+** e dê o nome **Guardar**.
2. Nos detalhes do atalho (**ⓘ**), ligue **Mostrar na Folha de Compartilhamento**.
3. No bloco "Receber" que aparece no topo, deixe só **URLs** e **Texto**.
4. Adicione a ação de **acrescentar a um arquivo de texto** (em inglês, *Append to Text File*):
   - Texto: **Entrada do Atalho**
   - Pasta: a **Shortcuts** do iCloud Drive
   - Caminho do arquivo: `guardar.txt`
   - **Criar Nova Linha**: ligado
5. Opcional: adicione **Mostrar Notificação** com o texto "Guardado".

**Para usar:** no Instagram ou no TikTok, toque em Compartilhar, abra a folha do iPhone (às vezes em "Mais" ou "Compartilhar em...") e escolha **Guardar**.

**Para testar:** compartilhe um link e veja no app Arquivos se `guardar.txt` apareceu na pasta Shortcuts. O iCloud pode levar alguns minutos para levar o arquivo ao computador.

**No computador:** ponha o caminho do arquivo em `fila`, no `config.json`. No Mac, costuma ser `~/Library/Mobile Documents/iCloud~is~workflow~my~workflows/Documents/guardar.txt`. No Windows, procure `guardar.txt` na pasta do iCloud Drive.

## C. Arquivo sincronizado
Qualquer app que acrescente o link compartilhado a um arquivo de texto serve, desde que o arquivo chegue ao computador (Syncthing, Dropbox ou parecido). No Android, apps de automação como Tasker e MacroDroid fazem isso. Ponha o caminho em `fila`, no `config.json`.

## D. Chat do agente
Cole o link na conversa e peça "guarda isso".
