"""Gera as duas fotos do topo e as de compartilhar: a da equipe e a só com a loja e o caminhão.
Uso: py -I fontes/preparar_topo.py     Qual aparece no site: "foto_topo" em fontes/config.json ("equipe" ou "loja"); depois, montar.py
Originais: ../originais/fachada-equipe.png (montar_equipe.py) e ../originais/fachada-cidade.png (montar_fachada_cidade.py)"""
import os
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); SAI = os.path.join(AQUI, '..', 'docs', 'img'); ORI = os.path.join(AQUI, '..', '..', 'originais')
def grava(im, nome, q): im.save(f'{SAI}/{nome}.webp', quality=q, method=6); print(nome, im.size, os.path.getsize(f'{SAI}/{nome}.webp') // 1024, 'KB')
for arq, nome, comp in (('fachada-cidade', 'rcm-distribuidora-fachada-caminhao-elevadores', 'compartilhar'), ('fachada-equipe', 'equipe-rcm-distribuidora-fachada-caminhao', 'compartilhar-equipe')):
    h = Image.open(f'{ORI}/{arq}.png').convert('RGB'); W, H = h.size; l = h.crop((0, 130, W, 1130))
    for larg, suf, q in ((2400, '', 80), (1400, '-1400', 78)): grava(l.resize((larg, round(larg * l.height / l.width)), Image.LANCZOS), nome + suf, q)
    grava(h.crop((600, 130, 2335, 1170)).resize((900, 540), Image.LANCZOS), nome + '-cel', 78)
    h.crop((480, 110, 2455, 1147)).resize((1200, 630), Image.LANCZOS).save(f'{SAI}/{comp}.jpg', quality=86)
