"""Crtež kompaktnog krosovera (bočni pogled) za hero obje autoškole.

Model 'arona': ravan krov, uspravna peta vrata (Seat Arona).
Model 'troc' : krov koji se spušta prema zadnjem dijelu, kupe linija (VW T-Roc).
Nema logotipa proizvođača; samo oblik vozila i boje autoškole.
"""
import math

W, H = 600, 260
GROUND = 248
TYRE, RIM = 44, 31
FX, RX = 132, 458          # centri točkova
CY = GROUND - TYRE         # 204
VB_Y = 14                  # vidljivi dio: 14..256 (mjesto za krovnu tablu)
VB_H = 242
ARCH = 57


def arch_y(x, cx, r=ARCH):
    d = abs(x - cx)
    return CY - math.sqrt(max(r * r - d * d, 0))


def rim_svg(style='5'):
    if style == 'multi':
        sp = ''.join(f'<path d="M0 -24V-7" transform="rotate({a+o})"/>' for a in range(0, 360, 72) for o in (-9, 9))
        return (f'<circle r="27" fill="url(#cr)"/><circle r="24" fill="#3d4450"/><g stroke="#e3e7ec" stroke-width="3.6" stroke-linecap="round">{sp}</g>'
                f'<circle r="27" fill="none" stroke="#c4cad3" stroke-width="2.5"/><circle r="7.5" fill="#d9dee5"/><circle r="3.2" fill="#5b6472"/>')
    spokes = ''.join(f'<path d="M0 -21V-3" transform="rotate({a})"/>' for a in range(0, 360, 72))
    return (f'<circle r="27" fill="url(#cr)"/><g stroke="#5b6472" stroke-width="5.5" stroke-linecap="round">{spokes}</g>'
            f'<circle r="27" fill="none" stroke="#7b8494" stroke-width="2"/><circle r="6" fill="#3d4450"/>')


def symbol(model, c):
    """c: boje i natpisi škole."""
    if model == 'arona':
        roof = 'L236 54 Q240 46 252 46 L462 46 Q476 46 482 52 L512 86 Q520 96 530 102'
        tail = 'L548 112 Q560 120 560 140 L562 198'
        glass_out = 'M186 118 L238 60 Q242 55 252 55 L458 55 Q468 55 474 62 L500 112 Z'
        panes = ('M196 114 L242 63 Q245 60 252 60 L318 60 V114 Z '
                 'M330 60 H420 L426 113 H330 Z '
                 'M434 60 H456 Q463 60 467 66 L490 110 L438 112 Z')
        roofcap = 'M232 58 L238 50 Q242 44 254 44 L460 44 Q476 44 484 52 L480 58 Q472 50 460 50 L254 50 Q246 50 242 56 Z'
        rails = '<path d="M262 40 H452" stroke="#B9BEC6" stroke-width="4" stroke-linecap="round"/><path d="M270 40 v5 M444 40 v5" stroke="#B9BEC6" stroke-width="4"/>'
        cpillar = ''
    else:  # troc: kupe krov i oštriji zadnji stub
        roof = 'L236 54 Q240 46 252 46 L430 46 Q456 46 474 58 L516 92 Q524 98 534 104'
        tail = 'L550 114 Q562 122 562 142 L562 198'
        glass_out = 'M186 118 L238 60 Q242 55 252 55 L428 55 Q450 55 466 66 L506 110 Z'
        panes = ('M196 114 L242 63 Q245 60 252 60 L318 60 V114 Z '
                 'M330 60 H424 Q446 60 458 70 L490 108 L330 112 Z')
        roofcap = 'M232 58 L238 50 Q242 44 254 44 L430 44 Q458 44 478 58 L472 62 Q454 50 430 50 L254 50 Q246 50 242 56 Z'
        rails = ''
        # svijetla traka iznad prozora (luk do zadnjeg stuba)
        cpillar = '<path d="M240 58 Q244 53 252 53 L428 53 Q452 53 470 66 L512 112" fill="none" stroke="#E3E7EC" stroke-width="3.6"/>'

    body = ('M46 206 L42 172 Q40 152 56 143 Q92 130 150 121 Q160 119 172 118 L230 62 ' + roof + ' ' + tail +
            ' Q562 214 548 214 L58 214 Q44 214 44 206 Z')

    # bijela ploča na zadnjem dijelu (natpis i brojevi)
    panel = 'M324 206 L324 152 Q330 132 392 128 L552 122 Q560 128 560 142 L562 206 Z'
    a1 = f'M{FX-ARCH} 214 A{ARCH} {ARCH} 0 1 1 {FX+ARCH} 214 Z M{RX-ARCH} 214 A{ARCH} {ARCH} 0 1 1 {RX+ARCH} 214 Z'
    a2 = f'M{FX-47} 216 A47 47 0 1 1 {FX+47} 216 Z M{RX-47} 216 A47 47 0 1 1 {RX+47} 216 Z'
    wheel = lambda x: f'<g transform="translate({x} {CY})"><circle r="{TYRE}" fill="#12151a"/><circle r="{TYRE-3}" fill="none" stroke="#22262e" stroke-width="2"/><g transform="scale({RIM/27:.4f})">{rim_svg(c.get('rim','5'))}</g></g>'

    return f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><symbol id="carsym" viewBox="0 0 {W} {H}">
