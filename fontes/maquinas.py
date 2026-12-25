"""Máquinas: fotos originais recortadas, sem nada desenhado por cima. Só o elevador se mexe (peças: corpo e braços), sozinho, sem botão:
5 s parado embaixo, sobe, 5 s parado em cima, desce (estilo.css, @keyframes elevador)."""
MEDIDAS = {'elevador': (998, 779), 'alinhador': (679, 707), 'rampa': (1100, 1100), 'balanceadora': (521, 743), 'desmontadora': (482, 765)}
def maquina(nome, r, alt, pri=False):
    w, h = MEDIDAS[nome]; modo = ' fetchpriority="high">' if pri else ' loading="lazy" decoding="async">'
    if nome == 'rampa':
        f = r + 'img/rampa-de-alinhamento-pneumatica-preta-amarela'
        c = f'<img src="{f}.webp" srcset="{f}-560.webp 560w, {f}.webp 1100w" sizes="(max-width:820px) 50vw, {"50vw" if pri else "25vw"}" width="{w}" height="{h}" alt="{alt}"{modo}'
    else: c = f'<img src="{r}img/maq-{nome}{"-corpo" if nome == "elevador" else ""}.webp" width="{w}" height="{h}" alt="{alt}"{modo}'
    if nome == 'elevador': c += f'<img class="bracos" src="{r}img/maq-elevador-bracos.webp" width="{w}" height="{h}" alt=""{modo}'
    return f'<div class="palco palco-{nome}"><div class="maq maq-{nome}" style="--p:{w / h:.4f}">{c}</div></div>'
