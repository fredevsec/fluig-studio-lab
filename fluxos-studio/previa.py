from html import escape
from textwrap import wrap
def previa(p,tasks):
    h=205+160*len(tasks)
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 {h}" width="1120" height="{h}" role="img"><title>{escape(p["nome"])}</title>',
    '<defs><marker id="seta" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="#314860"/></marker></defs>',
    '<style>text{font:16px Arial,sans-serif;fill:#132b45;text-anchor:middle}.bold{font-weight:bold}.small{font-size:14px}</style><rect width="100%" height="100%" fill="white"/>']
    def text(x,y,s,cl='bold'):
        parts.append(f'<text x="{x}" y="{y}" class="{cl}">{escape(s)}</text>')
    def box(x,y,s):
        parts.append(f'<rect x="{x-98}" y="{y-36}" width="196" height="72" rx="6" fill="#fff" stroke="#536785" stroke-width="1.5"/>')
        lines=wrap(s,width=20)
        for j,line in enumerate(lines):text(x,y+6+20*j-10*(len(lines)-1),line)
    def arrow(path):
        parts.append(f'<path d="M{path}" stroke-width="2" stroke="#314860" marker-end="url(#seta)" fill="none"/>')
    def circle(x,y,color):
        parts.append(f'<circle cx="{x}" cy="{y}" r="18" fill="{color}" stroke="#36445a" stroke-width="2"/>')
    text(560,29,p['categoria']+'  /  '+p['nome'])
    for i,role in enumerate(['Solicitante']+p['papeis']):
        y=125+i*160
        c=['#fff9c7','#c6e3e5','#b9f6f5','#c1deff'][i]
        parts.append(f'<rect x="10" y="{y-80}" width="1100" height="160" fill="{c}" stroke="#748299"/><path d="M180 {y-80}v160" stroke="#748299"/>')
        words=wrap(role,width=16)
        for j,w in enumerate(words):text(95,y+5-10*(len(words)-1)+20*j,w)
    circle(325,115,'#88efac');text(325,86,'Início')
    box(803,115,'Corrigir solicitação')
    arrow('325 134 V248');arrow('705 115 H433 V221 H374 V248')
    text(555,103,'Reenviar','small')
    for i,task in enumerate(tasks):
        y=285+i*160
        box(325,y,task);arrow(f'423 {y} H530')
        parts.append(f'<path d="M570 {y-40}l40 40 -40 40 -40 -40Z" fill="#fff6ad" stroke="#42516a" stroke-width="2"/>')
        text(570,y+6,'?')
        arrow(f'610 {y} H778');text(689,y-10,'Recusar','small')
        circle(798,y,'#ff958e');text(798,y+6,'×')
        x=930+65*i
        arrow(f'570 {y-40} V{y-57} H{x} V{139-i*24} H902')
        text(695,y-63,'Devolver','small')
        if i<len(tasks)-1:
            arrow(f'570 {y+40} V{y+64} H325 V{y+123}')
            text(432,y+56,'Aprovar','small')
        else:
            arrow(f'570 {y+40} V{y+56} H351')
            text(442,y+48,'Aprovar','small')
            circle(330,y+56,'#ffaea7');text(267,y+61,'Fim','small')
    return ''.join(parts)+'</svg>'
