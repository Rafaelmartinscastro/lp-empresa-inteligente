#!/usr/bin/env python3
"""Gera public/organico/index.html a partir de public/index.html (captura de tráfego).

As duas páginas de captura são iguais, exceto pelo que está em TROCAS abaixo.
Sempre edite public/index.html e rode:  python3 scripts/gerar-organico.py
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM = RAIZ / "public" / "index.html"
DESTINO = RAIZ / "public" / "organico" / "index.html"

# (texto na página de tráfego, texto na página orgânica, quantas vezes aparece)
TROCAS = [
    ('src="assets/', 'src="../assets/', 3),
    ('const THANK_YOU_URL = "obrigado/";', 'const THANK_YOU_URL = "../obrigado/";', 1),
    ('const LEAD_SOURCE = "trafego";', 'const LEAD_SOURCE = "organico";', 1),
    ('const DEFAULT_UTM_SOURCE = "";', 'const DEFAULT_UTM_SOURCE = "organico";', 1),
    ('handler.send.hotmart.com/subscription/jruke9r?', 'handler.send.hotmart.com/subscription/95uOnWy?', 1),
    ('const HOTMART_HONEYPOT = "b_jruke9r";', 'const HOTMART_HONEYPOT = "b_95uOnWy";', 1),
    ('<title>Empresa Inteligente — Webinário ao vivo e gratuito</title>',
     '<title>Empresa Inteligente — Webinário ao vivo e gratuito</title>\n'
     '<!-- Página de captura ORGÂNICO. Gerada por scripts/gerar-organico.py a partir de public/index.html: não edite à mão. -->', 1),
]

html = ORIGEM.read_text(encoding="utf-8")
for antes, depois, vezes in TROCAS:
    achou = html.count(antes)
    if achou != vezes:
        raise SystemExit(f"Esperava {vezes}x e achei {achou}x: {antes!r}. Ajuste TROCAS em {Path(__file__).name}.")
    html = html.replace(antes, depois)
DESTINO.parent.mkdir(parents=True, exist_ok=True)
DESTINO.write_text(html, encoding="utf-8")
print(f"OK: {DESTINO.relative_to(RAIZ)} gerado a partir de {ORIGEM.relative_to(RAIZ)}")
