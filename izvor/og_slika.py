"""Slika za dijeljenje zajedničke stranice: ravna, s logotipima obje škole."""
from playwright.sync_api import sync_playwright

DP = open('dplogo.svg', encoding='utf-8').read().replace('class="dpsvg"', 'class="dplogo"')

LOGO = ('<svg width="96" height="134" viewBox="19 2 83 116"><g transform="translate(2 0)">'
        '<path d="M30 59V15H60A22 22 0 0 1 60 59Z" fill="none" stroke="#1F2329" stroke-width="18"/>'
        '<path d="M30 59H64A23 23 0 0 1 64 105H30Z" fill="none" stroke="#C2410C" stroke-width="18"/>'
        '<path d="M30 59V15H60A22 22 0 0 1 60 59" fill="none" stroke="#fff" stroke-width="2.4" stroke-dasharray="5 5"/>'
        '<path d="M30 59H64A23 23 0 0 1 64 105H30Z" fill="none" stroke="#fff" stroke-width="2.4" stroke-dasharray="5 5"/></g></svg>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#F4F1EC;font-family:Inter,sans-serif;color:#1F2329;position:relative;overflow:hidden}}
.top{{position:absolute;left:0;right:0;top:0;height:10px;background:#1F2329}}
.top i{{position:absolute;left:0;top:0;bottom:0;width:50%;background:#C2410C}}
.mid{{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-bottom:6px}}
.hd{{display:flex;align-items:center;gap:22px}}
h1{{font-family:"Inter Display",Inter,sans-serif;font-weight:800;font-size:104px;line-height:.95;letter-spacing:-3.5px;text-align:left}}
h1 em{{font-style:normal;color:#C2410C}}
.lg{{display:flex;gap:14px;margin-top:40px}}
.box{{width:306px;height:150px;background:#fff;border:1px solid #D9D4CC;display:flex;align-items:center;justify-content:center}}
.lk{{display:flex;align-items:center;gap:14px}}
.lk i{{width:80px;height:80px;background:#FFCC00;color:#1A1A1A;display:grid;place-items:center;font:900 46px Montserrat,sans-serif;font-style:normal;border-radius:4px}}
.lk span{{font:900 42px/1 Montserrat,sans-serif;color:#1A1A1A;letter-spacing:-.5px;text-align:left}}
.lk small{{display:block;font:700 16px Montserrat,sans-serif;letter-spacing:2px;color:#6B5F5F;margin-bottom:5px}}
.dplogo{{width:270px;height:auto}}
.u{{margin-top:30px;font-size:24px;font-weight:600;color:#5B616B;letter-spacing:.02em}}
</style></head><body>
<div class="top"><i></i></div>
<div class="mid">
<div class="hd">{LOGO}<h1>Autoškole<br><em>Brčko</em></h1></div>
<div class="lg">
<div class="box"><div class="lk"><i>L</i><span><small>AUTOŠKOLA</small>Lukić</span></div></div>
<div class="box">{DP}</div>
</div>
<div class="u">autoskolebrcko.com</div>
</div>
</body></html>'''
open('/home/claude/og.html', 'w', encoding='utf-8').write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    p = b.new_page(viewport={'width': 1200, 'height': 630})
    p.goto('file:///home/claude/og.html'); p.wait_for_timeout(500)
    p.screenshot(path='/home/claude/og-novi.jpg', type='jpeg', quality=90)
    b.close()
print('ok')
