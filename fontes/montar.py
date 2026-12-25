"""Monta o site da RCM Distribuidora em docs/ (GitHub Pages).
Uso: py -I fontes/montar.py            Configuração: fontes/config.json
previa=true deixa o site fora do Google (noindex). Ao ir para o domínio próprio: troque "base" e ponha previa=false."""
import json, os, html, datetime, hashlib
from urllib.parse import quote
from PIL import Image
import sys; sys.stdout.reconfigure(encoding='utf8'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conteudo import PAGINAS, HOME, ESCOLHAS, PRIVACIDADE, MAQUINAS, EM_USO, VIDEO
from guias import GUIAS
from maquinas import maquina

AQUI = os.path.dirname(os.path.abspath(__file__)); DOCS = os.path.join(AQUI, '..', 'docs')
C = json.load(open(os.path.join(AQUI, 'config.json'), encoding='utf8')); BASE = C['base']; HOJE = datetime.date.today().isoformat()
e = lambda s: html.escape(s, quote=True)
# foto do topo: "equipe" (os três na frente do caminhão) ou "loja" (só a loja e o caminhão); troque em config.json e monte de novo
TOPO, COMPARTILHAR, TOPO_ALT = {'equipe': ('equipe-rcm-distribuidora-fachada-caminhao', 'compartilhar-equipe.jpg', 'Equipe da RCM de uniforme em frente ao caminhão lotado de elevadores automotivos, na loja RCM Distribuidora em Aparecida de Goiânia'),
    'loja': ('rcm-distribuidora-fachada-caminhao-elevadores', 'compartilhar.jpg', 'Caminhão da RCM lotado de elevadores automotivos embalados em frente à loja RCM Distribuidora, em Aparecida de Goiânia')}[C['foto_topo']]
ICONE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a9.9 9.9 0 0 0-8.5 15L2 22l5.1-1.4A10 10 0 1 0 12 2Zm0 18.1c-1.5 0-3-.4-4.200-1.200l-.3-.2-3 .8.8-2.900-.2-.3A8.100 8.100 0 1 1 12 20.100Zm4.500-6c-.2-.1-1.500-.7-1.700-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.200-.3.200-.5.100a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.200-.4.700-1.300.1-.2 0-.3 0-.4l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.100-.7.300-.8.900-1 2-.6 3.100a11 11 0 0 0 4.200 4.700c2 .9 2.800 1 3.800.8.600-.1 1.500-.6 1.700-1.200.2-.600.2-1.100.1-1.200l-.4-.1Z"/></svg>'
NAV = [('#equipamentos', 'Equipamentos'), ('montar-centro-automotivo/', 'Loja completa'), ('assistencia-tecnica/', 'Assistência e pós-venda'), ('guias/', 'Guias'), ('#contato', 'Contato')]
INTERESSES = ['Elevador automotivo', 'Alinhador 3D', 'Rampa de alinhamento', 'Balanceadora', 'Desmontadora de pneus', 'Montar uma loja completa', 'Assistência técnica', 'Outro equipamento']

def zap(msg): return f"https://wa.me/{C['whatsapp']}?text={quote(msg)}"
def bt_zap(msg, origem, texto='Chamar no WhatsApp'): return f'<a class="bt bt-zap" href="{zap(msg)}" data-zap="{origem}"{' aria-label="Chamar no WhatsApp"' if origem == 'topo' else ''} target="_blank" rel="noopener">{ICONE}<span>{texto}</span></a>'
def acoes(msg, origem): return f'<div class="acoes" data-acoes>{bt_zap(msg, origem)}<a class="bt bt-dados" href="#contato">Fazer cadastro</a></div>'

def foto(r, nome, alt, tam='(max-width:820px) 100vw, 50vw', urgente=False):
    w, h = Image.open(f'{DOCS}/img/{nome}.webp').size
    peq = os.path.exists(f'{DOCS}/img/{nome}-560.webp')
    ss = f' srcset="{r}img/{nome}-560.webp 560w, {r}img/{nome}.webp {w}w" sizes="{tam}"' if peq else ''
    return f'<img src="{r}img/{nome}.webp"{ss} width="{w}" height="{h}" alt="{e(alt)}" ' + ('fetchpriority="high">' if urgente else 'loading="lazy" decoding="async">')

def perguntas(ps): return '<div class="perguntas">' + ''.join(f'<details><summary>{e(p)}</summary><p>{e(x)}</p></details>' for p, x in ps) + '</div>'

LOJA = {"@type": "Store", "@id": BASE + "#loja", "name": "RCM Distribuidora", "legalName": "RCM Distribuidora de Máquinas Equipamentos Peças e Serviços Ltda", "taxID": "05.582.129/0001-79",
        "description": "Venda, entrega, montagem e assistência de equipamentos para oficina: elevador automotivo, alinhador 3D, rampa, balanceadora e desmontadora.", "url": BASE, "logo": BASE + "img/logo-rcm-distribuidora.svg",
        "image": BASE + "img/" + COMPARTILHAR, "telephone": "+55 62 99607-8204", "foundingDate": "1989",
        "address": {"@type": "PostalAddress", "streetAddress": "Av. Independência, Qd. 08, Lt. 16, Jardim Monte Cristo", "addressLocality": "Aparecida de Goiânia", "addressRegion": "GO", "postalCode": "74968-350", "addressCountry": "BR"},
        "hasMap": "https://www.google.com/maps/search/?api=1&query=" + quote("RCM Distribuidora Av. Independência Jardim Monte Cristo Aparecida de Goiânia"),
        "contactPoint": {"@type": "ContactPoint", "telephone": "+55 62 99607-8204", "contactType": "sales", "areaServed": "BR", "availableLanguage": "pt-BR"},
        "knowsAbout": ["Elevador automotivo", "Alinhador 3D", "Rampa de alinhamento", "Balanceadora de rodas", "Desmontadora de pneus", "Montagem de centro automotivo", "Rede de ar comprimido"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Equipamentos e serviços para oficina", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": p["nome"] if p["slug"] in ("assistencia-tecnica", "montar-centro-automotivo") else "Venda e montagem de " + p["nome"][0].lower() + p["nome"][1:], "url": BASE + p["slug"] + "/", "description": p["abre"]}} for p in PAGINAS]},
        "areaServed": [{"@type": "City", "name": "Goiânia"}, {"@type": "City", "name": "Aparecida de Goiânia"}, {"@type": "State", "name": "Goiás"}, {"@type": "State", "name": "Distrito Federal"}],
        "sameAs": ["https://www.instagram.com/rcm.equipamentos/", "https://www.facebook.com/rcmequipamentos.com.br/"]}

