# Empresa Inteligente — site do webinário

| Página | Arquivo | URL |
|---|---|---|
| Captura — tráfego pago (home) | `public/index.html` | `/` |
| Captura — orgânico | `public/organico/index.html` | `/organico/` |
| Obrigado | `public/obrigado/index.html` | `/obrigado/` |

Só a pasta `public/` é publicada.

A página orgânica é gerada a partir da de tráfego: edite `public/index.html` e rode `python3 scripts/gerar-organico.py`.

## Rodar localmente
```bash
npm install
npm start
```

## Ambientes

| Ambiente | Branch | Uso |
|---|---|---|
| production | `main` | site no ar, com pixels ativos |
| develop | `develop` | testes; pixels desligados, página não indexada, faixa "Ambiente de teste" |

Fluxo: alterações entram em `develop` → conferir no ambiente develop → com aprovação do dono, merge de `develop` em `main` → produção atualiza. Detalhes em `CLAUDE.md`.

O ambiente é detectado pelo domínio: qualquer domínio com `develop`, `staging` ou `-dev`, além de `localhost`, é tratado como teste.

## Publicar no Railway
1. New Project → Deploy from GitHub repo → este repositório (ambiente `production`, branch `main`).
2. No seletor de ambientes do projeto → New Environment → `develop`.
3. No ambiente `develop`, abra o serviço → Settings → Source → Branch: `develop`.
4. Em cada ambiente: Settings → Networking → Generate Domain.

O Railway roda `npm start` e entrega a porta em `$PORT`.

## Configurar antes dos anúncios
- `public/obrigado/index.html` → `PAGE_CONFIG`: link do grupo de WhatsApp, Pixel do Facebook, Google Ads ID e rótulo de conversão.
- `public/index.html` → `TRACKING`: Pixel do Facebook e Google Ads ID; `HOTMART_SEND_URL` é o formulário do Hotmart Send que recebe os e-mails.
