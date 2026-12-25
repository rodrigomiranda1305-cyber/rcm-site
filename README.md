# Site da RCM Distribuidora

Site estático (HTML, CSS e um JS pequeno), publicado pelo GitHub Pages a partir de `docs/`.

- Prévia: https://rodrigomiranda1305-cyber.github.io/rcm-site/
- Montar de novo: `py -I fontes/montar.py` (não edite `docs/` à mão, exceto `img`, `video` e `fonte`).

## Onde fica cada coisa
- Textos das páginas, vídeo e máquinas: `fontes/conteudo.py`. Guias: `fontes/guias.py`.
- Visual: `fontes/estilo.css`. Comportamento (chaves, vídeo, formulário, medição): `fontes/site.js`.
- Máquinas: `fontes/maquinas.py` (só o elevador sobe e desce, sozinho) e `fontes/preparar_maquinas.py` (corta as fotos em peças; também gera as fotos do WhatsApp).
- Foto do topo: em `../originais`, `montar_fachada_limpa.py` (tira a vizinhança), `letreiro.py` (letreiro branco nítido) `montar_fachada_cidade.py` (centraliza e põe a cidade em volta) e `montar_equipe.py` (põe os três de uniforme na frente do caminhão). `fontes/preparar_topo.py` gera os tamanhos do site.
- **Foto do topo:** em `fontes/config.json`, `"foto_topo"`: `"loja"` (a de hoje) ou `"equipe"` (os três na frente do caminhão); depois rode `py -I fontes/preparar_topo.py` e `py -I fontes/montar.py`. A foto da equipe fica só no PC (`../originais/fachada-equipe.png`).
- Fotos do funil e do Drive: `fontes/preparar_imagens.py`.
- Originais das fotos e montagem do vídeo: pasta `../originais`, fora deste repositório.
- WhatsApp, domínio, Pixel, GA4 e banco de leads: `fontes/config.json`.

## Visual (25/12/2026)
- A única curva é o canto de cima à direita, tirado do logo da RCM (`--canto`). Foto reta; botão e campo com 4px.
- Equipamentos da página inicial: elevador grande em cima, as outras quatro lado a lado (duas a duas no celular), só a foto da máquina, sem "Ver detalhes" (Rodrigo, 25/12/2026: preferiu assim às fotos em uso ao lado). Tocar na foto ou no nome abre a página da máquina. Nada de bolinha numerada, risquinho laranja em cima de item ou fundo listrado.
- Antes de publicar mudança de visual, rode o detector de "cara de IA" (Impeccable, grátis, github.com/pbakaus/impeccable), sem telemetria: `DO_NOT_TRACK=1 npx -y impeccable@4.13.20 detect http://endereço-local/`. Em 25/12 deu zero em 6 páginas.

## Regras do conteúdo
- Rampa sempre toda preta: `../originais/rampas_pretas.py` troca a tinta amarela ou azul nas fotos (Rodrigo, 25/12/2026).
- Sem a seção "O que os clientes dizem" (Rodrigo, 25/12/2026). O vídeo dos clientes fica.
- Botão, formulário e mensagens falam só em "cadastro" ("Fazer cadastro", "Cadastrar"), nunca em "dados" (Rodrigo, 25/12/2026). Só a política de privacidade usa "dados", por ser o termo da lei.
- Elevador só de 2,5 e 4 toneladas (sem 5 t).
- Alinhador, balanceadora e desmontadora só em foto preta.
- Foto do topo: loja e caminhão lotado centralizados, letreiro todo branco, cidade em volta (feita por IA), branco reluzente. A frase fica fora do céu, em branco no azul. Sem pessoas: o Rodrigo testou a montagem com os três em 25/12/2026 e voltou para a foto sem eles (`"foto_topo": "loja"`).
- Elevador sozinho em destaque, sem botão: 5 s parado, sobe, 5 s parado, desce. As outras máquinas ficam paradas, só com a foto original, sem nada desenhado (Rodrigo, 24/12/2026).

## Para valer (sair da prévia)
1. Em `fontes/config.json`, troque `base` pelo domínio próprio e ponha `previa: false` (libera o Google).
2. Crie `docs/CNAME` com o domínio e aponte o DNS para o GitHub Pages.
3. Monte, publique e envie `sitemap.xml` no Google Search Console.
4. Ligue o site no Perfil da Empresa no Google (mesmo nome, endereço e telefone).
5. Se ligar um banco para os dados do formulário (`leads_url`), atualize também a política de privacidade.