def pagina(slug, titulo, desc, corpo, msg, interesse='', ps=(), nome='', contato=True, img=COMPARTILHAR, migalha=True, extra=(), pai=None, cab=''):
    r = '../' * (slug.count('/') + 1) if slug else './'; url = BASE + (slug + '/' if slug else '')
    if slug == '404': r = BASE
    g = [LOJA, {"@type": "WebPage", "@id": url, "url": url, "name": titulo, "description": desc, "inLanguage": "pt-BR", "about": {"@id": BASE + "#loja"}}]
    if not slug: g.append({"@type": "WebSite", "url": BASE, "name": "RCM Distribuidora", "inLanguage": "pt-BR"})
    elif migalha: g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": BASE}, *([{"@type": "ListItem", "position": 2, "name": pai[1], "item": BASE + pai[0] + '/'}] if pai else []), {"@type": "ListItem", "position": 3 if pai else 2, "name": nome, "item": url}]})
    g += [json.loads(json.dumps(x).replace('{url}', url)) for x in extra]
    if ps: g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": x}} for p, x in ps]})
    menu = ''.join(f'<a href="{s if s == "#contato" and contato else r + s}"{" aria-current=page" if s.strip("/") == slug.split("/")[0] else ""}>{n}</a>' for s, n in NAV)
    opts = ''.join(f'<option{" selected" if i == interesse else ""}>{i}</option>' for i in INTERESSES)
    form = f'''<section class="contato secao escuro" id="contato"><div class="meio"><div>
<h2>Diga o que você precisa e a RCM chama você</h2>
<p class="intro">Faça seu cadastro com nome e WhatsApp. Se tiver pressa, chame direto: é o mesmo atendimento.</p>
<div class="acoes">{bt_zap(msg, 'contato')}</div>
<address><div><strong>Venha ver os equipamentos montados</strong>Av. Independência, Qd. 08, Lt. 16<br>Jardim Monte Cristo, Aparecida de Goiânia, GO<br>CEP 74968-350</div>
<div><a href="https://www.google.com/maps/search/?api=1&amp;query={quote('RCM Distribuidora Av. Independência Jardim Monte Cristo Aparecida de Goiânia')}" target="_blank" rel="noopener">Abrir no Google Maps</a></div></address></div>
<form novalidate><h3>Fazer cadastro</h3>
<label>Nome<input name="nome" autocomplete="name" maxlength="80" required aria-describedby="erro-nome"><span class="erro" id="erro-nome" role="alert"></span></label>
<label>WhatsApp com DDD<input name="whatsapp" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="(62) 99999-9999" required aria-describedby="erro-whatsapp"><span class="erro" id="erro-whatsapp" role="alert"></span></label>
<label>Cidade<input name="cidade" autocomplete="address-level2" maxlength="80"></label>
<label>Do que você precisa?<select name="interesse">{opts}</select></label>
<button class="bt" type="submit">Cadastrar</button>
<p class="aviso" role="status" hidden></p>
<small>Usamos seu cadastro só para responder ao seu pedido. <a href="{r}privacidade/">Política de privacidade</a></small></form></div></section>''' if contato else ''
    barra = f'<div class="barra">{bt_zap(msg, "barra", "WhatsApp")}<a class="bt bt-dados" href="#contato">Fazer cadastro</a></div>' if contato else ''
    cfg = json.dumps({'raiz': r, 'whatsapp': C['whatsapp'], 'leads_url': C['leads_url'], 'leads_chave': C['leads_chave'], 'escolhas': ESCOLHAS if not slug or slug == 'elevador-automotivo' else {}}, ensure_ascii=False).replace('<', '\\u003c')
    med = ''
    if C['ga4_id']: med += f'<script async src="https://www.googletagmanager.com/gtag/js?id={C["ga4_id"]}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{C["ga4_id"]}")</script>'
    if C['meta_pixel_id']: med += '<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,"script","https://connect.facebook.net/en_US/fbevents.js");fbq("init","%s");fbq("track","PageView")</script>' % C['meta_pixel_id']
    robo = 'noindex, nofollow' if C['previa'] or slug == '404' else 'index, follow, max-image-preview:large'
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{robo}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="RCM Distribuidora"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="RCM Distribuidora"><meta name="theme-color" content="#f37421"><link rel="icon" href="{r}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="preload" href="{r}fonte/archivo.woff2" as="font" type="font/woff2" crossorigin>{cab.replace("{r}", r)}<link rel="stylesheet" href="{r}css/estilo.css?v={VCSS}">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)}</script>{med}</head><body>
<a class="pula" href="#conteudo">Pular para o conteúdo</a>
<div class="testeira"><div class="meio"><span>Desde 1989 em Aparecida de Goiânia</span><a class="tel" href="{zap(msg)}" data-zap="testeira" target="_blank" rel="noopener">WhatsApp {C['whatsapp_visivel']}</a></div></div>
<header class="topo"><div class="meio"><a href="{r}" aria-label="RCM Distribuidora, página inicial"><img src="{r}img/logo-rcm-distribuidora.svg" width="112" height="48" alt="RCM Distribuidora"></a><nav class="menu" aria-label="Equipamentos">{menu}</nav>{bt_zap(msg, 'topo')}</div></header>
<main id="conteudo">{corpo.replace('{r}', r)}{form}</main>
<footer class="rodape"><div class="meio"><div><img src="{r}img/logo-rcm-distribuidora.svg" width="130" height="55" alt="" loading="lazy"><p>RCM Distribuidora de Máquinas Equipamentos Peças e Serviços Ltda<br>CNPJ 05.582.129/0001-79</p></div>
<nav aria-label="Rodapé"><ul>{''.join(f'<li><a href="{r}{s}/">{t}</a></li>' for s, t in [(p['slug'], p['nome']) for p in PAGINAS] + [('guias', 'Guias para oficina')])}</ul></nav>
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

