# Site Empresa Inteligente — instruções para o Claude

Site estático do webinário Empresa Inteligente, publicado no Railway (o nome do projeto no Railway pode mudar; não dependa dele).
Converse com o dono do projeto em português.

## Estrutura

| Página | Arquivo | URL |
|---|---|---|
| Captura — tráfego pago (home) | `public/index.html` | `/` |
| Captura — orgânico | `public/organico/index.html` | `/organico/` |
| Obrigado | `public/obrigado/index.html` | `/obrigado/` |
| Imagens | `public/assets/` | `/assets/...` |

Só a pasta `public/` vai ao ar (`serve.json` → `"public": "public"`). Nunca coloque arquivos internos dentro de `public/`.

**As duas páginas de captura são cópias.** Toda alteração de layout, texto, data, imagens ou formulário pedida para "a página de captura" vale para as duas (`public/index.html` e `public/organico/index.html`), salvo se o dono disser o contrário. As únicas diferenças permitidas entre elas são:
- caminhos relativos: na orgânica `../assets/` e `THANK_YOU_URL = "../obrigado/"`;
- `LEAD_SOURCE` (`"trafego"` / `"organico"`) e `DEFAULT_UTM_SOURCE` (`""` / `"organico"`);
- o comentário que identifica a página orgânica.
Confira depois de cada alteração (a saída deve mostrar só essas linhas):
```bash
diff <(sed 's#\.\./assets/#assets/#g' public/organico/index.html) public/index.html
```

Configurações que o dono pode pedir para trocar:
- `public/obrigado/index.html` → `PAGE_CONFIG`: link do grupo de WhatsApp, Pixel do Facebook, Google Ads ID, rótulo de conversão, data/hora do webinário (`WEBINAR_START`, horário de Brasília `-03:00`).
- `public/index.html` e `public/organico/index.html` → `TRACKING` (pixels), `HOTMART_SEND_URL`/`HOTMART_HONEYPOT` (formulário do Hotmart Send que recebe os leads; o mesmo nas duas), `THANK_YOU_URL`.
- Pixel da Meta: `3215295012195052` (nas duas páginas). PageView nas duas; Lead dispara no envio do formulário das páginas de captura, depois do envio ao Hotmart, com `content_name` = `trafego` ou `organico` (não na página de obrigado, para não contar em dobro). A orgânica envia `utm_source=organico` ao Hotmart quando o link não traz UTM.
- Datas e textos do evento aparecem nas duas páginas: ao trocar a data, troque em todos os lugares (topo, Programação, descrição/meta, contador).

## Ambientes

| Ambiente Railway | Branch | Deploy |
|---|---|---|
| develop | `develop` | automático a cada push na `develop` |
| production | `main` | automático a cada push na `main` |

Em develop/localhost o próprio site desliga os pixels, aplica `noindex` e mostra a faixa "Ambiente de teste" (detecção pelo domínio: `develop`, `staging`, `-dev`, `localhost`).

## Fluxo de atualização (regra do dono — siga sempre)

1. **Pedido de alteração/atualização** → trabalhe na branch `develop` (`git checkout develop && git pull`).
2. Faça a alteração e teste localmente antes de enviar:
   - `npm install` (se preciso) e `PORT=3000 npm start`;
   - abra com Playwright em 1280px e 390px, confira a mudança, ausência de erros de console e de rolagem horizontal; teste o envio do formulário levando a `/obrigado/`.
3. **Envie para develop sem pedir permissão**: commit + `git push origin develop`. Isso está autorizado de forma permanente.
4. Confira o deploy do develop (ver "Checar deploy" abaixo) e avise o dono: o que mudou, que está no ambiente develop, e pergunte se pode subir para produção.
5. **Produção só com autorização explícita do dono na conversa atual** ("pode subir", "sobe para produção", "aprovado"…). Autorização dada para uma alteração não vale para a próxima.
   Com a autorização:
   ```bash
   git checkout main && git pull
   git merge --ff-only develop   # se não for fast-forward, pare e explique ao dono
   git push origin main
   git checkout develop
   ```
6. Confira o deploy de produção e avise o dono com o resultado.

Nunca faça push direto na `main` com alterações que não passaram pela `develop`. Nunca use `--force` na `main`.

## Checar deploy

O Railway registra os deploys no GitHub (repositório público):
```bash
curl -s https://api.github.com/repos/Rafaelmartinscastro/lp-empresa-inteligente/deployments
curl -s https://api.github.com/repos/Rafaelmartinscastro/lp-empresa-inteligente/deployments/<ID>/statuses
```
O campo `environment` vem como `<nome do projeto> / develop` ou `<nome do projeto> / production`: identifique o ambiente pelo final (`/ develop`, `/ production`), nunca pelo nome do projeto. Confira se o `sha` é o do seu commit e se o status chegou a `success` (leva ~1–2 min).
Os domínios `*.up.railway.app` podem estar bloqueados pela rede da sessão; se precisar abrir o site, peça os endereços ao dono.