<defs><linearGradient id="cb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c['b1']}"/><stop offset=".55" stop-color="{c['b2']}"/><stop offset="1" stop-color="{c['b3']}"/></linearGradient>
<linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#626973"/><stop offset="1" stop-color="#14171b"/></linearGradient>
<linearGradient id="cr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f3f6"/><stop offset="1" stop-color="#9aa2ae"/></linearGradient></defs>
<ellipse cx="300" cy="{GROUND+1}" rx="272" ry="8" fill="rgba(0,0,0,.32)"/>
<path fill="url(#cb)" d="{body}" stroke="{c.get('edge','none')}" stroke-width="1.5"/>
{'' if c.get('nopanel') else f'<path fill="#FFFFFF" d="{panel}"/>'}
<path d="M44 150 L172 126 L330 122 L556 124" fill="none" stroke="{c.get('crease','rgba(255,255,255,.28)')}" stroke-width="2"/>{c.get('stripe','')}
<path d="M60 178 L170 170 M440 168 L556 164" fill="none" stroke="rgba(0,0,0,.12)" stroke-width="2"/>
<path fill="{c['roof']}" d="{roofcap}"/>{'' if c.get('norails') else rails.replace('#B9BEC6', c.get('rail','#B9BEC6'))}{c.get('sign','')}
<path fill="#0E1117" d="{glass_out}"/>
<path fill="url(#cg)" d="{panes}"/>{cpillar}
<path d="M248 62 L276 62 L226 114 L204 114Z" fill="rgba(255,255,255,.16)"/>
<path d="M190 112 q-3 -15 12 -17 h12 q5 0 5 6 v9 q0 4 -6 4 z" fill="{c.get('mirror', c['roof'])}"/>
<path d="M192 122 Q186 150 192 170 M324 118 V196 M428 116 Q436 136 428 152" stroke="rgba(0,0,0,.55)" stroke-width="2" fill="none"/>
<rect x="290" y="125" width="22" height="5" rx="2.5" fill="#1b1e24"/><rect x="398" y="124" width="22" height="5" rx="2.5" fill="#1b1e24"/>
{c.get('head', '''<path d="M54 146 L116 132 L118 141 L57 155 Z" fill="#2A2F38"/><path d="M60 148 L112 137 L113 140 L61 151 Z" fill="{c['light']}"/><path d="M60 160 L104 152" stroke="{c['light']}" stroke-width="2.5" stroke-linecap="round"/>''')}
{c.get('front', '''<path d="M44 174 Q62 170 86 172 L84 190 Q64 190 46 192 Z" fill="#20242b"/><path d="M52 181 H78" stroke="#3a3f48" stroke-width="2"/>''')}
<path d="M534 120 L560 126 Q562 130 562 138 L538 134 Z" fill="{c['tail']}"/>{c.get('details','')}
<path fill="#2A2F38" d="M44 192 L80 192 L80 214 L58 214 Q44 214 44 206 Z M186 196 H404 V214 H186 Z M516 192 H562 V204 Q562 214 548 214 H516 Z"/>
<path d="{a1}" fill="#2A2F38"/>
<path d="{a2}" fill="#0B0D10"/>
{c['texts']}
{'' if c.get('noslash') else f'<path d="M336 190 l14 -14 h9 l-14 14z M354 190 l14 -14 h9 l-14 14z" fill="{c["slash"]}"/>'}
{wheel(FX)}{wheel(RX)}</symbol></defs></svg>
'''


def car_div(label, rim='5'):
    def whl(cx):
        return (f'<i class="whl" style="left:{(cx-RIM)/W*100:.3f}%;top:{(CY-RIM-VB_Y)/VB_H*100:.3f}%;'
                f'width:{2*RIM/W*100:.3f}%;height:{2*RIM/VB_H*100:.3f}%"><svg viewBox="-27 -27 54 54" aria-hidden="true">{rim_svg(rim)}</svg></i>')
    return (f'<div class="car" id="car" role="img" aria-label="{label}"><svg class="carsvg" viewBox="0 {VB_Y} {W} {VB_H}" aria-hidden="true">'
            f'<use href="#carsym" x="0" y="0" width="{W}" height="{H}"/></svg>{whl(FX)}{whl(RX)}</div>')


F = 'font-family="Montserrat,Arial,sans-serif"'
DRIVEPRO = dict(
    b1='#FFFFFF', b2='#F3F5F9', b3='#D5DBE4', roof='#EEF1F5', rail='#1b1e24', mirror='#1b1e24', light='#EAF1FF', tail='#E0393E',
    crease='rgba(0,0,0,.09)', edge='rgba(22,37,122,.28)', nopanel=True, noslash=True, slash='#F97316',
    stripe=('<path d="M348 121 L392 121 L438 214 L394 214 Z" fill="#16257A"/>'
            '<path d="M370 121 L416 214" stroke="#FFCC00" stroke-width="4" stroke-dasharray="11 9" fill="none"/>'),
    rim='multi',
    head=('<path d="M50 141 L124 125 L112 147 L56 157 Z" fill="#20242b"/>'
          '<path d="M58 144 L116 131 L108 141 L60 150 Z" fill="#EAF1FF"/>'
          '<path d="M56 142 L122 127" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round"/>'
          '<circle cx="98" cy="139" r="3.2" fill="#cfd8e6"/><circle cx="84" cy="142" r="3.2" fill="#cfd8e6"/>'),
    front=('<path d="M44 170 Q66 165 92 168 L90 195 Q66 195 46 197 Z" fill="#1b1e24"/>'
           '<circle cx="66" cy="182" r="7" fill="#2A2F38"/><circle cx="66" cy="182" r="4.6" fill="#dfe5ee"/>'
           '<path d="M48 205 H86 L83 212 H53 Z" fill="#B8C0CB"/>'),
    details=('<path d="M122 128 Q330 118 536 118" fill="none" stroke="rgba(22,37,122,.30)" stroke-width="2"/>'
             '<path d="M124 131 Q330 121 536 121 L536 128 Q330 128 126 137 Z" fill="rgba(22,37,122,.06)"/>'
             '<path d="M196 182 Q340 176 500 160" fill="none" stroke="rgba(22,37,122,.16)" stroke-width="1.6"/>'
             '<path d="M472 59 L500 110" stroke="#C3CAD4" stroke-width="5" stroke-linecap="round"/>'
             '<path d="M474 47 Q488 47 496 55 L501 61 L494 62 Q486 54 474 52 Z" fill="#1b1e24"/>'
             '<rect x="500" y="136" width="16" height="11" rx="4" fill="none" stroke="rgba(22,37,122,.30)" stroke-width="1.4"/>'
             '<path d="M524 205 H560 L557 212 H528 Z" fill="#B8C0CB"/>'
             '<path d="M538 120 L562 125" stroke="#7a1d22" stroke-width="1.5"/>'),
    norails=True,
    sign=('<path d="M304 46 L309 28 Q310 25 314 25 H358 Q362 25 363 28 L368 46 Z" fill="#FFFFFF" stroke="#B8C2D0" stroke-width="1.5"/>'
          f'<text x="336" y="40.5" text-anchor="middle" fill="#1D4ED8" font-size="12.5" font-weight="900" letter-spacing=".8" {F}>OBUKA</text>'),
    texts=(f'<text x="198" y="158" fill="#16257A" font-size="24" font-weight="900" {F}>Drive</text>'
           f'<rect x="270" y="139" width="46" height="23" rx="2" fill="#FFCC00"/>'
           f'<text x="293" y="157.5" text-anchor="middle" fill="#16257A" font-size="20" font-weight="900" {F}>PRO</text>'
           f'<text x="200" y="177" fill="#16257A" font-size="11.5" font-weight="800" letter-spacing="2.4" {F}>AUTOŠKOLA</text>'))
LUKIC = dict(
    b1='#4A7BE6', b2='#1F50C4', b3='#143A92', roof='#1A47B0', mirror='#14171b', light='#EAF1FF', tail='#6d1a20',
    rim='multi',
    head=('<path d="M46 142 L130 125 L127 136 L50 155 Z" fill="#14171b"/>'
          '<path d="M56 145 L122 131 L120 137 L58 151 Z" fill="#dfe8f7"/>'
          '<path d="M52 144 L128 128" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/>'
          '<circle cx="104" cy="137" r="3.4" fill="#ffffff"/><circle cx="88" cy="140.5" r="3.4" fill="#ffffff"/>'),
    front=('<path d="M44 167 Q68 162 96 165 L93 197 Q68 197 46 199 Z" fill="#14171b"/>'
           '<path d="M52 172 L86 169 L85 175 L52 178 Z" fill="#EAF1FF"/>'
           '<path d="M50 184 H86 M50 190 H86" stroke="#2e333c" stroke-width="2"/>'
           '<path d="M48 205 H92 L88 212 H52 Z" fill="#B8C0CB"/>'),
    details=('<path d="M130 129 Q330 118 538 116" fill="none" stroke="rgba(255,255,255,.38)" stroke-width="2"/>'
             '<path d="M132 132 Q330 121 538 119 L538 127 Q330 128 134 139 Z" fill="rgba(0,0,0,.08)"/>'
             '<path d="M74 152 Q132 138 192 150 M404 150 Q460 136 520 148" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="2"/>'
             '<path d="M440 44 Q464 45 478 55 L484 62 L477 63 Q465 51 440 49 Z" fill="#14171b"/>'
             '<path d="M528 110 L561 118 Q564 124 563 134 L532 127 Z" fill="#6d1a20"/>'
             '<path d="M534 114 L560 120" stroke="#ff4d4f" stroke-width="2.5" stroke-linecap="round"/>'
             '<path d="M540 192 H558 V197 H540 Z" fill="#c0262d"/>'
             '<path d="M528 205 H560 L557 212 H532 Z" fill="#B8C0CB"/>'
             '<path d="M193 99 H214" stroke="#F59E0B" stroke-width="2" stroke-linecap="round"/>'),
    nopanel=True, noslash=True, slash='#1F1F1F',
    stripe=('<path d="M562 128 Q488 130 430 156 Q382 178 336 210 L392 210 Q470 182 562 180 Z" fill="#FFCC00"/>'
            '<path d="M560 154 Q478 158 424 182 Q392 196 366 210" fill="none" stroke="#1F50C4" stroke-width="4" stroke-dasharray="10 8"/>'),
    texts=(f'<text x="200" y="158" fill="#FFCC00" stroke="#0E1A3A" stroke-width="1.2" paint-order="stroke" font-size="30" font-weight="900" font-style="italic" {F}>LUKIĆ</text>'
           f'<text x="204" y="174" fill="#FFFFFF" font-size="11.5" font-weight="800" letter-spacing="2.4" {F}>AUTOŠKOLA</text>'
           f'<text x="204" y="187" fill="#FFFFFF" font-size="8.5" font-weight="600" {F}>Tina Ujevića 8, Brčko</text>'
           f'<text x="336" y="146" fill="#FFCC00" font-size="13" font-weight="900" font-style="italic" {F}>065 537 043</text>'
           f'<text x="336" y="161" fill="#FFCC00" font-size="13" font-weight="900" font-style="italic" {F}>065 803 456</text>'))

if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/carprev.html'
    html = ['<html><body style="margin:0;background:#f4f6fb">']
    for m, c in [('arona', DRIVEPRO), ('troc', LUKIC)]:
        html.append(symbol(m, c).replace('id="carsym"', f'id="s_{m}"').replace('id="cb"', f'id="cb_{m}"').replace('url(#cb)', f'url(#cb_{m})'))
        html.append(f'<div style="position:relative;width:900px;margin:20px"><svg viewBox="0 {VB_Y} {W} {VB_H}" style="width:900px;display:block"><use href="#s_{m}" width="{W}" height="{H}"/></svg></div>')
    html.append('</body></html>')
    open(out, 'w').write(''.join(html))
    print(out)
