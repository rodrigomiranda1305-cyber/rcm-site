# Site da RCM Distribuidora

Site estático (HTML, CSS e um JS pequeno), publicado pelo GitHub Pages a partir de `docs/`.

- Prévia: https://rodrigomiranda1305-cyber.github.io/rcm-site/
- Montar de novo: `py -I fontes/montar.py` (não edite `docs/` à mão, exceto `img`, `video` e `fonte`).

## Onde fica cada coisa
- Textos das páginas, vídeo e máquinas: `fontes/conteudo.py`. Guias: `fontes/guias.py`.
- Visual: `fontes/estilo.css`. Comportamento (chaves, vídeo, formulário, medição): `fontes/site.js`.
- Máquinas: `fontes/maquinas.py` (só o elevador sobe e desce, sozinho) e `fontes/preparar_maquinas.py` (corta as fotos em peças; também gera a foto do topo e as fotos do WhatsApp).
- Foto do topo: em `../originais`, `montar_fachada_limpa.py` (tira a vizinhança), `letreiro.py` (letreiro branco nítido) e `montar_fachada_cidade.py` (centraliza e põe a cidade em volta).
- Fotos do funil e do Drive: `fontes/preparar_imagens.py`.
- Originais das fotos e montagem do vídeo: pasta `../originais`, fora deste repositório.
- WhatsApp, domínio, Pixel, GA4 e banco de leads: `fontes/config.json`.

## Regras do conteúdo
- Elevador só de 2,5 e 4 toneladas (sem 5 t).
- Alinhador, balanceadora e desmontadora só em foto preta.
- Foto do topo: loja e caminhão lotado centralizados, letreiro todo branco, cidade em volta (feita por IA), branco reluzente. A frase fica fora do céu, em branco no azul. A foto da equipe fica para depois (Rodrigo, 24/12/2026).
- Elevador sozinho em destaque, sem botão: 5 s parado, sobe, 5 s parado, desce. As outras máquinas ficam paradas, só com a foto original, sem nada desenhado (Rodrigo, 24/12/2026).

## Para valer (sair da prévia)
1. Em `fontes/config.json`, troque `base` pelo domínio próprio e ponha `previa: false` (libera o Google).
2. Crie `docs/CNAME` com o domínio e aponte o DNS para o GitHub Pages.
3. Monte, publique e envie `sitemap.xml` no Google Search Console.
4. Ligue o site no Perfil da Empresa no Google (mesmo nome, endereço e telefone).
5. Se ligar um banco para os dados do formulário (`leads_url`), atualize também a política de privacidade.
