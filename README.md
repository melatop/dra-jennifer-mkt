# Ebooks gratuitos · Dra. Jennifer Aragão

Páginas de captura publicadas no Netlify (deploy automático a cada push na branch `main`).

- `/a-selva-em-casa/` — A selva em casa (enriquecimento ambiental felino). Em stand by desde 14/12/2026: sem link no site, endereço principal não aponta mais para ela.
- `/servicos/` — página de apresentação, servida também no endereço principal (`/`, rewrite no netlify.toml) (serviços, como funciona a consulta em casa, sobre). Depoimentos aprovados entram em `servicos/depoimentos.json`; lista vazia esconde a seção.
- `/atendimento-domiciliar/` — pedido de atendimento domiciliar (formulário ligado ao Google Agenda via Apps Script; fonte de verdade e README completo no projeto "Dra Jennifer", pasta site-domiciliar/)

Contatos: Supabase `dra-jennifer-marketing`, tabela `public.leads` (o site só consegue inserir).
PDFs: Supabase Storage, bucket público `ebooks`.

Novo ebook = nova pasta `/<slug>/` com `index.html` e `img/`, mudando `CFG.ebook` e `CFG.pdfUrl`.
