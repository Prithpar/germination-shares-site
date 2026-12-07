import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import re
from gnav import NAV_CSS, NAV_JS
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;1,8..60,400&amp;family=Inter:wght@300;400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">'
web_logo=re.search(r'src="(data:image/svg\+xml;base64,[^"]+)"',open(HERE+'/logo_source.html',encoding='utf-8').read()).group(1)
KEYS=[('home','Main','index'),('exchange','Exchange','exchange'),('shares','Shares','shares'),('ledger','Ledger','ledger'),('registry','Registry','registry'),('law','LawFirms','law-firms'),('health','HealthSystems','health-systems'),('nonprofits','Nonprofits','nonprofits'),('volunteers','Volunteers','volunteers'),('corp','CorporateGiving','corporate-giving'),('spotlight','Spotlight','spotlight'),('pricing','Pricing','pricing'),('about','About','about'),('faq','FAQ','faq'),('demo','Demo','demo'),('join','Join','join')]
BM={k:f'{b}.dc.html' for k,b,w in KEYS}; BM.update(LOGO='/_blob/d143b2e1b188841cabae9f68adeb03a7',top='Main.dc.html')
WM={k:f'{w}.html' for k,b,w in KEYS}; WM.update(LOGO=web_logo,top='index.html')
BOARD_DIR=BOARD+'/'
def footer(link,PAD='clamp(24px, 4vw, 72px)'):
    HOME=link('home')
    items=[('Home',HOME),('The Exchange',link('exchange')),('Shares',link('shares')),('Ledger',link('ledger')),('The Registry',link('registry')),('Spotlight',link('spotlight')),('Pricing',link('pricing')),('About',link('about')),('FAQ',link('faq'))]
    return f'''<!-- Footer (compact) -->
<div style="padding: 32px {PAD}; background: #0B1A0D; font-size: 14px; color: #9FB397">
<div class="wrap" style="display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap"><span>© 2026 Germination Shares. Sample data shown.</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{"".join(f'<a href="{h}" style="color: #9FB397; text-decoration: none">{t}</a>' for t,h in items)}</span></div>
</div>'''
def write(board_name, web_name, title, build, css, extra_js, H):
    CSS=NAV_CSS+css
    JS=open(HERE+'/shares.js').read()+'\n'+NAV_JS+'\n'+extra_js
    board=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} — Germination Shares</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{CSS}
</style>
</helmet>
{build(lambda n: BM[n])}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{H}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''
    web=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Germination Shares</title>
{FONTS}
<style>
{CSS}
</style>
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
{build(lambda n: WM[n])}
<script>
{JS}
</script>
</body>
</html>
'''
    open(BOARD_DIR+board_name,'w',encoding='utf-8').write(board)
    open(SITE+'/'+web_name,'w',encoding='utf-8').write(web)
