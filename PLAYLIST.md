# Playlist automática (opcional)
Cada álbum guardado manda as 3 faixas mais populares para uma playlist sua. A escolha das faixas funciona com qualquer serviço de música; o que muda é como elas chegam à playlist.

| Modo | Para quem | O que acontece |
|---|---|---|
| `atalho` | Apple Music, com o agente num Mac | o agente roda um atalho, e o app Playlisty monta a playlist |
| `arquivo` | qualquer serviço e computador | as faixas se juntam em `~/.guardar/playlist.txt`, e você importa quando quiser |
| `nenhum` | quem não quer | nada (padrão) |

**Situação:** a criação da playlist foi testada no iPhone. No Mac, o atalho travou com a tela bloqueada, e com ela desbloqueada ainda falta testar. Se travar, as faixas continuam no arquivo.

## Modo `atalho`
Precisa do app **Playlisty for Apple Music** (App Store; confira o preço e os limites da versão grátis) no Mac, já aberto uma vez e com acesso ao Apple Music. Os nomes podem mudar um pouco conforme a versão.

1. No app **Atalhos**, crie um atalho chamado **Guardar playlist** que receba **Texto**.
2. Adicione a ação do Playlisty que cria playlist a partir de link ou texto e preencha:
   - Link ou texto: **Entrada do Atalho**
   - Nome: o mesmo de `playlist.nome` no `config.json`
   - Salvar em segundo plano: **ligado**
   - Acrescentar se a playlist já existir: **ligado**
   - Substituir a playlist: **desligado**
   - Mínimo de faixas: **2** (o padrão, 10, recusa listas curtas)
3. Peça ao agente um teste com um álbum, com a tela desbloqueada. No aviso de permissão, escolha **Sempre Permitir**.

Aberto com um toque, o atalho reclama de texto vazio. É normal: quem manda as faixas é o agente.

## Modo `arquivo`
O arquivo tem uma faixa por linha, `Artista - Faixa`. Cole num importador que aceite texto e trabalhe com o seu serviço. Depois de importar, diga ao agente "já importei", e ele esvazia o arquivo.
