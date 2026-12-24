"""Monta o site da RCM Distribuidora em docs/ (GitHub Pages).
Uso: py -I fontes/montar.py            Configuração: fontes/config.json
previa=true deixa o site fora do Google (noindex). Ao ir para o domínio próprio: troque "base" e ponha previa=false."""
import json, os, html, datetime, hashlib
from urllib.parse import quote
from PIL import Image
import sys; sys.stdout.reconfigure(encoding='utf8'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conteudo import PAGINAS, HOME, ESCOLHAS, FALAS, PRIVACIDADE

AQUI = os.path.dirname(os.path.abspath(__file__)); DOCS = os.path.join(AQUI, '..', 'docs')
C = json.load(open(os.path.join(AQUI, 'config.json'), encoding='utf8')); BASE = C['base']; HOJE = datetime.date.today().isoformat()
e = lambda s: html.escape(s, quote=True)
ICONE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a9.9 9.9 0 0 0-8.5 15L2 22l5.1-1.4A10 10 0 1 0 12 2Zm0 18.1c-1.5 0-3-.4-4.200-1.200l-.3-.2-3 .8.8-2.900-.2-.3A8.100 8.100 0 1 1 12 20.100Zm4.500-6c-.2-.1-1.500-.7-1.700-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.200-.3.200-.5.100a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.200-.4.700-1.300.1-.2 0-.3 0-.4l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.100-.7.300-.8.900-1 2-.6 3.100a11 11 0 0 0 4.200 4.700c2 .9 2.800 1 3.800.8.600-.1 1.500-.6 1.700-1.200.2-.600.2-1.100.1-1.200l-.4-.1Z"/></svg>'
NAV = [('elevador-automotivo', 'Elevadores'), ('alinhador-3d', 'Alinhador 3D'), ('rampa-de-alinhamento', 'Rampas'), ('balanceadora-de-rodas', 'Balanceadoras'), ('desmontadora-de-pneus', 'Desmontadoras'), ('montar-centro-automotivo', 'Loja completa'), ('assistencia-tecnica', 'Assistência')]
INTERESSES = ['Elevador automotivo', 'Alinhador 3D', 'Rampa de alinhamento', 'Balanceadora', 'Desmontadora de pneus', 'Montar uma loja completa', 'Assistência técnica', 'Outro equipamento']

def zap(msg): return f"https://wa.me/{C['whatsapp']}?text={quote(msg)}"
def bt_zap(msg, origem, texto='Chamar no WhatsApp'): return f'<a class="bt bt-zap" href="{zap(msg)}" data-zap="{origem}"{' aria-label="Chamar no WhatsApp"' if origem == 'topo' else ''} target="_blank" rel="noopener">{ICONE}<span>{texto}</span></a>'
def acoes(msg, origem): return f'<div class="acoes" data-acoes>{bt_zap(msg, origem)}<a class="bt bt-dados" href="#contato">Deixar meus dados</a></div>'

def foto(r, nome, alt, tam='(max-width:820px) 100vw, 50vw', urgente=False):
    w, h = Image.open(f'{DOCS}/img/{nome}.webp').size
    peq = os.path.exists(f'{DOCS}/img/{nome}-560.webp')
    ss = f' srcset="{r}img/{nome}-560.webp 560w, {r}img/{nome}.webp {w}w" sizes="{tam}"' if peq else ''
    return f'<img src="{r}img/{nome}.webp"{ss} width="{w}" height="{h}" alt="{e(alt)}" ' + ('fetchpriority="high">' if urgente else 'loading="lazy" decoding="async">')

def perguntas(ps): return '<div class="perguntas">' + ''.join(f'<details><summary>{e(p)}</summary><p>{e(x)}</p></details>' for p, x in ps) + '</div>'

LOJA = {"@type": "Store", "@id": BASE + "#loja", "name": "RCM Distribuidora", "legalName": "RCM Distribuidora de Máquinas Equipamentos Peças e Serviços Ltda", "taxID": "05.582.129/0001-79",
        "description": "Venda, entrega, montagem e assistência de equipamentos para oficina: elevador automotivo, alinhador 3D, rampa, balanceadora e desmontadora.", "url": BASE, "logo": BASE + "img/logo-rcm-distribuidora.svg",
        "image": BASE + "img/compartilhar.jpg", "telephone": "+55 62 99607-8204", "foundingDate": "1989",
        "address": {"@type": "PostalAddress", "streetAddress": "Av. Independência, Qd. 08, Lt. 16, Jardim Monte Cristo", "addressLocality": "Aparecida de Goiânia", "addressRegion": "GO", "postalCode": "74968-350", "addressCountry": "BR"},
        "areaServed": [{"@type": "City", "name": "Goiânia"}, {"@type": "City", "name": "Aparecida de Goiânia"}, {"@type": "State", "name": "Goiás"}, {"@type": "State", "name": "Distrito Federal"}],
        "sameAs": ["https://www.instagram.com/rcm.equipamentos/", "https://www.facebook.com/rcmequipamentos.com.br/"]}

def pagina(slug, titulo, desc, corpo, msg, interesse='', ps=(), nome='', contato=True, img='compartilhar.jpg', migalha=True):
    r = '../' if slug else './'; url = BASE + (slug + '/' if slug else '')
    if slug == '404': r = BASE
    g = [LOJA, {"@type": "WebPage", "@id": url, "url": url, "name": titulo, "description": desc, "inLanguage": "pt-BR", "about": {"@id": BASE + "#loja"}}]
    if not slug: g.append({"@type": "WebSite", "url": BASE, "name": "RCM Distribuidora", "inLanguage": "pt-BR"})
    elif migalha: g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": BASE}, {"@type": "ListItem", "position": 2, "name": nome, "item": url}]})
    if ps: g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": x}} for p, x in ps]})
    menu = ''.join(f'<a href="{r}{s}/"{" aria-current=page" if s == slug else ""}>{n}</a>' for s, n in NAV)
    opts = ''.join(f'<option{" selected" if i == interesse else ""}>{i}</option>' for i in INTERESSES)
    form = f'''<section class="contato secao escuro" id="contato"><div class="meio"><div>
<h2>Diga o que você precisa e a RCM chama você</h2>
<p class="intro">Deixe seu nome e WhatsApp. Se tiver pressa, chame direto: é o mesmo atendimento.</p>
<div class="acoes">{bt_zap(msg, 'contato')}</div>
<address><div><strong>Venha ver os equipamentos montados</strong>Av. Independência, Qd. 08, Lt. 16<br>Jardim Monte Cristo, Aparecida de Goiânia, GO<br>CEP 74968-350</div>
<div><a href="https://www.google.com/maps/search/?api=1&amp;query={quote('RCM Distribuidora Av. Independência Jardim Monte Cristo Aparecida de Goiânia')}" target="_blank" rel="noopener">Abrir no Google Maps</a></div></address></div>
<form novalidate><h3>Deixar meus dados</h3>
<label>Nome<input name="nome" autocomplete="name" maxlength="80" required aria-describedby="erro-nome"><span class="erro" id="erro-nome" role="alert"></span></label>
<label>WhatsApp com DDD<input name="whatsapp" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="(62) 99999-9999" required aria-describedby="erro-whatsapp"><span class="erro" id="erro-whatsapp" role="alert"></span></label>
<label>Cidade<input name="cidade" autocomplete="address-level2" maxlength="80"></label>
<label>Do que você precisa?<select name="interesse">{opts}</select></label>
<button class="bt" type="submit">Enviar meus dados</button>
<p class="aviso" role="status" hidden></p>
<small>Usamos seus dados só para responder ao seu pedido. <a href="{r}privacidade/">Política de privacidade</a></small></form></div></section>''' if contato else ''
    barra = f'<div class="barra">{bt_zap(msg, "barra", "WhatsApp")}<a class="bt bt-dados" href="#contato">Deixar dados</a></div>' if contato else ''
    cfg = json.dumps({'raiz': r, 'whatsapp': C['whatsapp'], 'leads_url': C['leads_url'], 'leads_chave': C['leads_chave'], 'escolhas': ESCOLHAS if not slug or slug == 'elevador-automotivo' else {}}, ensure_ascii=False).replace('<', '\\u003c')
    med = ''
    if C['ga4_id']: med += f'<script async src="https://www.googletagmanager.com/gtag/js?id={C["ga4_id"]}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{C["ga4_id"]}")</script>'
    if C['meta_pixel_id']: med += '<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,"script","https://connect.facebook.net/en_US/fbevents.js");fbq("init","%s");fbq("track","PageView")</script>' % C['meta_pixel_id']
    robo = 'noindex, nofollow' if C['previa'] or slug == '404' else 'index, follow, max-image-preview:large'
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{robo}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="RCM Distribuidora"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f37421"><link rel="icon" href="{r}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="preload" href="{r}fonte/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{r}css/estilo.css?v={VCSS}">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)}</script>{med}</head><body>
<a class="pula" href="#conteudo">Pular para o conteúdo</a>
<div class="testeira"><div class="meio"><span>Desde 1989 em Aparecida de Goiânia</span><a class="tel" href="{zap(msg)}" data-zap="testeira" target="_blank" rel="noopener">WhatsApp {C['whatsapp_visivel']}</a></div></div>
<header class="topo"><div class="meio"><a href="{r}" aria-label="RCM Distribuidora, página inicial"><img src="{r}img/logo-rcm-distribuidora.svg" width="112" height="48" alt="RCM Distribuidora"></a><nav class="menu" aria-label="Equipamentos">{menu}</nav>{bt_zap(msg, 'topo')}</div></header>
<main id="conteudo">{corpo.replace('{r}', r)}{form}</main>
<footer class="rodape"><div class="meio"><div><img src="{r}img/logo-rcm-distribuidora.svg" width="130" height="55" alt="" loading="lazy"><p>RCM Distribuidora de Máquinas Equipamentos Peças e Serviços Ltda<br>CNPJ 05.582.129/0001-79</p></div>
<nav aria-label="Rodapé"><ul>{''.join(f'<li><a href="{r}{s}/">{t}</a></li>' for s, t in [(p['slug'], p['nome']) for p in PAGINAS])}</ul></nav>
<ul><li><a href="{zap(msg)}" data-zap="rodape" target="_blank" rel="noopener">WhatsApp {C['whatsapp_visivel']}</a></li><li><a href="https://www.instagram.com/rcm.equipamentos/" target="_blank" rel="noopener">Instagram @rcm.equipamentos</a></li><li>Av. Independência, Qd. 08, Lt. 16<br>Jardim Monte Cristo<br>Aparecida de Goiânia, GO</li><li><a href="{r}privacidade/">Política de privacidade</a></li></ul></div></footer>
{barra}''' + (f'<script>window.RCM_SITE={cfg}</script><script src="{r}js/site.js?v={VJS}" defer></script>' if contato else '') + '</body></html>'
    dest = f'{DOCS}/{slug}.html' if slug == '404' else os.path.join(DOCS, slug, 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True); open(dest, 'w', encoding='utf8', newline='\n').write(doc)

def copia(orig, pasta):
    t = open(os.path.join(AQUI, orig), encoding='utf8').read(); os.makedirs(f'{DOCS}/{pasta}', exist_ok=True)
    open(f'{DOCS}/{pasta}/{orig}', 'w', encoding='utf8', newline='\n').write(t); return hashlib.md5(t.encode()).hexdigest()[:8]
VCSS, VJS = copia('estilo.css', 'css'), copia('site.js', 'js')

def escolha():
    o = ESCOLHAS['leve']
    return f'''<section class="escolha secao"><div class="meio"><div><h2>Qual elevador serve para a sua oficina?</h2><p class="intro">Marque o veículo mais pesado que você costuma atender.</p>
