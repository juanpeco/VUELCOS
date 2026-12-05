# -*- coding: utf-8 -*-
"""Ilustraciones originales de demostración para VUELCOS COMICS (SVG vectorial propio).
Todos los personajes son inventados por VUELCOS: no representan a ningún cliente real."""
import html as H
INK = '#1B1530'
RED = '#DC2626'
CREAM = '#FFF6E3'
YEL = '#FBBF24'
TEAL = '#14B8A6'
SKY = '#7DD3FC'
NAVY = '#0F172A'
def E(s): return H.escape(s, quote=True)
def TLB(t, size, w): return f' textLength="{min(len(t)*size*.45, w*.62):.0f}" lengthAdjust="spacingAndGlyphs"'
def TL(t, size, k=0.47): return f' textLength="{len(t)*size*k:.0f}" lengthAdjust="spacingAndGlyphs"'

def _hair(x, y, kind, c):
    if kind == 'short':
        return f'<path d="M{x-27} {y-2} Q{x-30} {y-34} {x} {y-33} Q{x+30} {y-34} {x+27} {y-2} Q{x+14} {y-16} {x-4} {y-14} Q{x-18} {y-12} {x-27} {y-2}Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    if kind == 'long':
        return (f'<path d="M{x-28} {y+26} Q{x-34} {y-36} {x} {y-34} Q{x+34} {y-36} {x+28} {y+26} Q{x+22} {y+8} {x+22} {y-6} Q{x+4} {y-14} {x-14} {y-12} Q{x-22} {y} {x-22} {y+8} Q{x-24} {y+20} {x-28} {y+26}Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    if kind == 'curly':
        s = ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="13" fill="{c}" stroke="{INK}" stroke-width="4"/>' for dx, dy in [(-20, -14), (-8, -26), (8, -26), (20, -14), (-26, 0), (26, 0)])
        return s + f'<path d="M{x-22} {y-8} Q{x} {y-22} {x+22} {y-8} L{x+22} {y-14} L{x-22} {y-14}Z" fill="{c}"/>'
    if kind == 'bun':
        return (f'<circle cx="{x}" cy="{y-38}" r="11" fill="{c}" stroke="{INK}" stroke-width="4"/>' + _hair(x, y, 'short', c))
    if kind == 'bald':
        return ''
    return ''

def person(x, y, s=1.0, skin='#F2C29B', hair='#3B2A20', style='short', top=RED, bottom=NAVY, pose='stand', mouth='smile', cape=None, extra=''):
    """Figura de pie; (x,y) = centro de los pies. Altura aprox. 165*s."""
    g = [f'<g transform="translate({x} {y}) scale({s})">']
    X, Y = 0, 0
    if cape:
        g.append(f'<path d="M-20 -108 Q-48 -60 -40 -14 L40 -14 Q48 -60 20 -108Z" fill="{cape}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    # piernas
    g.append(f'<rect x="-17" y="-52" width="14" height="44" rx="5" fill="{bottom}" stroke="{INK}" stroke-width="4"/><rect x="3" y="-52" width="14" height="44" rx="5" fill="{bottom}" stroke="{INK}" stroke-width="4"/>')
    g.append(f'<ellipse cx="-12" cy="-5" rx="12" ry="7" fill="{INK}"/><ellipse cx="12" cy="-5" rx="12" ry="7" fill="{INK}"/>')
    # brazos (detrás del torso se dibujan antes)
    arm = lambda x1, y1, x2, y2: f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{INK}" stroke-width="15" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="{top}" stroke-width="9" stroke-linecap="round"/><circle cx="{x2}" cy="{y2}" r="7" fill="{skin}" stroke="{INK}" stroke-width="3.5"/>'
    arms = {
        'stand': (arm(-20, -98, -30, -60), arm(20, -98, 30, -60)),
        'wave': (arm(-20, -98, -30, -60), arm(20, -98, 40, -140)),
        'up': (arm(-20, -98, -42, -142), arm(20, -98, 42, -142)),
        'point': (arm(-20, -98, -30, -60), arm(20, -98, 62, -104)),
        'hero': (arm(-20, -98, -52, -92), arm(20, -98, 62, -140)),
        'hug': (arm(-20, -98, 6, -72), arm(20, -98, -6, -72)),
    }[pose]
    g.append(arms[0])
    # torso
    g.append(f'<rect x="-23" y="-110" width="46" height="62" rx="12" fill="{top}" stroke="{INK}" stroke-width="4"/>')
    g.append(arms[1])
    g.append(extra)
    # cabeza
    g.append(f'<rect x="-6" y="-122" width="12" height="14" fill="{skin}" stroke="{INK}" stroke-width="3.5"/>')
    g.append(f'<circle cx="0" cy="-138" r="27" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    g.append(_hair(0, -138, style, hair))
    g.append(f'<ellipse cx="-9.5" cy="-136" rx="3.2" ry="4.4" fill="{INK}"/><ellipse cx="9.5" cy="-136" rx="3.2" ry="4.4" fill="{INK}"/>')
    g.append({'smile': f'<path d="M-9 -123 Q0 -114 9 -123" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>',
              'open': f'<path d="M-9 -125 Q0 -108 9 -125Z" fill="{INK}"/><path d="M-5 -118 Q0 -113 5 -118" fill="#F87171"/>',
              'wow': f'<ellipse cx="0" cy="-120" rx="5" ry="6.5" fill="{INK}"/>',
              'hmm': f'<path d="M-8 -121 L8 -123" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>'}[mouth])
    g.append('</g>')
    return ''.join(g)

def dog(x, y, s=1.0, c='#C58A4B', ear='#7A4B20', cape=None, face=1):
    f = face
    g = [f'<g transform="translate({x} {y}) scale({s*f} {s})">']
    g.append(f'<path d="M-44 -50 Q-72 -66 -64 -92" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M-44 -50 Q-72 -66 -64 -92" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>')
    if cape: g.append(f'<path d="M-24 -66 Q-70 -50 -62 -12 L-18 -34Z" fill="{cape}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    for lx in (-34, -14, 18, 38):
        g.append(f'<rect x="{lx-6}" y="-30" width="12" height="30" rx="5" fill="{c}" stroke="{INK}" stroke-width="4"/>')
    g.append(f'<ellipse cx="0" cy="-52" rx="52" ry="28" fill="{c}" stroke="{INK}" stroke-width="4"/>')
    g.append(f'<circle cx="46" cy="-76" r="25" fill="{c}" stroke="{INK}" stroke-width="4"/>')
    g.append(f'<path d="M30 -96 Q18 -104 18 -76 Q22 -66 32 -74Z" fill="{ear}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    g.append(f'<ellipse cx="62" cy="-68" rx="14" ry="10" fill="#FBE7C6" stroke="{INK}" stroke-width="3.5"/><ellipse cx="70" cy="-72" rx="5" ry="4" fill="{INK}"/>')
    g.append(f'<circle cx="48" cy="-84" r="4" fill="{INK}"/><path d="M56 -58 Q62 -52 68 -58" fill="#F87171" stroke="{INK}" stroke-width="2.5"/>')
    g.append('</g>')
    return ''.join(g)

def dino(x, y, s=1.0, c='#4ADE80', belly='#BBF7D0', face=1, baby=False):
    f = face
    g = [f'<g transform="translate({x} {y}) scale({s*f} {s})">']
    if baby:
        g.append(f'<path d="M-30 -30 Q-58 -26 -62 -8 Q-40 -14 -26 -12Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
        g.append(f'<ellipse cx="0" cy="-34" rx="34" ry="28" fill="{c}" stroke="{INK}" stroke-width="4"/><ellipse cx="6" cy="-26" rx="20" ry="16" fill="{belly}"/>')
        for lx in (-14, 14): g.append(f'<rect x="{lx-7}" y="-20" width="14" height="20" rx="6" fill="{c}" stroke="{INK}" stroke-width="4"/>')
        g.append(f'<circle cx="26" cy="-62" r="26" fill="{c}" stroke="{INK}" stroke-width="4"/>')
        g.append(f'<circle cx="34" cy="-66" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="36" cy="-66" r="4" fill="{INK}"/><path d="M26 -50 Q38 -42 48 -52" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>')
        g.append(''.join(f'<path d="M{px} -86 l6 -12 l6 12Z" fill="{RED}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' for px in (8, 22)))
    else:
        g.append(f'<path d="M-70 -70 Q-120 -44 -132 -6 Q-90 -22 -60 -30Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
        for lx in (-32, 26): g.append(f'<rect x="{lx-14}" y="-60" width="28" height="60" rx="12" fill="{c}" stroke="{INK}" stroke-width="4"/>')
        g.append(f'<ellipse cx="0" cy="-90" rx="82" ry="52" fill="{c}" stroke="{INK}" stroke-width="4"/><ellipse cx="6" cy="-74" rx="58" ry="30" fill="{belly}"/>')
        g.append(''.join(f'<path d="M{px} -136 l10 -22 l10 22Z" fill="{RED}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>' for px in (-40, -12, 16, 42)))
        g.append(f'<path d="M46 -118 Q70 -150 74 -190" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><path d="M46 -118 Q70 -150 74 -190" fill="none" stroke="{c}" stroke-width="32" stroke-linecap="round"/>')
        g.append(f'<ellipse cx="90" cy="-198" rx="34" ry="24" fill="{c}" stroke="{INK}" stroke-width="4"/>')
        g.append(f'<circle cx="92" cy="-206" r="7" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="94" cy="-206" r="3.4" fill="{INK}"/><path d="M80 -186 Q96 -176 114 -188" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>')
        g.append(''.join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{belly}" opacity=".75"/>' for cx, cy in [(-40, -110), (-18, -96), (30, -116)]))
    g.append('</g>')
    return ''.join(g)

# ---------- fondos y atrezo ----------
def bg(c1, c2=None, ground=None, gy=236):
    s = f'<rect width="400" height="300" fill="{c1}"/>'
    if c2: s += f'<rect y="0" width="400" height="120" fill="{c2}" opacity=".55"/>'
    if ground: s += f'<rect y="{gy}" width="400" height="{300-gy}" fill="{ground}" stroke="{INK}" stroke-width="4"/>'
    return s
def halftone(y=0, h=300, op=1):
    return f'<rect y="{y}" width="400" height="{h}" fill="url(#ht)" opacity="{op}"/>'
def mountains(color, y=236, peaks=((40, 130), (140, 90), (250, 120), (350, 100))):
    pts = f'0,{y} ' + ' '.join(f'{x},{h} {x+60},{y}' for x, h in peaks) + f' 400,{y}'
    return f'<polygon points="{pts}" fill="{color}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
def sun(x, y, r=34, c=YEL): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="4"/>'
def cloud(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-52 -22 -26 -24 Q-18 -44 6 -34 Q30 -42 36 -18 Q58 -16 46 0Z" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>'
def tree(x, y, s=1, c='#22C55E'): return f'<g transform="translate({x} {y}) scale({s})"><rect x="-7" y="-50" width="14" height="50" fill="#92400E" stroke="{INK}" stroke-width="4"/><circle cx="0" cy="-70" r="34" fill="{c}" stroke="{INK}" stroke-width="4"/><circle cx="-22" cy="-52" r="22" fill="{c}" stroke="{INK}" stroke-width="4"/><circle cx="22" cy="-52" r="22" fill="{c}" stroke="{INK}" stroke-width="4"/></g>'
def stars(pts, c='#fff'): return ''.join(f'<path transform="translate({x} {y}) scale({s})" d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6Z" fill="{c}"/>' for x, y, s in pts)
def burst(x, y, w, h, text, fill=YEL, size=30, rot=-6):
    pts = []
    import math
    n = 14
    for i in range(n * 2):
        a = math.pi * i / n
        r = 1.0 if i % 2 == 0 else .68
        pts.append(f'{x+math.cos(a)*w/2*r:.1f},{y+math.sin(a)*h/2*r:.1f}')
    return (f'<g transform="rotate({rot} {x} {y})"><polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<text x="{x}" y="{y+size*.36:.1f}" text-anchor="middle" font-family="\'Big Shoulders Display\',Impact,sans-serif" font-weight="900" font-size="{size}" fill="{INK}"{TLB(text,size,w)}>{E(text)}</text></g>')
def bubble(x, y, w, h, text, tx=0, ty=24, size=21, fill='#fff'):
    """Bocadillo con centro (x,y); la cola apunta a (x+tx, y+h/2+ty)."""
    tail = f'<path d="M{x+tx*.35-12} {y+h/2-4} L{x+tx} {y+h/2+ty} L{x+tx*.35+12} {y+h/2-4}Z" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    body = f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{h/2}" fill="{fill}" stroke="{INK}" stroke-width="4"/>'
    patch = f'<path d="M{x+tx*.35-9} {y+h/2-6} L{x+tx*.35+9} {y+h/2-6} L{x+tx*.35+9} {y+h/2+1} L{x+tx*.35-9} {y+h/2+1}Z" fill="{fill}"/>'
    lines = text.split('|')
    t = ''.join(f'<text x="{x}" y="{y+size*.35-(len(lines)-1)*size*.55+i*size*1.1:.1f}" text-anchor="middle" font-family="\'Big Shoulders Display\',Impact,sans-serif" font-weight="800" font-size="{size}" fill="{INK}"{TL(l,size)}>{E(l)}</text>' for i, l in enumerate(lines))
    return tail + body + patch + t
def caption(x, y, w, text, size=16):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="28" fill="{YEL}" stroke="{INK}" stroke-width="3.5"/>'
            f'<text x="{x+w/2}" y="{y+19.5}" text-anchor="middle" font-family="\'Big Shoulders Display\',Impact,sans-serif" font-weight="800" font-size="{size}" fill="{INK}"{TL(text,size)}>{E(text)}</text>')
def heart(x, y, s=1, c=RED): return f'<path transform="translate({x} {y}) scale({s})" d="M0 10 C-22 -6 -16 -22 0 -12 C16 -22 22 -6 0 10Z" fill="{c}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
def speed(x1, x2, ys, c='#fff'): return ''.join(f'<path d="M{x1} {y} L{x2} {y}" stroke="{c}" stroke-width="4" stroke-linecap="round" opacity=".85"/>' for y in ys)

# ---------- escenas (lienzo 400x300) ----------
SK = ['#F2C29B', '#E0A87C', '#B97C50', '#8A5A36', '#FAD7B8']
def P(i, **k): return person(**k)

def dino1():
    return (bg('#14532D', '#166534') + tree(40, 250, 1.2, '#16A34A') + tree(360, 250, 1.1, '#15803D')
        + f'<ellipse cx="200" cy="165" rx="82" ry="108" fill="#312E81" stroke="{INK}" stroke-width="5"/><ellipse cx="200" cy="165" rx="62" ry="88" fill="#6366F1"/><ellipse cx="200" cy="165" rx="40" ry="62" fill="#A5B4FC"/><ellipse cx="200" cy="165" rx="18" ry="30" fill="#fff"/>'
        + stars([(150, 90, 1), (250, 110, 1.2), (140, 200, .9), (262, 220, 1.1), (200, 70, .8)], '#FDE68A')
        + f'<rect y="250" width="400" height="50" fill="#365314" stroke="{INK}" stroke-width="4"/>'
        + person(92, 262, .86, SK[0], '#3B2A20', 'short', RED, NAVY, 'point') + person(318, 262, .86, SK[2], '#1F1A17', 'curly', '#2563EB', '#334155', 'wow' and 'up', 'wow')
        + bubble(96, 54, 138, 46, '¡UN PORTAL!', 18, 30) + halftone(0, 300, .6))
def dino2():
    return (bg('#FDBA74', '#FEF3C7') + sun(330, 62, 36, '#FDE047') + mountains('#B45309', 238, ((10, 140), (130, 100), (270, 130)))
        + f'<rect y="236" width="400" height="64" fill="#65A30D" stroke="{INK}" stroke-width="4"/>'
        + dino(250, 262, .95, '#4ADE80') + dino(104, 250, .5, '#38BDF8', '#E0F2FE', -1)
        + person(40, 292, .72, SK[1], '#1F1A17', 'short', '#F59E0B', NAVY, 'up', 'open') + person(132, 296, .72, SK[3], '#111', 'curly', '#EC4899', '#334155', 'wave', 'wow')
        + caption(8, 8, 214, 'Un valle lleno de dinosaurios…') + halftone(0, 300, .55))
def dino3():
    return (bg('#FEF3C7', '#FDE68A') + sun(60, 56, 30, '#FB923C') + cloud(320, 60, 1.1)
        + f'<rect y="244" width="400" height="56" fill="#A3E635" stroke="{INK}" stroke-width="4"/>'
        + dino(230, 276, 1.15, '#34D399', '#D1FAE5', 1, True) + person(92, 282, .98, SK[0], '#3B2A20', 'long', '#8B5CF6', NAVY, 'hug', 'smile') + person(344, 282, .9, SK[2], '#1F1A17', 'short', RED, '#334155', 'wave', 'smile')
        + heart(190, 138, 1.4) + bubble(300, 100, 122, 42, '¡TE AYUDAMOS!', -42, 26, 17) + halftone(0, 300, .5))

def hero1():
    return (bg('#1E1B4B', '#312E81') + stars([(40, 40, 1), (120, 70, .8), (330, 50, 1.2), (260, 100, .7)]) + f'<circle cx="320" cy="64" r="26" fill="#FEF9C3" stroke="{INK}" stroke-width="4"/>'
        + f'<rect x="0" y="190" width="150" height="110" fill="#334155" stroke="{INK}" stroke-width="4"/><rect x="170" y="150" width="110" height="150" fill="#475569" stroke="{INK}" stroke-width="4"/><rect x="290" y="210" width="110" height="90" fill="#334155" stroke="{INK}" stroke-width="4"/>'
        + ''.join(f'<rect x="{x}" y="{y}" width="10" height="14" fill="#FDE68A"/>' for x in (190, 214, 238) for y in (172, 204, 236))
        + f'<rect x="120" y="244" width="270" height="56" fill="#1E293B" stroke="{INK}" stroke-width="4"/>'
        + person(110, 262, .9, SK[0], '#3B2A20', 'short', '#DC2626', '#1D4ED8', 'hero', 'smile', cape='#F59E0B') + person(240, 262, .78, SK[2], '#111', 'curly', '#16A34A', '#1F2937', 'up', 'open', cape='#A855F7')
        + bubble(318, 130, 130, 48, '¡LA CIUDAD|NOS NECESITA!', -30, 20, 16) + halftone(0, 300, .5))
def hero2():
    return (bg('#38BDF8', '#BAE6FD') + cloud(70, 70, 1.3) + cloud(330, 52, 1) + speed(20, 150, (110, 150, 190, 230)) 
        + f'<rect x="20" y="240" width="60" height="60" fill="#475569" stroke="{INK}" stroke-width="4"/><rect x="90" y="214" width="70" height="86" fill="#64748B" stroke="{INK}" stroke-width="4"/><rect x="300" y="226" width="80" height="74" fill="#475569" stroke="{INK}" stroke-width="4"/>'
        + f'<g transform="translate(220 150) rotate(-12) scale(1.15)">' + person(0, 100, 1, SK[0], '#3B2A20', 'short', '#DC2626', '#1D4ED8', 'hero', 'open', cape='#F59E0B').replace('translate(0 100)', 'translate(0 100)') + '</g>'
        + burst(80, 150, 120, 70, '¡ZUM!', '#FDE047', 34, -8) + halftone(0, 300, .5))
def hero3():
    return (bg('#FCA5A5', '#FECACA') + f'<rect y="236" width="400" height="64" fill="#6B7280" stroke="{INK}" stroke-width="4"/>'
        + f'<g transform="rotate(8 280 200)"><rect x="236" y="130" width="90" height="106" fill="#78716C" stroke="{INK}" stroke-width="4"/><path d="M236 150 L326 150 M236 180 L326 180" stroke="{INK}" stroke-width="3"/></g>'
        + person(110, 262, 1, SK[0], '#3B2A20', 'short', '#DC2626', '#1D4ED8', 'hero', 'open', cape='#F59E0B') + person(344, 270, .6, SK[3], '#111', 'curly', '#2563EB', '#334155', 'wave', 'wow')
        + burst(250, 80, 140, 80, '¡POW!', RED, 38, 6).replace(f'fill="{INK}">¡POW', 'fill="#fff">¡POW') + halftone(0, 300, .5))

def fan1():
    return (bg('#6D28D9', '#A78BFA') + stars([(60, 50, 1.2), (330, 40, 1), (200, 80, .8), (110, 120, .7)], '#FDE68A') + mountains('#4C1D95', 236, ((20, 150), (270, 140)))
        + f'<path d="M150 236 L150 150 L170 150 L170 130 L190 130 L190 150 L210 150 L210 130 L230 130 L230 150 L250 150 L250 236Z" fill="#E9D5FF" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M175 236 L175 196 Q200 170 225 196 L225 236Z" fill="#5B21B6" stroke="{INK}" stroke-width="4"/>'
        + f'<path d="M140 150 L200 80 L260 150Z" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        + f'<rect y="236" width="400" height="64" fill="#4ADE80" stroke="{INK}" stroke-width="4"/>' + person(70, 276, .9, SK[0], '#7C2D12', 'long', '#7C3AED', '#1E1B4B', 'point', 'wow', cape='#0EA5E9')
        + bubble(310, 70, 130, 44, '¡ES MÁGICO!', -60, 30, 19) + halftone(0, 300, .5))
def fan2():
    return (bg('#312E81', '#4338CA') + stars([(50, 50, 1), (340, 60, 1.3), (180, 40, .8), (300, 130, .9)], '#FDE68A')
        + f'<path d="M0 240 Q120 190 220 236 T400 220 V300 H0Z" fill="#166534" stroke="{INK}" stroke-width="4"/>'
        + f'<g transform="translate(270 160)"><path d="M-70 40 Q-30 -10 20 10 Q60 -40 90 -10 L70 30 Q40 50 -10 56Z" fill="#EF4444" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><circle cx="82" cy="-4" r="22" fill="#EF4444" stroke="{INK}" stroke-width="4"/><circle cx="90" cy="-8" r="5" fill="#fff" stroke="{INK}" stroke-width="2.5"/><path d="M-10 -4 Q10 -50 40 -20Z" fill="#FCA5A5" stroke="{INK}" stroke-width="4"/></g>'
        + person(76, 276, .9, SK[4], '#111', 'bun', '#14B8A6', '#1F2937', 'hero', 'smile') + f'<path d="M126 176 L150 154" stroke="#92400E" stroke-width="6" stroke-linecap="round"/>' + stars([(152, 150, 1.6), (170, 134, 1), (138, 138, .8)], YEL)
        + bubble(150, 60, 150, 44, '¡HOLA, DRAGÓN!', -40, 34, 18) + halftone(0, 300, .5))
def fan3():
    return (bg('#0F766E', '#14B8A6') + stars([(60, 60, 1.4), (330, 80, 1.2), (200, 40, 1), (110, 150, .8), (300, 200, .9), (250, 100, .7)], '#FEF08A')
        + f'<rect y="244" width="400" height="56" fill="#115E59" stroke="{INK}" stroke-width="4"/>' + person(120, 276, .95, SK[1], '#1F1A17', 'short', '#F59E0B', '#1E3A8A', 'up', 'wow', cape='#EC4899') + person(280, 276, .95, SK[0], '#7C2D12', 'long', '#E11D48', '#1F2937', 'up', 'open')
        + f'<circle cx="200" cy="120" r="46" fill="#FEF9C3" stroke="{INK}" stroke-width="4"/>' + stars([(200, 120, 3.6)], YEL) + caption(104, 252 - 0, 192, 'Y la magia se hizo realidad') + halftone(0, 300, .45))

def fam1():
    return (bg('#7DD3FC', '#E0F2FE') + sun(330, 56) + mountains('#64748B', 224, ((0, 120), (120, 90), (240, 130), (330, 100)))
        + f'<rect y="224" width="400" height="76" fill="#84CC16" stroke="{INK}" stroke-width="4"/>' + tree(360, 248, 1) + tree(30, 246, .9, '#16A34A')
        + f'<path d="M140 258 L200 160 L260 258Z" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M200 160 L200 258" stroke="{INK}" stroke-width="3"/><path d="M188 258 L200 214 L212 258Z" fill="{INK}"/>'
        + person(90, 282, 1, SK[0], '#3B2A20', 'short', '#2563EB', '#334155', 'wave', 'smile') + person(300, 284, .6, SK[1], '#1F1A17', 'curly', '#F59E0B', NAVY, 'up', 'open') + caption(8, 8, 160, 'Sábado de acampada') + halftone(0, 300, .5))
def fam2():
    return (bg('#1E1B4B', '#312E81') + stars([(60, 50, 1.2), (340, 70, 1), (200, 40, .8), (290, 30, .7)], '#FDE68A') + f'<rect y="248" width="400" height="52" fill="#14532D" stroke="{INK}" stroke-width="4"/>'
        + f'<path d="M170 258 L230 258" stroke="#78350F" stroke-width="12" stroke-linecap="round"/><path d="M200 252 Q176 218 200 188 Q206 214 224 206 Q232 232 200 252Z" fill="#F97316" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M200 248 Q190 232 202 216 Q212 232 200 248Z" fill="#FDE047"/>'
        + person(80, 280, .95, SK[0], '#3B2A20', 'short', '#2563EB', '#334155', 'stand', 'smile') + person(326, 280, .95, SK[2], '#111', 'long', '#E11D48', '#1F2937', 'stand', 'smile') + person(240, 288, .55, SK[1], '#1F1A17', 'curly', '#F59E0B', NAVY, 'hug', 'open')
        + bubble(100, 80, 150, 46, '¿OTRA HISTORIA?', 8, 36, 18) + halftone(0, 300, .5))
def fam3():
    return (bg('#FDBA74', '#FEF3C7') + sun(200, 150, 70, '#FDE047') + mountains('#7C2D12', 250, ((0, 150), (110, 190), (230, 130), (320, 180))) + f'<rect y="250" width="400" height="50" fill="#4D7C0F" stroke="{INK}" stroke-width="4"/>'
        + person(110, 280, 1, SK[0], '#3B2A20', 'short', '#2563EB', '#334155', 'up', 'open') + person(210, 284, .85, SK[2], '#111', 'long', '#E11D48', '#1F2937', 'up', 'open') + person(290, 284, .6, SK[1], '#1F1A17', 'curly', '#F59E0B', NAVY, 'up', 'wow')
        + burst(310, 70, 130, 70, '¡LA CIMA!', '#fff', 26, 5) + halftone(0, 300, .5))

def mys1():
    return (bg('#1F2937', '#374151') + f'<circle cx="320" cy="60" r="28" fill="#FEF9C3" stroke="{INK}" stroke-width="4"/>'
        + f'<path d="M190 250 L190 130 L220 100 L260 130 L300 100 L330 130 L330 250Z" fill="#4B5563" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><rect x="240" y="190" width="40" height="60" fill="#111827" stroke="{INK}" stroke-width="4"/>'
        + ''.join(f'<rect x="{x}" y="{y}" width="18" height="24" fill="#FDE047" stroke="{INK}" stroke-width="3"/>' for x, y in ((205, 150), (295, 150), (205, 200)))
        + f'<rect y="250" width="400" height="50" fill="#111827" stroke="{INK}" stroke-width="4"/>' + person(90, 282, .95, SK[0], '#3B2A20', 'short', '#B45309', '#1F2937', 'point', 'hmm')
        + f'<circle cx="160" cy="146" r="22" fill="#BAE6FD" stroke="{INK}" stroke-width="5" opacity=".9"/><path d="M146 162 L120 190" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' + bubble(80, 60, 120, 40, 'HMM… ¿QUÉ|ES ESO?', 8, 30, 15) + halftone(0, 300, .5))
def mys2():
    return (bg('#111827', '#1F2937') + f'<rect y="240" width="400" height="60" fill="#78350F" stroke="{INK}" stroke-width="4"/>'
        + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="14" fill="#451A03" transform="rotate({r} {x} {y})"/>' for x, y, r in ((60, 270, 20), (110, 258, -10), (160, 270, 20), (210, 258, -10), (260, 270, 20)))
        + f'<path d="M290 240 Q300 120 340 100 Q380 120 386 240Z" fill="#000" opacity=".8"/><circle cx="330" cy="150" r="5" fill="#FDE047"/><circle cx="352" cy="150" r="5" fill="#FDE047"/>'
        + stars([(40, 40, 1), (200, 60, .7), (120, 90, .9)], '#FEF08A') + caption(8, 8, 210, 'Huellas que nadie esperaba') + burst(200, 150, 120, 62, '¿QUIÉN?', '#FDE047', 28, -5) + halftone(0, 300, .5))
def mys3():
    return (bg('#7C2D12', '#9A3412') + f'<rect y="236" width="400" height="64" fill="#451A03" stroke="{INK}" stroke-width="4"/>'
        + f'<g transform="translate(200 190)"><rect x="-70" y="-50" width="140" height="90" rx="8" fill="#B45309" stroke="{INK}" stroke-width="5"/><rect x="-70" y="-50" width="140" height="30" fill="#92400E" stroke="{INK}" stroke-width="5"/><rect x="-12" y="-28" width="24" height="26" rx="4" fill="{YEL}" stroke="{INK}" stroke-width="4"/></g>'
        + stars([(120, 100, 1.6), (290, 90, 1.2), (200, 70, 1)], '#FDE047') + person(60, 282, .92, SK[0], '#3B2A20', 'short', '#B45309', '#1F2937', 'up', 'wow') + person(340, 284, .92, SK[3], '#111', 'bun', '#0EA5E9', '#1F2937', 'up', 'open')
        + bubble(200, 40, 170, 40, '¡LA LLAVE DEL BAÚL!', 0, 22, 17) + halftone(0, 300, .5))

def pet1():
    return (bg('#86EFAC', '#DCFCE7') + sun(60, 54, 28) + cloud(300, 60) + f'<rect y="236" width="400" height="64" fill="#4ADE80" stroke="{INK}" stroke-width="4"/>'
        + dog(200, 270, 1.4, '#C58A4B', '#7A4B20', cape=RED) + speed(10, 90, (170, 200, 230)) + burst(320, 100, 110, 60, '¡GUAU!', '#FDE047', 28, 6) + halftone(0, 300, .5))
def pet2():
    return (bg('#FDE68A', '#FEF3C7') + f'<rect y="226" width="400" height="74" fill="#A16207" stroke="{INK}" stroke-width="4"/>'
        + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.55}" fill="#78350F"/>' for x, y, r in ((300, 262, 20), (340, 280, 14), (270, 285, 12), (60, 268, 10)))
        + dog(150, 262, 1.2, '#C58A4B', '#7A4B20') + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#92400E"/>' for x, y, r in ((236, 240, 5), (250, 226, 7), (262, 238, 4)))
        + caption(8, 8, 222, 'Algo huele a tesoro…') + halftone(0, 300, .5))
def pet3():
    return (bg('#FCA5A5', '#FECACA') + f'<rect y="240" width="400" height="60" fill="#FDBA74" stroke="{INK}" stroke-width="4"/>'
        + dog(130, 270, 1.3, '#C58A4B', '#7A4B20') + person(320, 282, .95, SK[0], '#3B2A20', 'long', '#8B5CF6', NAVY, 'hug', 'open')
        + f'<g transform="translate(250 220) rotate(-20)"><rect x="-34" y="-8" width="68" height="16" rx="8" fill="#F8FAFC" stroke="{INK}" stroke-width="4"/><circle cx="-34" cy="-9" r="9" fill="#F8FAFC" stroke="{INK}" stroke-width="4"/><circle cx="-34" cy="9" r="9" fill="#F8FAFC" stroke="{INK}" stroke-width="4"/><circle cx="34" cy="-9" r="9" fill="#F8FAFC" stroke="{INK}" stroke-width="4"/><circle cx="34" cy="9" r="9" fill="#F8FAFC" stroke="{INK}" stroke-width="4"/></g>'
        + heart(210, 90, 1.6) + heart(250, 60, 1) + bubble(325, 76, 120, 42, '¡BUEN CHICO!', -30, 32, 18) + halftone(0, 300, .5))

def sci1():
    return (bg('#0B1026', '#1E1B4B') + stars([(40, 40, 1), (110, 90, .8), (330, 50, 1.2), (260, 140, .9), (60, 170, .7), (370, 190, 1)])
        + f'<g transform="translate(200 150)"><path d="M0 -110 Q40 -60 36 40 L-36 40 Q-40 -60 0 -110Z" fill="#E2E8F0" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><circle cx="0" cy="-30" r="16" fill="#38BDF8" stroke="{INK}" stroke-width="5"/><path d="M-36 14 L-64 52 L-36 40Z M36 14 L64 52 L36 40Z" fill="{RED}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M-22 40 Q0 112 22 40Z" fill="#F97316" stroke="{INK}" stroke-width="5"/><path d="M-10 40 Q0 82 10 40Z" fill="#FDE047"/></g>'
        + f'<rect y="260" width="400" height="40" fill="#334155" stroke="{INK}" stroke-width="4"/>' + person(70, 284, .7, SK[0], '#3B2A20', 'short', '#F59E0B', '#1E293B', 'up', 'open') + person(330, 284, .7, SK[3], '#111', 'curly', '#0EA5E9', '#1E293B', 'up', 'wow')
        + burst(312, 120, 110, 56, '¡3, 2, 1!', '#FDE047', 24, 5) + halftone(0, 300, .45))
def sci2():
    return (bg('#7C2D12', '#C2410C') + f'<circle cx="320" cy="64" r="36" fill="#FDBA74" stroke="{INK}" stroke-width="4"/><circle cx="296" cy="76" r="8" fill="#FB923C"/>' + stars([(60, 50, 1), (180, 80, .8), (240, 40, .7)], '#FEF3C7')
        + f'<path d="M0 240 Q100 210 200 238 T400 226 V300 H0Z" fill="#9A3412" stroke="{INK}" stroke-width="4"/>' + person(90, 280, .95, SK[0], '#3B2A20', 'short', '#E2E8F0', '#475569', 'wave', 'wow')
        + f'<g transform="translate(290 262)"><ellipse cx="0" cy="-50" rx="38" ry="46" fill="#A3E635" stroke="{INK}" stroke-width="4"/><circle cx="-14" cy="-62" r="12" fill="#fff" stroke="{INK}" stroke-width="3.5"/><circle cx="14" cy="-62" r="12" fill="#fff" stroke="{INK}" stroke-width="3.5"/><circle cx="-14" cy="-62" r="5" fill="{INK}"/><circle cx="14" cy="-62" r="5" fill="{INK}"/><path d="M-12 -34 Q0 -22 12 -34" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/><path d="M-20 -92 L-30 -118 M20 -92 L30 -118" stroke="{INK}" stroke-width="4"/><circle cx="-30" cy="-120" r="6" fill="{RED}" stroke="{INK}" stroke-width="3"/><circle cx="30" cy="-120" r="6" fill="{RED}" stroke="{INK}" stroke-width="3"/></g>'
        + bubble(200, 70, 140, 44, '¡BIENVENIDOS|A MARTE!', 20, 32, 16) + halftone(0, 300, .5))
def sci3():
    return (bg('#0B1026', '#1E1B4B') + stars([(40, 40, 1.2), (110, 90, .8), (330, 60, 1.2), (260, 150, .9), (60, 200, .7), (370, 220, 1), (200, 30, .8)])
        + f'<circle cx="90" cy="220" r="64" fill="#38BDF8" stroke="{INK}" stroke-width="5"/><path d="M40 200 Q80 170 120 206 Q90 230 60 250Z" fill="#4ADE80" opacity=".9"/>' + f'<path d="M280 120 Q400 100 400 150 Q340 170 280 120Z" fill="#FBBF24" opacity="0"/>'
        + f'<g transform="translate(280 120)"><ellipse cx="0" cy="0" rx="62" ry="20" fill="#CBD5E1" stroke="{INK}" stroke-width="5"/><path d="M-30 -8 Q0 -56 30 -8Z" fill="#7DD3FC" stroke="{INK}" stroke-width="5"/>' + ''.join(f'<circle cx="{x}" cy="3" r="4" fill="{YEL}"/>' for x in (-38, -14, 14, 38)) + '</g>'
        + caption(8, 8, 232, 'Una amistad entre dos mundos') + heart(190, 170, 1.3) + halftone(0, 300, .45))

def rom1():
    return (bg('#FBCFE8', '#FCE7F3') + f'<rect y="240" width="400" height="60" fill="#FDA4AF" stroke="{INK}" stroke-width="4"/><rect x="120" y="212" width="160" height="14" rx="4" fill="#92400E" stroke="{INK}" stroke-width="4"/><rect x="190" y="226" width="20" height="40" fill="#92400E" stroke="{INK}" stroke-width="4"/>'
        + f'<path d="M150 212 L152 188 L174 188 L176 212Z M224 212 L226 188 L248 188 L250 212Z" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        + person(80, 280, 1, SK[0], '#3B2A20', 'short', '#2563EB', '#334155', 'wave', 'smile') + person(330, 280, 1, SK[1], '#7C2D12', 'long', '#E11D48', '#1F2937', 'wave', 'smile')
        + heart(200, 110, 2) + heart(166, 76, 1) + heart(236, 80, 1.2) + caption(8, 8, 190, 'Una cita… con sorpresa') + halftone(0, 300, .5))
def rom2():
    return (bg('#FEF3C7', '#FDE68A') + f'<rect y="244" width="400" height="56" fill="#FDBA74" stroke="{INK}" stroke-width="4"/>'
        + person(100, 276, 1, SK[0], '#3B2A20', 'short', '#2563EB', '#334155', 'up', 'wow') + person(300, 276, 1, SK[1], '#7C2D12', 'long', '#E11D48', '#1F2937', 'up', 'wow')
        + f'<g transform="translate(200 130) rotate(18)"><path d="M-22 -28 L22 -28 L16 28 L-16 28Z" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M-19 -14 L19 -14" stroke="#92400E" stroke-width="12"/></g>'
        + f'<path d="M180 160 Q160 190 150 240 M214 164 Q232 200 238 240" stroke="#92400E" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' + burst(200, 70, 150, 70, '¡ÑAM… SPLASH!', '#FDE047', 22, -4) + halftone(0, 300, .5))
def rom3():
    return (bg('#C4B5FD', '#DDD6FE') + f'<rect y="244" width="400" height="56" fill="#A78BFA" stroke="{INK}" stroke-width="4"/>'
        + person(130, 280, 1, SK[0], '#3B2A20', 'short', '#2563EB', '#334155', 'hug', 'open') + person(270, 280, 1, SK[1], '#7C2D12', 'long', '#E11D48', '#1F2937', 'hug', 'open')
        + ''.join(heart(x, y, s) for x, y, s in ((200, 70, 1.8), (120, 100, 1), (290, 96, 1.2), (200, 130, .8))) + bubble(200, 188, 170, 38, '¡JAJAJAJA!', 0, 22, 22) + halftone(0, 300, .5))

THEMES = [
 dict(key='dinosaurios', name='Aventuras con dinosaurios', blurb='Un portal, un valle prehistórico y un pequeño dinosaurio que necesita ayuda.', panels=[dino1, dino2, dino3],
      alts=['Dos niños señalan un portal brillante en un bosque', 'Dos niños y un dinosaurio gigante en un valle', 'Una niña abraza a una cría de dinosaurio']),
 dict(key='superheroes', name='Superhéroes', blurb='Capas, tejados y una ciudad que necesita héroes de verdad.', panels=[hero1, hero2, hero3],
      alts=['Dos superhéroes con capa sobre una azotea de noche', 'Un superhéroe vuela sobre la ciudad', 'Un superhéroe frena un obstáculo con un POW']),
 dict(key='fantasia', name='Fantasía y magia', blurb='Castillos, dragones y hechizos con nombre y apellidos.', panels=[fan1, fan2, fan3],
      alts=['Una maga ante un castillo violeta', 'Una niña saluda a un dragón rojo', 'Dos magos con una luz mágica sobre ellos']),
 dict(key='familia', name='Aventuras familiares', blurb='La excursión, la acampada o el viaje que nunca olvidaréis, ahora en viñetas.', panels=[fam1, fam2, fam3],
      alts=['Un padre y su hijo junto a una tienda de campaña', 'Una familia alrededor de una hoguera de noche', 'Tres personas celebran en la cima de una montaña']),
 dict(key='misterio', name='Misterios y detectives', blurb='Una lupa, una mansión y una pista que lo cambia todo.', panels=[mys1, mys2, mys3],
      alts=['Un detective con lupa ante una mansión', 'Huellas y una sombra misteriosa', 'Dos detectives encuentran un baúl con llave']),
 dict(key='mascotas', name='Mascotas protagonistas', blurb='Tu perro, tu gato o tu loro, con capa y todo, al frente de la historia.', panels=[pet1, pet2, pet3],
      alts=['Un perro con capa roja corre veloz', 'Un perro cava en busca de un tesoro', 'Una niña abraza a su perro junto a un hueso']),
 dict(key='ciencia-ficcion', name='Ciencia ficción', blurb='Cohetes, planetas lejanos y amigos de otros mundos.', panels=[sci1, sci2, sci3],
      alts=['Un cohete despega entre dos astronautas', 'Un astronauta saluda a un alienígena en Marte', 'Una nave espacial cerca de un planeta azul']),
 dict(key='romance-humor', name='Romance y humor', blurb='Una cita que se tuerce, un café derramado y muchas risas.', panels=[rom1, rom2, rom3],
      alts=['Una pareja en una cafetería con corazones', 'Una taza derramada y dos caras de sorpresa', 'Una pareja se abraza riendo']),
]

def sprite(keys=None):
    out = ['<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
           '<pattern id="ht" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="4.5" cy="4.5" r="1.7" fill="#1B1530" opacity=".16"/></pattern>']
    for t in THEMES:
        for i, fn in enumerate(t['panels']):
            if keys and f'p-{t["key"]}-{i+1}' not in keys: continue
            out.append(f'<symbol id="p-{t["key"]}-{i+1}" viewBox="0 0 400 300">{fn()}</symbol>')
    out.append('</defs></svg>')
    return ''.join(out)

def panel_svg(sym, alt=None, cls='pn'):
    lab = f' role="img" aria-label="{E(alt)}"' if alt else ' aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 400 300"{lab}><use href="#{sym}"/></svg>'

if __name__ == '__main__':
    import sys
    s = sprite()
    page = ('<html><body style="margin:0;background:#fff;font-family:sans-serif">' + s + '<div style="display:grid;grid-template-columns:repeat(3,400px);gap:8px;padding:8px">'
            + ''.join(panel_svg(f'p-{t["key"]}-{i+1}') for t in THEMES for i in range(3)) + '</div></body></html>')
    open(sys.argv[1], 'w', encoding='utf-8').write(page)
