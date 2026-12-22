"""Slika za dijeljenje zajedničke stranice: ravna, bez sjaja i zaobljenja, u stilu sajta."""
import sys
sys.path.insert(0, '/home/claude/repo/izvor')
import auti as A
from playwright.sync_api import sync_playwright


def sym(sfx, model, c):
    s = A.symbol(model, c)
    for a in ('carsym', 'cb', 'cg', 'cr'):
        s = s.replace(f'id="{a}"', f'id="{a}_{sfx}"').replace(f'url(#{a})', f'url(#{a}_{sfx})')
    return s


def car(sfx, flip=False):
    tr = ' style="transform:scaleX(-1)"' if flip else ''
    return f'<svg class="car" viewBox="0 {A.VB_Y} {A.W} {A.VB_H}"{tr}><use href="#carsym_{sfx}" width="{A.W}" height="{A.H}"/></svg>'


LOGO = ('<svg width="58" height="81" viewBox="19 2 83 116"><g transform="translate(2 0)">'
        '<path d="M30 59V15H60A22 22 0 0 1 60 59Z" fill="none" stroke="#1F2329" stroke-width="18"/>'
        '<path d="M30 59H64A23 23 0 0 1 64 105H30Z" fill="none" stroke="#C2410C" stroke-width="18"/>'
        '<path d="M30 59V15H60A22 22 0 0 1 60 59" fill="none" stroke="#fff" stroke-width="2.4" stroke-dasharray="5 5"/>'
        '<path d="M30 59H64A23 23 0 0 1 64 105H30Z" fill="none" stroke="#fff" stroke-width="2.4" stroke-dasharray="5 5"/></g></svg>')

kat = ''.join(f'<span>{k}</span>' for k in ['A', 'B', 'C1', 'C', 'CE', 'D'])
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#F4F1EC;font-family:Inter,sans-serif;color:#1F2329;position:relative;overflow:hidden}}
.top{{position:absolute;left:0;right:0;top:0;height:10px;background:#1F2329}}
.top i{{position:absolute;left:0;top:0;bottom:0;width:50%;background:#C2410C}}
.mid{{position:absolute;left:285px;width:630px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-bottom:16px}}
h1{{font-family:"Inter Display",Inter,sans-serif;font-weight:800;font-size:96px;line-height:.98;letter-spacing:-3px;margin-top:22px}}
h1 em{{font-style:normal;color:#C2410C;display:block}}
.k{{display:flex;gap:8px;margin-top:30px}}
.k span{{width:58px;height:48px;border:2px solid #1F2329;display:grid;place-items:center;font-weight:800;font-size:20px;background:#fff}}
.s{{margin-top:26px;font-size:24px;font-weight:600;color:#3A3F47}}
.s b{{color:#1F2329}}
.u{{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-size:20px;font-weight:600;color:#5B616B;letter-spacing:.02em}}
.car{{position:absolute;width:400px;height:auto;bottom:80px}}
.l{{left:-34px}} .r{{right:-34px}}
.line{{position:absolute;left:0;right:0;bottom:84px;border-top:2px solid #D9D4CC}}
</style></head><body>
{sym('lk','troc',A.LUKIC)}{sym('dp','arona',A.DRIVEPRO)}
<div class="top"><i></i></div>
<div class="line"></div>
{car('lk').replace('class="car"','class="car l"')}
{car('dp').replace('class="car"','class="car r"')}
<div class="mid">
{LOGO}
<h1>Autoškole<em>Brčko</em></h1>
<div class="k">{kat}</div>
<p class="s"><b>Autoškola Lukić</b> i <b>Autoškola DrivePro</b></p>
</div>
<div class="u">autoskolebrcko.com</div>
</body></html>'''
open('/home/claude/og.html', 'w', encoding='utf-8').write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    p = b.new_page(viewport={'width': 1200, 'height': 630})
    p.goto('file:///home/claude/og.html'); p.wait_for_timeout(500)
    p.screenshot(path='/home/claude/og-novi.jpg', type='jpeg', quality=90)
    b.close()
print('ok')