<fieldset class="opcoes" data-escolha aria-label="Veículo mais pesado que você atende">{''.join(f'<label><input type="radio" name="veiculo" value="{k}"{" checked" if k == "leve" else ""}>{v["rotulo"]}</label>' for k, v in ESCOLHAS.items())}</fieldset></div>
<div class="resposta" aria-live="polite"><img src="{{r}}img/{o['img']}" width="1004" height="760" alt="{o['titulo']}" loading="lazy"><h3>{o['titulo']}</h3><p>{o['texto']}</p>{bt_zap(o['msg'], 'escolha', 'Pedir o preço deste elevador')}</div></div></section>'''

def home():
    H = HOME; r = '{r}'
    F = lambda n, a, t='(max-width:820px) 50vw, 25vw', **k: foto(r, n, a, t, **k)
    im = lambda n, alt, h: (lambda s: f'<img src="{r}img/{n}.webp" width="{s[0]}" height="{s[1]}" style="height:{h}px" alt="{e(alt)}" loading="lazy" decoding="async">')(Image.open(f'{DOCS}/img/{n}.webp').size)
    corpo = f'''<section class="abertura escuro"><div class="elev">
<div class="col col-e" aria-hidden="true"><img class="t" src="{r}img/col-esq-topo.webp" width="217" height="345" alt=""><i></i><img class="p" src="{r}img/col-esq-pe.webp" width="262" height="430" alt=""></div>
<div class="col col-d" aria-hidden="true"><img class="t" src="{r}img/col-dir-topo.webp" width="205" height="340" alt=""><i></i><img class="p" src="{r}img/col-dir-pe.webp" width="263" height="435" alt=""></div><div class="base" aria-hidden="true"></div>
<div class="sobe"><h1>{H['h1']}</h1><div class="bracos" aria-hidden="true"><img class="be" src="{r}img/braco-esq.webp" width="302" height="282" alt=""><img class="bd" src="{r}img/braco-dir.webp" width="274" height="284" alt=""></div></div>
<div class="embaixo"><p>{H['sub']}</p>{acoes(H['msg'], 'abertura')}<p class="nota">{H['nota']}</p></div><div class="chao" aria-hidden="true"></div></div></section>
<section class="secao"><div class="meio"><h2>Equipamentos para oficina, auto center e borracharia</h2><p class="intro">{H['vitrine']}</p>
<div class="vitrine">
<a href="{r}elevador-automotivo/"><div class="palco">{im('elevador-4t', 'Elevador automotivo Krebs de 4 toneladas, vermelho, duas colunas', 305)}</div><div class="leg"><h3>Elevador automotivo</h3><p>2,5, 4 e 5 toneladas. Linha Krebs, com assistência autorizada na RCM.</p></div></a>
<a href="{r}alinhador-3d/"><div class="palco">{im('alinhador-3d', 'Alinhador 3D RCM com torre, câmeras e alvos de roda', 300)}</div><div class="leg"><h3>Alinhador 3D</h3><p>Lê as quatro rodas por câmera e mostra o ajuste na tela.</p></div></a>
<a href="{r}balanceadora-de-rodas/"><div class="palco">{im('balanceadora', 'Balanceadora de rodas RCM com tampa de proteção', 205)}</div><div class="leg"><h3>Balanceadora</h3><p>Motorizada e automática.</p></div></a>
<a href="{r}desmontadora-de-pneus/"><div class="palco">{im('desmontadora', 'Desmontadora de pneus RCM', 235)}</div><div class="leg"><h3>Desmontadora</h3><p>Para borracharia e auto center.</p></div></a>
</div></div></section>{escolha()}
<section class="secao"><div class="meio">
<div class="par"><figure class="alta">{foto(r, 'rampa-de-alinhamento-pneumatica', 'Saveiro branca sobre rampa de alinhamento pneumática RCM')}</figure><div><h2>Rampa de alinhamento</h2><p class="intro">{H['rampa']}</p><p class="intro"><a href="{r}rampa-de-alinhamento/">Ver rampas de alinhamento</a></p></div></div>
<div class="par troca"><figure>{foto(r, 'centro-automotivo-com-elevadores', 'Centro automotivo com elevadores vermelhos RCM instalados e carros em serviço')}</figure><div><h2>Vai abrir uma loja? A gente monta com você</h2><p class="intro">{H['loja']}</p><p class="intro"><a href="{r}montar-centro-automotivo/">Ver o que entra em uma loja completa</a></p></div></div>
</div></section>
<section class="secao cinza"><div class="meio par"><div><h2>Da conversa ao equipamento funcionando</h2><ol class="passos">{''.join(f'<li><h3>{t}</h3><p>{x}</p></li>' for t, x in H['passos'])}</ol></div>
<div class="filme"><video src="{r}video/carga-elevadores.mp4" poster="{r}img/carga-elevadores-poster.webp" width="540" height="960" muted loop playsinline preload="none" aria-label="Empilhadeira tirando elevadores do caminhão na RCM"></video><button type="button">Ver vídeo</button></div></div></section>
<section class="secao"><div class="meio"><h2>Montados pela RCM, trabalhando todo dia</h2><div class="mural">{''.join(f'<figure{" class=larga" if l else ""}>{F(n, a, "(max-width:820px) 100vw, 50vw" if l else "(max-width:820px) 50vw, 25vw")}<figcaption>{c}</figcaption></figure>' for n, a, c, l in H['mural'])}</div></div></section>
<section class="secao cinza"><div class="meio"><h2>O que os clientes escreveram no Google</h2><div class="falas">{''.join(f'<blockquote><p>{x}</p><footer>{n}</footer></blockquote>' for n, x in FALAS)}</div></div></section>
<section class="secao"><div class="meio"><h2>Perguntas de quem está comprando</h2>{perguntas(H['perguntas'])}</div></section>'''
    pagina('', H['titulo'], H['desc'], corpo, H['msg'], ps=H['perguntas'])

home()
for p in PAGINAS:
    r = '{r}'; rec = p.get('recorte')
    if rec:
        w, h = Image.open(f'{DOCS}/img/{rec}.webp').size
        fig = f'<div class="recorte"><img src="{r}img/{rec}.webp" width="{w}" height="{h}" alt="{e(p["alt"])}" fetchpriority="high"></div>'
    else: fig = f'<figure class="alta">{foto(r, p["foto"], p["alt"], urgente=True)}</figure>'
    outros = ''.join(f'<a href="{r}{q["slug"]}/">{q["nome"]}</a>' for q in PAGINAS if q is not p)
    mural = ''.join(f'<figure{" class=larga" if l else ""}>{foto(r, n, a, "(max-width:820px) 50vw, 33vw")}<figcaption>{c}</figcaption></figure>' for n, a, c, l in p['mural'])
    corpo = f'''<div class="prod"><div class="meio"><nav class="trilha" aria-label="Você está em"><a href="{r}">Início</a><span aria-hidden="true">/</span>{p['nome']}</nav>
