# Ebooks gratuitos · Dra. Jennifer Aragão

Páginas publicadas no Netlify (site `jenniferaragao-vet`). Deploy automático só a cada push na branch `main`: veja "Publicação em lotes" abaixo.

- `/a-selva-em-casa/` — A selva em casa (enriquecimento ambiental felino). Em stand by desde 14/12/2026: sem link no site, endereço principal não aponta mais para ela.
- `/sombra-e-agua-fresca/` — Sombra e água fresca (guia rápido do calor, gatos e cães). Dois PDFs, o guia completo e a versão rápida, ficam na própria pasta, não no Supabase: trocar o arquivo e publicar já atualiza o download.
- `/servicos/` — página de apresentação, servida também no endereço principal (`/`, rewrite no netlify.toml) (serviços, como funciona a consulta em casa, sobre). Depoimentos: o carrossel lê a planilha "Depoimentos" (conta adminspatas) pelo Apps Script (`?action=depoimentos`), só linhas "Publicado" com autorização; publicar um depoimento é marcar "Publicado" na planilha, sem deploy. `servicos/depoimentos.json` é a cópia reserva usada se o script falhar (sincronizada com a planilha em 22/12/2026, 12 depoimentos).
- `/precos/` — valores da consulta em casa. Fica discreta de propósito (decisão do Pedro, 23/12/2026): o único link é "Consultar valores", na página inicial, depois dos depoimentos e abaixo do botão de agendar. O cliente escolhe Consulta (só animais, deslocamento incluso) ou Retorno (taxa de deslocamento pelo CEP). Para reajustar, mude `CONSULTA` e `TAXA` no script da página; o painel interno para simular e aprovar é https://claude.ai/artifact/XwAmLxrHTpFj5eXa3SC2PK. O botão leva a simulação para o formulário por `sessionStorage` (`simulacao`).
- `/atendimento-domiciliar/` — pedido de atendimento domiciliar (formulário ligado ao Google Agenda via Apps Script; fonte de verdade e README completo no projeto "Dra Jennifer", pasta site-domiciliar/)

Contatos: Supabase `dra-jennifer-marketing`, tabela `public.leads` (o site só consegue inserir).
PDFs: Supabase Storage, bucket público `ebooks`.

Pixel da Meta (ID 2134979957168594): em `/servicos/` (e `/`), `/precos/`, `/atendimento-domiciliar/`, `/depoimentos/`, `/a-selva-em-casa/` e `/sombra-e-agua-fresca/`. Registra PageView; nos ebooks, também `Lead` quando o cadastro é concluído; no agendamento, também `Schedule` quando o pedido é aceito pelo Apps Script (sem dados do formulário). O `autoConfig` fica `false` de propósito, para não coletar cliques e botões nas páginas com formulário. Manter desligada a correspondência avançada automática no Gerenciador de Eventos. A página de privacidade descreve esse uso.

Novo ebook = nova pasta `/<slug>/` com `index.html` e `img/`, mudando `CFG.ebook` e `CFG.pdfUrl` (o Pixel vai junto ao copiar uma página existente).

## Publicação em lotes (economia de créditos do Netlify)

- O Netlify publica a branch **`main`** (produção). Deploy previews de pull request estão desligados. A única branch deploy mantida é `previa` (prévia de posts), que só gera build quando recebe push.
- O trabalho do dia a dia vai para a branch **`dev`**, que não gera build. Pode ter quantos commits forem precisos.
- Para publicar um lote: merge de `dev` em `main` (um merge = um build).
  ```bash
  git checkout main && git pull
  git merge --no-ff dev -m "Lote: <resumo>"
  git push origin main
  git checkout dev && git merge main && git push origin dev
  ```
- Commit em `main` que não precisa ir ao ar (só documentação): colocar `[skip netlify]` na mensagem.
- Antes de editar, partir da `dev` atualizada (o Duet e outras conversas também mexem neste repositório).