def video(r):
    V = VIDEO
    return f'''<div class="filme"><video src="{r}video/{V['arq']}" poster="{r}img/{V['capa']}" width="720" height="1280" muted loop playsinline preload="none" aria-label="{e(V['nome'])}"></video><button class="som" type="button">Ouvir com som</button><button class="pausa" type="button" aria-label="Pausar vídeo">Pausar</button></div>'''
DADOS_VIDEO = {"@type": "VideoObject", "name": VIDEO['nome'], "description": VIDEO['desc'], "thumbnailUrl": [BASE + 'img/' + VIDEO['capa']], "uploadDate": VIDEO['data'] + 'T12:00:00-03:00', "duration": VIDEO['dur'], "contentUrl": BASE + 'video/' + VIDEO['arq'], "transcript": VIDEO['falas'], "inLanguage": "pt-BR", "publisher": {"@id": BASE + "#loja"}}

def mural(r, itens, tam): return f'<div class="mural{" dois" if len(itens) == 2 else ""}">' + ''.join(f'<figure{" class=larga" if l else ""}>{foto(r, n, a, "(max-width:820px) 100vw, 50vw" if l else tam)}<figcaption>{c}</figcaption></figure>' for n, a, c, l in itens) + '</div>'

def mosaico(r, itens): return '<div class="mosaico">' + ''.join(foto(r, n, a, '(max-width:820px) 50vw, 40vw' if i in (0, 4) else '(max-width:820px) 50vw, 20vw') for i, (n, a, c, l) in enumerate(itens)) + '</div>'