<div class="par"><div><h1>{p['h1']}</h1><p class="intro">{p['abre']}</p>{acoes(p['msg'], p['slug'])}</div>{fig}</div></div>
{escolha() if p['slug'] == 'elevador-automotivo' else ''}
<section class="secao{'' if p['slug'] == 'elevador-automotivo' else ' cinza'}"><div class="meio texto">{p['texto']}</div></section>
{f'<section class="secao"><div class="meio"><h2>{p["mural_titulo"]}</h2><div class="mural">{mural}</div></div></section>' if mural else ''}
<section class="secao cinza"><div class="meio"><h2>Perguntas frequentes</h2>{perguntas(p['perguntas'])}<h2 style="margin-top:64px">Veja também</h2><nav class="outros" aria-label="Outros equipamentos">{outros}</nav></div></section></div>'''
    pagina(p['slug'], p['titulo'], p['desc'], corpo, p['msg'], p['interesse'], p['perguntas'], p['nome'])
MSG = HOME['msg']
pagina('privacidade', 'Política de privacidade | RCM Distribuidora', 'Como a RCM Distribuidora usa os dados deixados neste site.', f'<section class="secao prod"><div class="meio texto">{PRIVACIDADE}</div></section>', MSG, nome='Política de privacidade', contato=False)
pagina('404', 'Página não encontrada | RCM Distribuidora', 'Esta página não existe.', f'<section class="secao prod"><div class="meio"><h1>Esta página não existe</h1><p class="intro">O endereço mudou ou foi digitado errado. Volte ao <a href="{BASE}">início</a> ou chame a RCM.</p>{acoes(MSG, "404").replace("#contato", BASE + "#contato")}</div></section>', MSG, contato=False, migalha=False)

urls = [''] + [p['slug'] + '/' for p in PAGINAS]
open(f'{DOCS}/sitemap.xml', 'w', encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{HOJE}</lastmod></url>' for u in urls) + '</urlset>\n')
open(f'{DOCS}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n'); open(f'{DOCS}/.nojekyll', 'w').close()
print(len(urls) + 2, 'páginas montadas', '(PRÉVIA, fora do Google)' if C['previa'] else '(valendo)')
