"""Monta o topo (fachada), as fotos escolhidas no WhatsApp e as máquinas em camadas (peças que se movem).
Uso: py -I fontes/preparar_maquinas.py     Originais: ../originais (fora do repositório) e RCM/SOCIAL MEDIA/MADRUGADA 28-11/recortes"""
import os, sys, numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
SAI = os.path.join(AQUI, '..', 'docs', 'img'); ORI = os.path.join(AQUI, '..', '..', 'originais')
REC = os.path.join(RAIZ, 'RCM', 'SOCIAL MEDIA', 'MADRUGADA 28-11', 'recortes')
def grava(im, nome, q=80): im.save(f'{SAI}/{nome}.webp', quality=q, method=6); print(nome, im.size, os.path.getsize(f'{SAI}/{nome}.webp') // 1024, 'KB')
def poli(tam, pts, pluma=.8):
    m = Image.new('L', (tam[0] * 2, tam[1] * 2)); ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in pts], fill=255); return m.resize(tam, Image.LANCZOS).filter(ImageFilter.GaussianBlur(pluma))

# --- topo: loja e caminhão centralizados, com a cidade em volta (originais/montar_fachada_cidade.py)
h = Image.open(f'{ORI}/fachada-cidade.png').convert('RGB'); W, H = h.size; TOPO = 'rcm-distribuidora-fachada-caminhao-elevadores'
l = h.crop((0, 130, W, 1130))
for larg, suf, q in ((2400, '', 80), (1400, '-1400', 78)): grava(l.resize((larg, round(larg * l.height / l.width)), Image.LANCZOS), TOPO + suf, q)
c = h.crop((600, 130, 2335, 1170)); grava(c.resize((900, 540), Image.LANCZOS), TOPO + '-cel', 78)
h.crop((480, 110, 2455, 1147)).resize((1200, 630), Image.LANCZOS).save(f'{SAI}/compartilhar.jpg', quality=86)

# --- fotos do WhatsApp da equipe
def melhora(im):
    im = ImageOps.autocontrast(im, cutoff=(.3, .3), preserve_tone=True); y = np.asarray(im.convert('L')).mean() / 255
    if y < .47: im = im.point(lambda v, g=max(.78, y / .47): int(255 * (v / 255) ** g))
    return ImageEnhance.Color(im).enhance(1.08).filter(ImageFilter.UnsharpMask(1.6, 55, 3))
def foto(n, nome, prop, foco=(.5, .5), corte=None, placa=()):
    im = ImageOps.exif_transpose(Image.open(f'{ORI}/{n}')).convert('RGB')
    for x in placa: p = im.crop(x); im.paste(p.resize((6, 3), Image.BOX).resize(p.size, Image.BICUBIC), x[:2])
    if corte: im = im.crop([round(v * k) for v, k in zip(corte, im.size * 2)])
    a, b = prop; w = min(1100, im.width); im = melhora(ImageOps.fit(im, (w, round(w * b / a)), Image.LANCZOS, centering=foco))
    grava(im, nome, 76); im.resize((560, round(560 * b / a)), Image.LANCZOS).save(f'{SAI}/{nome}-560.webp', quality=72, method=6)
foto('wpp-138.jpg', 'centro-automotivo-completo-rampa-alinhador-elevador', (4, 3), corte=(0, .12, 1, .8))
foto('wpp-139.jpg', 'auto-center-rampa-alinhador-3d', (3, 4), corte=(0, .02, 1, .8))
foto('wpp-141.jpg', 'elevadores-pretos-centro-automotivo-novo', (3, 4), (.5, 1))
foto('wpp-8.jpg', 'galpao-com-elevadores-automotivos', (4, 3), corte=(0, .2, 1, .85))
foto('wpp-176.jpg', 'elevadores-automotivos-pretos-instalados', (3, 4))
foto('wpp-113.jpg', 'balanceadora-de-rodas-preta-instalada', (3, 4), corte=(0, .1, 1, .9))
foto('wpp-137.jpg', 'balanceadora-de-rodas-rcm-auto-center', (3, 4))
foto('wpp-140.jpg', 'desmontadora-de-pneus-preta-instalada', (3, 4), corte=(.2, 0, .85, .95))
foto('wpp-3.jpg', 'desmontadora-de-pneus-rcm-na-loja', (3, 4), (.5, .2))
foto('wpp-190.jpg', 'rampa-de-alinhamento-preta-instalada', (4, 3), corte=(0, .3, 1, .95))
foto('wpp-103.jpg', 'rampa-de-alinhamento-em-loja', (3, 4))
foto('rampa.png', 'rampa-de-alinhamento-pneumatica-preta-amarela', (1, 1))

