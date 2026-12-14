"""Generate the two self-contained profile SVGs. Python 3, no dependencies."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
THEMES = {
    'dark': dict(bg='#0d1117', card='#161b22', line='#30363d', text='#f0f6fc', muted='#9da7b3', accent='#56d364', soft='#163525', tile='#21262d', blue='#79c0ff'),
    'light': dict(bg='#ffffff', card='#f6f8fa', line='#d0d7de', text='#1f2328', muted='#59636e', accent='#187b35', soft='#dafbe1', tile='#eaeef2', blue='#0969da'),
}

def build(theme):
    p = THEMES[theme]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="422" viewBox="0 0 880 422" role="img" aria-labelledby="title desc">',
           '<title id="title">OrvethCode — Bento developer profile</title>',
           '<desc id="desc">OrvethCode. Creating useful digital tools. Interests: web development, automation, AI. Tools: JavaScript, Python, React, Node.js. Building and learning.</desc>',
           '<defs><pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="'+p['line']+'"/></pattern></defs>']
    def add(s): out.append(s)
    def rect(x,y,w,h,fill,stroke=None,r=14):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"'+(f' stroke="{stroke}"' if stroke else '')+'/>')
    def txt(x,y,s,size=14,color='text',weight=400,mono=False,anchor='start',spacing=0):
        fam = 'monospace' if mono else 'Arial, Helvetica, sans-serif'
        add(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{p[color]}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(s)}</text>')
    def card(x,y,w,h): rect(x,y,w,h,p['card'],p['line'])
    def label(x,y,s): txt(x,y,s,11,'muted',600,True,spacing=1.4)
    def line(x1,y1,x2,y2): add(f'<path d="M{x1} {y1}H{x2}" stroke="{p["line"]}"/>')
    rect(0,0,880,422,p['bg'],r=16)
    # Main introduction and code mark.
    card(12,12,544,228); card(568,12,300,228)
    label(36,42,'01 / HELLO, WORLD.')
    add(f'<circle cx="513" cy="38" r="4" fill="{p["accent"]}"/>')
    txt(36,105,'OrvethCode',51,'text',700,spacing=-2)
    txt(36,139,'Creating useful digital tools.',21,'muted')
    line(36,163,532,163)
    for x,w,s in [(36,140,'WEB DEVELOPMENT'),(186,118,'AUTOMATION'),(314,108,'AI SYSTEMS')]:
        rect(x,181,w,32,p['tile'],p['line'],7)
        txt(x+w/2,201,s,11,'text',600,True,'middle')
    label(592,42,'02 / DEVELOPER')
    add('<rect x="588" y="57" width="260" height="112" rx="10" fill="url(#dots)"/>')
    add(f'<circle cx="718" cy="113" r="49" fill="{p["card"]}" stroke="{p["line"]}"/>')
    add(f'<path d="M698 96l-18 17 18 17 M738 96l18 17-18 17 M726 91l-16 44" fill="none" stroke="{p["text"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    txt(718,191,'BUILD / LEARN / REPEAT',12,'muted',600,True,'middle',.5)
    # Bottom row.
    card(12,252,344,158); card(368,252,188,158); card(568,252,300,158)
    label(32,280,'03 / TECH STACK')
    tech = [(32,'JS','JavaScript','#f7df1e','#24292f'),(112,'PY','Python','#3776ab','#ffffff'),(192,'RE','React','#61dafb','#17252a'),(272,'N','Node.js','#43853d','#ffffff')]
    for x,initial,name,bg,fg in tech:
        rect(x,300,48,48,bg,r=10)
        add(f'<text x="{x+24}" y="330" font-family="Arial, sans-serif" font-weight="700" font-size="19" fill="{fg}" text-anchor="middle">{initial}</text>')
        txt(x+24,369,name,11,'muted',400,False,'middle')
    label(388,280,'04 / STATUS')
    rect(388,301,148,26,p['soft'],r=13)
    add(f'<circle cx="401" cy="314" r="3.5" fill="{p["accent"]}"/>')
    txt(412,318,'IN PROGRESS',10,'accent',600,True)
    txt(388,353,'Building',23,'text',700)
    txt(388,377,'& learning.',17,'muted')
    label(588,280,'05 / EXPLORING')
    # Abstract pixel arrow, decorative rather than invented activity metrics.
    pixels = ['0001000','0011100','0111110','1111111','0011100','0011100']
    for row,pattern in enumerate(pixels):
        for col,bit in enumerate(pattern):
            rect(752+col*12,299+row*12,9,9,p['accent'] if bit=='1' else p['tile'],r=2)
    txt(588,322,'Curiosity',21,'text',700)
    txt(588,346,'over comfort.',18,'muted')
    txt(588,382,'// KEEP EXPLORING',10,'accent',600,True)
    add('</svg>')
    return '\n'.join(out)+'\n'

if __name__ == '__main__':
    (ROOT/'assets').mkdir(exist_ok=True)
    for theme in THEMES:
        (ROOT/'assets'/f'bento-{theme}.svg').write_text(build(theme), encoding='utf-8')
