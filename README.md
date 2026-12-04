# haluga.com.br

Site da HALUGA Locação de Equipamentos. A Cloudflare Pages publica a pasta `public/` a cada push na `main` (sem comando de build).

- Dados da empresa (WhatsApp, endereço, horário): bloco `CFG` no fim de `public/index.html`.
- Catálogo: lista `P` e fotos `IMG` em `public/index.html`; fotos em `public/img/`.
- Logo: só o original colorido (kit v3, versão cor fundo claro), sempre sobre branco.

## Publicação

Worker `haluga-site` na conta Cloudflare "Default account", ligado a este repositório (Workers Builds). A cada push na `main` a Cloudflare roda `npx wrangler deploy`, que publica a pasta `public/` conforme o `wrangler.jsonc`. Não há comando de build.
