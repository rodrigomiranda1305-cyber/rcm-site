# Site da RCM Distribuidora

Site estático (HTML, CSS e um JS pequeno), publicado pelo GitHub Pages a partir de `docs/`.

- Prévia: https://rodrigomiranda1305-cyber.github.io/rcm-site/
- Textos: `fontes/conteudo.py`. Visual: `fontes/estilo.css`. Comportamento: `fontes/site.js`.
- WhatsApp, domínio, Pixel, GA4 e banco de leads: `fontes/config.json`.
- Montar de novo: `py -I fontes/montar.py` (não edite `docs/` à mão, exceto `img`, `video` e `fonte`).

## Para valer (sair da prévia)
1. Em `fontes/config.json`, troque `base` pelo domínio próprio e ponha `previa: false` (libera o Google).
2. Crie `docs/CNAME` com o domínio e aponte o DNS para o GitHub Pages.
3. Monte, publique e envie `sitemap.xml` no Google Search Console.
4. Se ligar um banco para os dados do formulário (`leads_url`), atualize também a política de privacidade.
