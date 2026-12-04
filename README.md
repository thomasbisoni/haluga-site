# haluga.com.br

Site da HALUGA Locação de Equipamentos. A Cloudflare Pages publica a pasta `public/` a cada push na `main` (sem comando de build).

- Dados da empresa (WhatsApp, endereço, horário): bloco `CFG` no fim de `public/index.html`.
- Catálogo: lista `P` e fotos `IMG` em `public/index.html`; fotos em `public/img/`.
- Logo: só o original colorido (kit v3, versão cor fundo claro), sempre sobre branco.

## Publicação

A conta da Cloudflare da HALUGA é separada da do BBSA. Por isso o repositório **não** usa a integração GitHub da Cloudflare: quem publica é o GitHub Actions (`.github/workflows/deploy.yml`), a cada push na `main`, no projeto Pages `haluga-site`.

Segredos do repositório (Settings → Secrets and variables → Actions):
- `CLOUDFLARE_API_TOKEN`: token da conta HALUGA com permissão *Cloudflare Pages: Edit*.
- `CLOUDFLARE_ACCOUNT_ID`: ID da conta HALUGA.
