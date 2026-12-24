# Site da RCM Distribuidora

Site estático (HTML, CSS e um JS pequeno), publicado pelo GitHub Pages a partir de `docs/`.

- Prévia: https://rodrigomiranda1305-cyber.github.io/rcm-site/
- Montar de novo: `py -I fontes/montar.py` (não edite `docs/` à mão, exceto `img`, `video` e `fonte`).

## Onde fica cada coisa
- Textos das páginas, vídeo e máquinas: `fontes/conteudo.py`. Guias: `fontes/guias.py`.
- Visual: `fontes/estilo.css`. Comportamento (chaves, vídeo, formulário, medição): `fontes/site.js`.
- Máquinas que ligam e desligam: `fontes/maquinas.py` (peças e movimento) e `fontes/preparar_maquinas.py` (corta as fotos em peças; também gera a foto do topo e as fotos do WhatsApp).
- Fotos do funil e do Drive: `fontes/preparar_imagens.py`.
- Originais das fotos e montagem do vídeo: pasta `../originais`, fora deste repositório.
- WhatsApp, domínio, Pixel, GA4 e banco de leads: `fontes/config.json`.

## Regras do conteúdo
- Elevador só de 2,5 e 4 toneladas (sem 5 t).
- Alinhador, balanceadora e desmontadora só em foto preta.
- Foto do topo: loja com o caminhão lotado. Falta entrar a foto real da equipe na frente do caminhão.

## Para valer (sair da prévia)
1. Em `fontes/config.json`, troque `base` pelo domínio próprio e ponha `previa: false` (libera o Google).
2. Crie `docs/CNAME` com o domínio e aponte o DNS para o GitHub Pages.
3. Monte, publique e envie `sitemap.xml` no Google Search Console.
4. Ligue o site no Perfil da Empresa no Google (mesmo nome, endereço e telefone).
5. Se ligar um banco para os dados do formulário (`leads_url`), atualize também a política de privacidade.
