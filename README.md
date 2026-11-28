# Empresa Inteligente — site do webinário

| Página | Arquivo | URL |
|---|---|---|
| Captura (home) | `index.html` | `/` |
| Obrigado | `obrigado/index.html` | `/obrigado/` |

## Rodar localmente
```bash
npm install
npm start
```

## Publicar no Railway
New Project → Deploy from GitHub repo → escolha este repositório.
O Railway roda `npm start` e entrega a porta em `$PORT`. Depois, em Settings → Networking, gere um domínio ou conecte o seu.

## Configurar antes dos anúncios
- `obrigado/index.html` → `PAGE_CONFIG`: link do grupo de WhatsApp, Pixel do Facebook, Google Ads ID e rótulo de conversão.
- `index.html` → `TRACKING`: Pixel do Facebook e Google Ads ID; `FORM_ENDPOINT` para enviar os e-mails à sua ferramenta.