def rec(nome):
    im = Image.open(f'{REC}/{nome}.png').convert('RGBA'); return im.crop(im.getchannel('A').point(lambda v: 255 * (v > 20)).getbbox())
def fora(im, pts):                       # tira um pedaço
    im = im.copy(); a = np.array(im.getchannel('A')).astype(int); a = a * (255 - np.array(poli(im.size, pts, .5))) // 255; im.putalpha(Image.fromarray(a.astype(np.uint8))); return im
def so(im, *ps):                         # fica só com o pedaço
    a = np.array(im.getchannel('A')).astype(int); m = np.zeros_like(a)
    for p in ps: m = np.maximum(m, np.array(poli(im.size, p, .5)))
    im = im.copy(); im.putalpha(Image.fromarray((a * m // 255).astype(np.uint8))); return im
def cx(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def tela(im, larg, alt, dx=0, dy=0, esc=.62):
    t = Image.new('RGBA', (larg, alt)); t.alpha_composite(im, (dx, dy)); return t.resize((round(larg * esc), round(alt * esc)), Image.LANCZOS)

# --- alinhador 3D: a barra das câmeras sobe e desce
a = rec('alinhador'); A = np.array(a); L, T = a.size
B = np.zeros_like(A); B[262:362, 0:404] = A[262:362, 0:404]; B[262:362, 698:] = A[262:362, 698:]
for x in range(404, 698): B[262:362, x] = A[262:362, 300 + (x - 404) % 100]
corpo = fora(fora(a, cx(-5, 255, 509, 334)), cx(601, 255, L + 5, 334)); corpo = fora(fora(corpo, cx(-5, 330, 403, 365)), cx(699, 330, L + 5, 365))
branco = Image.new('RGBA', a.size); d = ImageDraw.Draw(branco); d.rectangle((408, 338, 694, 504), fill='white'); d.rectangle((463, 858, 651, 972), fill='white'); branco.alpha_composite(corpo)
tudo = Image.fromarray(B); tudo.alpha_composite(branco); grava(tela(tudo, L, T), 'maq-alinhador')

# --- balanceadora e desmontadora: a foto original recortada, sem nada desenhado (Rodrigo, 24/12/2026)
for n in ('balanceadora', 'desmontadora'): m = rec(n); grava(tela(m, *m.size), f'maq-{n}'); print(n, m.size)

# --- elevador: colunas e base inteiras, sem os braços (peças feitas em preparar_imagens.py)
t = Image.new('RGBA', (998, 779)); P = lambda n: Image.open(f'{ORI}/pecas-elevador/{n}.webp').convert('RGBA')
for n, xy in (('base', (300, 670)), ('col-esq-topo', (45, 0)), ('col-esq-pe', (0, 349)), ('col-dir-topo', (735, 0)), ('col-dir-pe', (735, 344))): t.paste(P(n), xy, P(n))
for n, y0, x in (('col-esq-meio', 345, 45), ('col-dir-meio', 340, 735)): t.paste(P(n).resize((P(n).width, 6)), (x, y0 - 1))
base = P('base'); t2 = Image.new('RGBA', t.size); t2.paste(base.resize((484, base.height)), (258, 670)); t2.alpha_composite(t); grava(t2, 'maq-elevador-corpo', 86)
z = Image.new('RGBA', t.size); z.paste(P('braco-esq'), (100, 364)); z.alpha_composite(P('braco-dir'), (624, 358)); grava(z, 'maq-elevador-bracos', 86)