def home():
    H = HOME; r = '{r}'; topo = TOPO
    def links(n, s, t, m):
        if n == 'elevador': return f'<div class="acoes">{bt_zap(m, "equipamento-elevador", "Pedir preço no WhatsApp")}<a class="bt bt-dados" href="{r}{s}/">Ver detalhes<span class="so-leitor"> do elevador</span></a></div>'
        return f'<p class="links"><a href="{zap(m)}" data-zap="equipamento-{n}" target="_blank" rel="noopener">Pedir preço no WhatsApp</a><a href="{r}{s}/" aria-label="Ver detalhes: {t}">Ver detalhes</a></p>'
    maqs = ''.join(f'''<article class="item item-{n}">{maquina(n, r, e(alt)) if n == 'elevador' else f'<div class="dupla">{maquina(n, r, e(alt))}{foto(r, *EM_USO[n], "(max-width:820px) 50vw, 25vw")}</div>'}<div class="leg"><h3><a href="{r}{s}/">{t}</a></h3><p>{x}</p>{links(n, s, t, m)}</div></article>''' for n, s, t, x, m, alt in MAQUINAS)
    corpo = f'''<section class="frente"><h1>{H['h1']}</h1>
<picture><source media="(max-width:700px)" srcset="{r}img/{topo}-cel.webp" width="900" height="540"><img src="{r}img/{topo}.webp" srcset="{r}img/{topo}-1400.webp 1400w, {r}img/{topo}.webp 2400w" sizes="100vw" width="2400" height="818" alt="{TOPO_ALT}" fetchpriority="high"></picture>
<div class="faixa escuro"><p>{H['sub']}</p>{acoes(H['msg'], 'abertura')}<p class="nota">{H['nota']}</p></div></section>
<section class="secao" id="equipamentos"><div class="meio"><h2>Equipamentos para oficina, auto center e borracharia</h2><p class="intro">A RCM entrega, monta e ensina a usar.</p><div class="vitrine">{maqs}</div></div></section>
<section class="secao posvenda escuro" id="assistencia">{foto(r, 'carro-no-elevador-automotivo', 'Carro em cima do elevador automotivo em uma oficina', '(max-width:820px) 100vw, 38vw')}<div class="meio"><h2>Assistência técnica e pós-venda</h2><p class="intro">A RCM tem técnicos próprios e é assistência autorizada Krebs. Quem vendeu e montou também faz a manutenção.</p>
<dl><div><dt>Montagem e treinamento</dt><dd>A equipe monta, testa e ensina a usar na sua oficina.</dd></div><div><dt>Garantia</dt><dd>Se der problema na garantia, a RCM aciona o fabricante e acompanha até resolver.</dd></div><div><dt>Manutenção</dt><dd>Preventiva e conserto de elevador, rampa, alinhador, balanceadora e desmontadora.</dd></div><div><dt>Peças e rede de ar</dt><dd>Troca de peça, calibração de alinhador, mudança de lugar e rede de ar comprimido.</dd></div></dl>
<div class="acoes">{bt_zap('Olá! Vim pelo site e preciso de assistência técnica em um equipamento.', 'assistencia', 'Chamar a assistência')}<a class="mais" href="{r}assistencia-tecnica/">O que a assistência atende</a></div></div></section>
<section class="loja"><div class="meio"><h2>Loja completa, montada pela RCM</h2><p class="intro">Centro automotivo, borracharia, oficina ou troca de óleo: você conta o tamanho do galpão e o que vai atender, e a RCM ajuda a definir as máquinas, a ordem de compra e a rede de ar. <a href="{r}montar-centro-automotivo/">Ver o que entra em uma loja completa</a></p></div>{mosaico(r, H['mural'])}</section>
<section class="secao cinza" id="video"><div class="meio par video-par">{video(r)}<div><h2>Quem compra na RCM recomenda</h2><p class="intro">Veja os clientes com o elevador montado e conheça o estoque para o seu centro automotivo.</p><h3 class="como">Como é a compra</h3><ol class="passos">{''.join(f'<li><strong>{t}</strong><p>{x}</p></li>' for t, x in H['passos'])}</ol>{acoes(H['msg'], 'video')}
<details class="falado"><summary>Ler o que é dito no vídeo</summary><p>{VIDEO['falas']}</p></details></div></div></section>
<section class="secao" id="perguntas"><div class="meio faq"><div><h2>Perguntas de quem está comprando</h2><p class="intro">Está planejando a oficina? Veja os guias:</p><ul class="guias-links">{''.join(f'<li><a href="{r}guias/{g["slug"]}/">{g["nome"]}</a></li>' for g in GUIAS)}</ul></div>{perguntas(H['perguntas'])}</div></section>'''
    pagina('', H['titulo'], H['desc'], corpo, H['msg'], ps=H['perguntas'], extra=[DADOS_VIDEO, {"@type": "ItemList", "name": "Equipamentos para oficina", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": m[2], "url": BASE + m[1] + '/'} for i, m in enumerate(MAQUINAS)]}],
           cab=f'<link rel="preload" as="image" media="(max-width:700px)" href="{{r}}img/{topo}-cel.webp"><link rel="preload" as="image" media="(min-width:701px)" href="{{r}}img/{topo}.webp" imagesrcset="{{r}}img/{topo}-1400.webp 1400w, {{r}}img/{topo}.webp 2400w" imagesizes="100vw">')

home()
for p in PAGINAS:
    r = '{r}'
    fig = maquina(p['maq'], r, e(p['alt']), True) if p.get('maq') else f'<figure class="alta">{foto(r, p["foto"], p["alt"], urgente=True)}</figure>'
    outros = ''.join(f'<a href="{r}{q["slug"]}/">{q["nome"]}</a>' for q in PAGINAS if q is not p) + f'<a href="{r}guias/">Guias para oficina</a>'
    corpo = f'''<div class="prod"><div class="meio"><nav class="trilha" aria-label="Você está em"><a href="{r}">Início</a><span aria-hidden="true">/</span>{p['nome']}</nav>
<div class="par"><div><h1>{p['h1']}</h1><p class="intro">{p['abre']}</p>{acoes(p['msg'], p['slug'])}</div>{fig}</div></div>
{escolha() if p['slug'] == 'elevador-automotivo' else ''}
<section class="secao{'' if p['slug'] == 'elevador-automotivo' else ' cinza'}"><div class="meio texto">{p['texto']}</div></section>
{f'<section class="secao"><div class="meio"><h2>{p["mural_titulo"]}</h2>{mural(r, p["mural"], "(max-width:820px) 50vw, 33vw")}</div></section>' if p['mural'] else ''}
<section class="secao cinza"><div class="meio"><h2>Perguntas frequentes</h2>{perguntas(p['perguntas'])}<h2 style="margin-top:64px">Veja também</h2><nav class="outros" aria-label="Outros equipamentos">{outros}</nav></div></section></div>'''
    ex = [{"@type": "Service", "name": p['nome'], "serviceType": p['nome'], "description": p['abre'], "url": "{url}", "provider": {"@id": BASE + "#loja"}, "areaServed": LOJA['areaServed']}] if not p.get('maq') else []
    pagina(p['slug'], p['titulo'], p['desc'], corpo, p['msg'], p['interesse'], p['perguntas'], p['nome'], extra=ex)
MSG = HOME['msg']; r = '{r}'
for g in GUIAS:
    outros = ''.join(f'<a href="{r}guias/{q["slug"]}/">{q["nome"]}</a>' for q in GUIAS if q is not g)
    corpo = f'''<div class="prod"><div class="meio guia"><nav class="trilha" aria-label="Você está em"><a href="{r}">Início</a><span aria-hidden="true">/</span><a href="{r}guias/">Guias</a><span aria-hidden="true">/</span>{g['nome']}</nav><article class="texto"><h1>{g['h1']}</h1>{g['texto']}</article>{acoes(g['msg'], 'guia-' + g['slug'])}</div>
<section class="secao cinza"><div class="meio"><h2>Perguntas frequentes</h2>{perguntas(g['perguntas'])}<h2 style="margin-top:64px">Outros guias</h2><nav class="outros" aria-label="Outros guias">{outros}</nav></div></section></div>'''
    pagina('guias/' + g['slug'], g['titulo'], g['desc'], corpo, g['msg'], g['interesse'], g['perguntas'], g['nome'], pai=('guias', 'Guias'), extra=[{"@type": "Article", "headline": g['h1'], "description": g['desc'], "image": BASE + 'img/' + COMPARTILHAR, "datePublished": "2026-12-24", "dateModified": HOJE, "author": {"@id": BASE + "#loja"}, "publisher": {"@id": BASE + "#loja"}, "mainEntityOfPage": "{url}", "inLanguage": "pt-BR"}])
lista = ''.join(f'<li><h2><a href="{r}guias/{g["slug"]}/">{g["nome"]}</a></h2><p>{g["resumo"]}</p></li>' for g in GUIAS)
pagina('guias', 'Guias para montar e manter a oficina | RCM Distribuidora', 'Guias da RCM para quem monta ou mantém oficina: pé-direito e piso para elevador automotivo, manutenção de elevador e rede de ar comprimido.', f'<div class="prod"><div class="meio guia"><nav class="trilha" aria-label="Você está em"><a href="{r}">Início</a><span aria-hidden="true">/</span>Guias</nav><h1>Guias para montar e manter a oficina</h1><ul class="lista-guias">{lista}</ul></div></div>', MSG, nome='Guias')
pagina('privacidade', 'Política de privacidade | RCM Distribuidora', 'Como a RCM Distribuidora usa o cadastro feito neste site.', f'<section class="secao prod"><div class="meio texto">{PRIVACIDADE}</div></section>', MSG, nome='Política de privacidade', contato=False)
pagina('404', 'Página não encontrada | RCM Distribuidora', 'Esta página não existe.', f'<section class="secao prod"><div class="meio"><h1>Esta página não existe</h1><p class="intro">O endereço mudou ou foi digitado errado. Volte ao <a href="{BASE}">início</a> ou chame a RCM.</p>{acoes(MSG, "404").replace("#contato", BASE + "#contato")}</div></section>', MSG, contato=False, migalha=False)

import re
urls = [''] + [p['slug'] + '/' for p in PAGINAS] + ['guias/'] + [f"guias/{g['slug']}/" for g in GUIAS]
def item(u):                             # sitemap com as fotos e o vídeo de cada página
    h = open(f'{DOCS}/{u}index.html', encoding='utf8').read(); h = h[h.index('<main'):h.index('</main>')]
    fs = list(dict.fromkeys(x for x in re.findall(r'<img[^>]* src="[./]*(img/[^"]+)"[^>]* alt="[^"]+"', h) if 'logo' not in x))
    v = f'<video:video><video:thumbnail_loc>{BASE}img/{VIDEO["capa"]}</video:thumbnail_loc><video:title>{e(VIDEO["nome"])}</video:title><video:description>{e(VIDEO["desc"])}</video:description><video:content_loc>{BASE}video/{VIDEO["arq"]}</video:content_loc><video:duration>59</video:duration></video:video>' if not u else ''
    return f'<url><loc>{BASE}{u}</loc><lastmod>{HOJE}</lastmod>' + ''.join(f'<image:image><image:loc>{BASE}{x}</image:loc></image:image>' for x in fs) + v + '</url>'
open(f'{DOCS}/sitemap.xml', 'w', encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">' + ''.join(map(item, urls)) + '</urlset>\n')
open(f'{DOCS}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n'); open(f'{DOCS}/.nojekyll', 'w').close()
print(len(urls) + 2, 'páginas montadas', '(PRÉVIA, fora do Google)' if C['previa'] else '(valendo)')
