# haluga.com.br

Site da HALUGA Locação de Equipamentos. A Cloudflare Pages publica a pasta `public/` a cada push na `main` (sem comando de build).

- Dados da empresa (WhatsApp, endereço, horário): bloco `CFG` no fim de `public/index.html`.
- Catálogo: lista `P` e fotos `IMG` em `public/index.html`; fotos em `public/img/`.
- Logo: só o original colorido (kit v3, versão cor fundo claro), sempre sobre branco.

## Publicação

Worker `haluga-site` na conta Cloudflare "Default account", ligado a este repositório (Workers Builds). A cada push na `main` a Cloudflare roda `npx wrangler deploy`, que publica a pasta `public/` conforme o `wrangler.jsonc`. Não há comando de build.

## Blog (publicado pela Central Editorial)

- Cada artigo é uma pasta `conteudo/blog/<slug>/` com `artigo.json` e a imagem de capa. O formato completo está no topo de `tools/blog.py`.
- Para publicar: `python3 tools/blog.py` (precisa de Pillow), depois commit de `conteudo/blog/`, `public/blog/` e `public/robots.txt`, e push na `main`.
- `public/blog/` é gerada: não editar à mão. O visual fica em `public/blog/blog.css` e no próprio `tools/blog.py`.
- Categorias do blog: locacao-de-equipamentos, construcao-e-reforma, andaimes-e-trabalho-em-altura, jardinagem, limpeza, seguranca-na-obra, comparativos (>=3 fontes), materiais-de-construcao (>=3 fontes), economia-na-obra (>=2 fontes), novidades-da-construcao (>=3 fontes).
- Equipamentos citados no artigo usam os slugs de `tools/dados.py` (viram cards com link para a página do equipamento).
