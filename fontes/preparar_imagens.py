"""Trata as fotos da RCM para o site: corta, melhora luz e cor, borra placa e grava em WebP em 2 tamanhos.
Uso: py -I fontes/preparar_imagens.py <pasta do clone de rcm-loja-completa>"""
import sys, os, numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
SAI = os.path.join(AQUI, '..', 'docs', 'img')
FUNIL = os.path.join(sys.argv[1], 'assets', 'img')
DRIVE = os.path.join(RAIZ, 'RCM', 'SOCIAL MEDIA', 'DRIVE 28-11', 'originais')
REC = os.path.join(RAIZ, 'RCM', 'SOCIAL MEDIA', 'MADRUGADA 28-11', 'recortes')

def melhora(im):
    im = ImageOps.autocontrast(im, cutoff=(0.3, 0.3), preserve_tone=True)
    y = np.asarray(im.convert('L')).mean() / 255
    if y < .47: im = im.point(lambda v, g=max(.78, y / .47): int(255 * (v / 255) ** g))
    im = ImageEnhance.Color(im).enhance(1.08)
    return im.filter(ImageFilter.UnsharpMask(1.6, 55, 3))

def borra(im, cx):
    p = im.crop(cx); im.paste(p.resize((6, 3), Image.BOX).resize(p.size, Image.BICUBIC), cx[:2])

def foto(orig, nome, prop, foco=(.5, .5), larg=1100, placa=()):
    im = ImageOps.exif_transpose(Image.open(orig)).convert('RGB')
    for c in placa: borra(im, c)
    a, b = prop; w = min(larg, im.width); im = ImageOps.fit(im, (w, round(w * b / a)), Image.LANCZOS, centering=foco)
    im = melhora(im)
    im.save(f'{SAI}/{nome}.webp', quality=76, method=6)
    im.resize((560, round(560 * b / a)), Image.LANCZOS).save(f'{SAI}/{nome}-560.webp', quality=72, method=6)
    return im

def recorte(nome, saida, alt):
    im = Image.open(f'{REC}/{nome}.png').convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda v: 255 * (v > 20)).getbbox())
    im = im.resize((round(im.width * alt / im.height), alt), Image.LANCZOS); im.save(f'{SAI}/{saida}.webp', quality=82, method=6); print(saida, im.size)

f, d = (lambda n: f'{FUNIL}/{n}.webp'), (lambda t: next(os.path.join(DRIVE, x) for x in os.listdir(DRIVE) if t in x))
foto(f('loja-elevador-vermelho-loja-nova'), 'elevador-automotivo-vermelho-oficina-nova', (4, 3))
foto(f('loja-elevador-azul-oficina'), 'elevador-automotivo-azul-oficina', (16, 9))
foto(f('loja-elevadores-pretos-oficina'), 'elevador-automotivo-preto-oficina', (3, 4))
foto(f('loja-elevador-vermelho-parede-amarela'), 'elevador-automotivo-vermelho-centro-automotivo', (4, 5))
foto(f('hero-centro-automotivo-elevadores'), 'centro-automotivo-com-elevadores', (4, 3))
foto(f('tipo-oficina-mecanica-elevador'), 'carro-no-elevador-automotivo', (3, 4))
foto(d('vermelho oficina'), 'elevador-automotivo-4-toneladas-montado', (16, 9), placa=[(728, 344, 792, 382)])
foto(d('carro na rampa'), 'alinhador-3d-carro-na-rampa', (3, 4), placa=[(500, 602, 692, 672)])
foto(f('loja-alinhador-3d-tecnico'), 'alinhador-3d-em-uso', (3, 4), (.5, .35))
foto(d('rampa RCM'), 'rampa-de-alinhamento-pneumatica', (3, 4), placa=[(56, 494, 152, 562)])
foto(f('loja-rampas-alinhamento-vermelhas'), 'rampa-de-alinhamento-vermelha', (3, 4))
foto(f('loja-balanceadora-azul'), 'balanceadora-de-rodas-instalada', (3, 4))
foto(f('loja-desmontadora-vermelha'), 'desmontadora-de-pneus-instalada', (3, 4))
foto(f('tipo-borracharia-desmontadora-balanceadora'), 'borracharia-desmontadora-e-balanceadora', (3, 4))
foto(d('caminhao'), 'caminhao-entrega-equipamentos', (16, 9))
foto(d('empilhadeira'), 'estoque-elevadores-galpao', (16, 9))
for a, b, h in (('alinhador', 'alinhador-3d', 760), ('balanceadora', 'balanceadora', 700), ('desmontadora', 'desmontadora', 700), ('krebs_frente', 'elevador-4t', 760), ('krebs_preto_25t', 'elevador-2500', 760)): recorte(a, b, h)

# --- elevador do topo em peças: colunas (sem braço), braços e base
im = Image.open(f'{REC}/krebs_frente.png').convert('RGBA'); A = np.array(im); H, W = A.shape[:2]
def polig(pts):
    m = Image.new('L', (W, H)); ImageDraw.Draw(m).polygon(pts, fill=255); return np.array(m.filter(ImageFilter.GaussianBlur(.7)))
esq = polig([(143,372),(162,372),(200,440),(200,480),(400,516),(400,560),(195,604),(195,642),(158,642),(108,600),(110,575),(130,555),(146,500)])
dir_ = polig([(858,364),(838,364),(800,436),(800,476),(626,512),(626,556),(812,604),(816,638),(856,638),(894,594),(892,570),(866,548),(856,498)])
for nome, m, cx in (('braco-esq', esq, (100, 364, 402, 646)), ('braco-dir', dir_, (624, 358, 898, 642))):
    B = A.copy(); B[..., 3] = (B[..., 3].astype(int) * m // 255); Image.fromarray(B).crop(cx).save(f'{SAI}/{nome}.webp', quality=88, method=6)
C = A.copy()
for y in range(360, 652):                      # coluna sem o braço: repete a linha logo acima
    C[y, 84:260] = 0; C[y, 84:166] = A[352, 84:166]
    C[y, 740:858] = 0; C[y, 834:858] = A[356, 834:858]
    s = slice(858, 900); mk = dir_[y, s] > 0; C[y, s][mk] = A[440, s][mk]
C[356:662, 166:834] = 0
logo = C[178:424, 860:908].copy()                # desce a marca para baixo dos braços erguidos
for y in range(174, 428): C[y, 858:910] = C[440, 858:910]
C[406:652, 862:910] = logo
for nome, cx in (('col-esq-topo', (45, 0, 262, 345)), ('col-esq-meio', (45, 345, 262, 349)), ('col-esq-pe', (0, 349, 262, 779)), ('col-dir-topo', (735, 0, 940, 340)), ('col-dir-meio', (735, 340, 940, 344)), ('col-dir-pe', (735, 344, 998, 779)), ('base', (300, 670, 700, 779))):
    p = Image.fromarray(C).crop(cx); p.save(f'{SAI}/{nome}.webp', lossless=nome.endswith('meio'), quality=88, method=6); print(nome, p.size)
