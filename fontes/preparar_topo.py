"""Gera a foto do topo e a de compartilhar, só da versão escolhida em fontes/config.json ("foto_topo": "loja" ou "equipe").
Uso: py -I fontes/preparar_topo.py e depois py -I fontes/montar.py
Originais: ../originais/fachada-cidade.png (loja) e ../originais/fachada-equipe.png (os três na frente do caminhão; fica só no PC, fora do repositório)"""
import json, os
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); SAI = os.path.join(AQUI, '..', 'docs', 'img'); ORI = os.path.join(AQUI, '..', '..', 'originais')
def grava(im, nome, q): im.save(f'{SAI}/{nome}.webp', quality=q, method=6); print(nome, im.size, os.path.getsize(f'{SAI}/{nome}.webp') // 1024, 'KB')
for arq, nome, comp in (('fachada-cidade', 'rcm-distribuidora-fachada-caminhao-elevadores', 'compartilhar'), ('fachada-equipe', 'equipe-rcm-distribuidora-fachada-caminhao', 'compartilhar-equipe')):
    if ('equipe' in arq) != (json.load(open(f'{AQUI}/config.json', encoding='utf8'))['foto_topo'] == 'equipe'): continue
    h = Image.open(f'{ORI}/{arq}.png').convert('RGB'); W, H = h.size; l = h.crop((0, 130, W, 1130))
    for larg, suf, q in ((2400, '', 80), (1400, '-1400', 78)): grava(l.resize((larg, round(larg * l.height / l.width)), Image.LANCZOS), nome + suf, q)
    grava(h.crop((600, 130, 2335, 1170)).resize((900, 540), Image.LANCZOS), nome + '-cel', 78)
    h.crop((480, 110, 2455, 1147)).resize((1200, 630), Image.LANCZOS).save(f'{SAI}/{comp}.jpg', quality=86)
