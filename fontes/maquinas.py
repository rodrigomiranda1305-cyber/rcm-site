"""Máquinas em camadas: fotos reais cortadas em peças. Só o elevador se mexe (classe .on, mudança 10); as outras ficam paradas. Medidas no sistema da foto original."""
import math
def _raios(n, f): return ''.join(f'<g transform="rotate({i * 360 / n:.1f})">{f}</g>' for i in range(n))
# roda vista de frente, raio 190
RODA = ('<circle r="190" fill="#17181c"/><circle r="181" fill="none" stroke="#2b2d34" stroke-width="7"/><circle r="150" fill="none" stroke="#2b2d34" stroke-width="3"/>'
        + _raios(24, '<path d="M-4-189h8v11h-8z" fill="#050608"/>') + '<path d="M-26-172a174 174 0 0 1 52 0l-2 11a163 163 0 0 0-48 0z" fill="#e9ebf0"/><path d="M-26 172a174 174 0 0 0 52 0l-2-11a163 163 0 0 1-48 0z" fill="#e9ebf0"/>'
        '<circle r="132" fill="#0a0b0d"/><circle r="128" fill="none" stroke="#c9cdd6" stroke-width="9"/>'
        + _raios(5, '<path d="M-24-126 L-9-30 L9-30 L24-126 L12-126 L0-62 L-12-126z" fill="#c3c8d2"/><path d="M-24-126 L-9-30 L-3-30 L-15-126z" fill="#eef0f4"/>')
        + '<circle r="36" fill="#aeb4c0"/><circle r="36" fill="none" stroke="#f0f2f6" stroke-width="3"/>' + _raios(5, '<circle cy="-23" r="5" fill="#33363e"/>') + '<circle r="13" fill="#2e3092"/><rect x="96" y="-12" width="22" height="24" rx="4" fill="#f37421"/>')

def _im(r, n, w, h, cls='', alt='', pri=False):
    return f'<img{f" class={cls}" if cls else ""} src="{r}img/maq-{n}.webp" width="{w}" height="{h}" alt="{alt}"' + (' fetchpriority="high">' if pri else ' loading="lazy" decoding="async">')

def camadas(nome, r, alt, pri=False):
    I = lambda n, w, h, c='', a='', p=False: _im(r, n, w, h, c, a, p)
    if nome == 'elevador': return 998 / 779, I('elevador-corpo', 998, 779, a=alt, p=pri) + I('elevador-bracos', 998, 779, 'bracos')
    if nome == 'alinhador': return 1095 / 1140, I('alinhador-barra', 679, 707) + I('alinhador-corpo', 679, 707, a=alt, p=pri)
    if nome == 'rampa':
        f = r + 'img/rampa-de-alinhamento-pneumatica-preta-amarela'
        return 1, f'<img src="{f}.webp" srcset="{f}-560.webp 560w, {f}.webp 1100w" sizes="(max-width:820px) 50vw, {"50vw" if pri else "25vw"}" width="1100" height="1100" alt="{alt}"' + (' fetchpriority="high">' if pri else ' loading="lazy" decoding="async">')
    if nome == 'balanceadora':
        return 860 / 1198, I('balanceadora-corpo', 533, 743, a=alt, p=pri) + f'<svg viewBox="0 0 860 1198" aria-hidden="true"><ellipse cx="655" cy="432" rx="96" ry="188" fill="#08090b"/><path d="M655 244L704 252V632L655 620z" fill="#101116"/><g transform="translate(704 442) scale(.5 1)"><g>{RODA}</g></g></svg>'
    return 777 / 1364, I('desmontadora-corpo', 482, 846, a=alt, p=pri) + f'<svg viewBox="0 0 777 1364" aria-hidden="true"><path d="M58 686v72a192 54 0 0 0 384 0v-72z" fill="#0b0c0f"/><path d="M60 716a192 54 0 0 0 380 0" fill="none" stroke="#2b2d34" stroke-width="4"/><path d="M60 740a192 54 0 0 0 380 0" fill="none" stroke="#2b2d34" stroke-width="4"/><g transform="translate(250 686) scale(1.01 .284)"><g>{RODA}</g></g></svg>' + I('desmontadora-braco', 482, 846, 'braco') + I('desmontadora-bloco', 482, 846)

def maquina(nome, r, alt, pri=False):
    prop, c = camadas(nome, r, alt, pri); el = nome == 'elevador'
    return (f'<div class="palco palco-{nome}"{" data-maq=elevador" if el else ""}><div class="maq maq-{nome}" style="--p:{prop:.4f}">{c}</div>'
            + ('<button class="chave" type="button" data-liga="Subir o elevador" data-desliga="Descer o elevador"><i aria-hidden="true"></i><span>Subir o elevador</span></button>' if el else '') + '</div>')
