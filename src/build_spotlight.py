import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import re, sys
sys.path.insert(0,HERE)
from gnav import gnav, NAV_CSS, NAV_JS
PAD='clamp(24px, 4vw, 72px)'

def build(link):
    HOME=link('home'); EXC=link('exchange'); RG=link('registry')
    IMG1=link('IMG1'); IMG2=link('IMG2')
    mast=f'''<!-- Edition front page -->
<div class="ed-hero" id="front">
<div class="wrap">
<div class="ed-head">
<div><h1 class="ed-title in-2">Spotlight<i>.</i></h1><p class="ed-strap in-3">The people, nonprofits and companies behind Philadelphia’s service, each quarter.</p></div>
<div class="ed-meta in-3"><span class="ed-pill"><i></i>Q1 2027 EDITION</span><span class="ed-past"><span>Q4 2026</span><span>Q3 2026</span><span>Archive</span></span></div>
</div>
<nav class="ed-tabs in-3" aria-label="Spotlight sections"><a href="#front">Front page</a><a href="#report">The Canopy Report</a><a href="#gala">The annual gala</a></nav>
'''
    cos=[('Keystone Mutual',146),('Harbor &amp; Pine',118),('Delaware Valley Health',97),('Schuylkill Partners',74),('Brandywine Analytics',52)]
    rk=''.join(f'<div class="rk-r"><span class="n">{i+1}</span><span class="nm">{n}<span class="bar"><i style="--w: {v/146*100:.0f}%; transition-delay: {.1*i:.1f}s"></i></span></span><span class="v">{v}</span></div>' for i,(n,v) in enumerate(cos))
    spark=''.join(f'<i style="--h: {h}%; transition-delay: {.05*i:.2f}s"></i>' for i,h in enumerate([30,38,35,46,52,49,61,58,70,74,83,100]))
    latest=[('Report','The Canopy Report, Q1 2027: legal access leads','APR 10 · 2 MIN READ'),('Nonprofits','Three new hosts joined in Kensington','APR 8 · 2 MIN READ'),('The gala','Nominations open for this year’s honorees','APR 5 · 1 MIN READ'),('Members','Two health systems joined The Exchange','APR 2 · 2 MIN READ')]
    lt=''.join(f'<a href="#front" class="lt"><span class="tag">{t}</span><b>{h}</b><span class="meta">{m}</span></a>' for t,h,m in latest)
    cards=[('i1','PROFILE','41','Shares funded','Nonprofits','Riverside Food turned one drive into 41 funded Shares','Thirty-eight volunteers, one roster, confirmed in a single step.','APR 1 · 3 MIN READ'),
           ('i2','TEAMS','400','hours','Civic Cup','A West Philadelphia student team reached 400 hours','Tutoring and park cleanups, recognized at the team level.','MAR 28 · 3 MIN READ'),
           ('i3','MEMBERS','6','tenant clinics','Companies','Keystone Mutual’s legal team staffed six tenant clinics','The company’s first full quarter on The Exchange.','MAR 21 · 4 MIN READ')]
    c3=''.join(f'<a href="#front" class="c3 rv d{i+1}"><span class="im {cl}"><span>{k}</span><b>{n}<small style="font-size: 15px; font-weight: 500; letter-spacing: 0; margin-left: 8px">{u}</small></b></span><span class="tag">{tg}</span><h4>{h}</h4><p>{p}</p><span class="meta">{m}</span></a>' for i,(cl,k,n,u,tg,h,p,m) in enumerate(cards))
    front=f'''<div class="top2">
<a href="#report" class="lead2 in-4"><span class="ph" style="background-image: url('{IMG1}')" role="img" aria-label="Draft Day Gala, The Germination Project"></span><span class="tag">Cover story · Legal access</span><h2>Legal aid led the city’s first quarter. These are the people behind it.</h2><p>Northside Legal Aid hosted 186 Shares of tenant and record-clearing work. Three member companies funded most of it.</p><span class="meta">BY THE SPOTLIGHT DESK · APR 3, 2027 · 5 MIN READ</span></a>
<div class="side2 in-4"><div class="latest"><h3>LATEST</h3>{lt}</div>
<div class="qs rv"><span class="tk2">THIS QUARTER</span><span class="big num cu" data-to="1284">1,284</span><span class="sub">Shares across 31 nonprofits and 18 member companies</span><div class="spark" aria-hidden="true">{spark}</div></div></div>
</div>
<div class="sec-h rv"><h3>ACROSS THE NETWORK</h3><a href="#front">All stories →</a></div>
<div class="cards3">{c3}</div>
<div class="row3" id="lists">
<div class="tile t-list rv"><span class="tk2">THE LIST · Q1 2027</span><h3>Top companies by Shares funded</h3><div class="rk">{rk}</div><a href="{RG}" class="more">Full rankings on the Registry →</a></div>
<a href="#gala" class="tile t-gala rv d1"><div><span class="tk2">THE ANNUAL GALA · PHILADELPHIA</span><h3>One night to recognize the city’s community changemakers.</h3><p>Every member company is invited.</p></div><div class="stub"><span class="a">ADMIT · MEMBER</span><b>Germination Gala</b><span>Philadelphia · 2027</span></div></a>
</div>
</div></div>'''
    stories=''

    bars=''.join(f'<i style="--h: {h}%"></i>' for h in [44,58,51,70,64,82,76,95])
    report=f'''<!-- The Canopy Report -->
<section class="rep" id="report" style="scroll-margin-top: var(--gn-h, 65px)">
<div class="wrap rep-g">
<div class="cover rv" aria-label="Cover of The Canopy Report, Q1 2027 (sample)"><span class="cv-k"><span>Q1 2027</span><span>PHILADELPHIA</span></span><div class="cv-bars">{bars}</div><span class="cv-t">The Canopy <i>Report.</i></span><span class="cv-s">Corporate and community impact, measured in confirmed Shares.</span><span class="cv-f" style="margin-top: 22px"><span>GERMINATION SHARES</span><span>NO. 01</span></span></div>
<div class="rv d1">
<span class="eyebrow" style="color: #D7DF23">PUBLISHED EVERY QUARTER</span>
<h2 class="serif" style="margin-top: 14px">The Canopy Report. <span>The standard read on civic impact.</span></h2>
<p class="rep-lede">One report each quarter, built entirely from confirmed Shares. Companies use it to benchmark. Nonprofits and volunteers use it to see their work in context.</p>
<ol class="chap"><li><b>01</b>The quarter in numbers</li><li><b>02</b>Company rankings and sector benchmarks</li><li><b>03</b>Causes and neighborhoods</li><li><b>04</b>The nonprofit and volunteer edition</li></ol>
<div class="eds"><div class="ed"><span class="ek">PUBLIC EDITION · FREE</span><h4>For everyone</h4><p>Headline numbers, the quarter’s lists, cause trends and the nonprofit and volunteer edition.</p></div><div class="ed mem"><span class="ek">MEMBER EDITION · INCLUDED IN MEMBERSHIP</span><h4>For member companies</h4><p>Your results against your sector, full data tables and downloads, and a briefing with the report team each quarter.</p></div></div>
</div>
</div></section>'''

    events=f'''<!-- The annual gala -->
<section class="gl2" id="gala" style="scroll-margin-top: var(--gn-h, 65px)">
<div class="wrap gl2-g">
<div class="gl2-img rv" style="background-image: url('{IMG2}')"><div class="stub"><span class="a">ADMIT · MEMBER</span><b>Germination Gala</b><span>Philadelphia · 2027</span></div></div>
<div class="rv d1">
<span class="eyebrow" style="color: #FFD978">THE ANNUAL GALA</span>
<h2 class="serif" style="margin-top: 14px">One night a year, <em>the whole network in one room.</em></h2>
<p class="lede">Each year in Philadelphia, volunteers, nonprofits and member companies come together to recognize the community changemakers behind the year’s work. Every member company receives standard invitations.</p>
<ul class="gi"><li><b>WHO’S HONORED</b>Community changemakers: volunteers, teams, nonprofits and companies</li><li><b>MEMBERS</b>Standard invitations included with membership</li><li><b>TABLES</b>Reserved tables and sponsorships, sold separately</li></ul>
<p class="note">Buying a table or sponsorship never changes who is honored. Date and venue to be announced.</p>
</div>
</div></section>'''
    tiers=[('FREE TO READ','Everyone','No account needed',['The Spotlight front page and stories','The public edition of The Canopy Report','Quarterly lists of companies and nonprofits','Nonprofit and volunteer profiles, shared with their OK','Event announcements']),
           ('MEMBERS','Member companies','Included in Exchange membership',['The member edition of The Canopy Report','Your sector benchmarks and data downloads','A quarterly briefing with the report team','Your Partner Profile on Spotlight','Standard invitations to the annual gala']),
           ('ADD-ONS','Member companies','Priced by event',['Access to select events throughout the year','Reserved gala tables and sponsorship','A Canopy briefing for your leadership team','A hosted service day for your employees'])]
    t3=''.join(f'<div class="ac{" mem" if k=="MEMBERS" else ""}"><span class="tk">{k}</span><h3>{h}</h3><span class="pr">{p}</span><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul></div>' for k,h,p,l in tiers)
    access=f'''<!-- What's free and what's for members -->
<section class="acc" id="access" style="scroll-margin-top: var(--gn-h, 65px)">
<div class="wrap">
<h2 class="rv serif" style="font-weight: 400">What’s free, and what’s for members.</h2>
<div class="acc2 rv d1">{t3}</div>
<div class="never2 rv"><b>NEVER FOR SALE</b><span>A place in a story · a rank on a list · an honoree slot · coverage by our media partners</span></div>
</div></section>'''

    cta=f'''<!-- CTA -->
<section style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.3) 0%, rgba(215,223,35,0) 60%), #0F2311; color: #FFFFFF; text-align: center; padding: clamp(88px, 8vw, 130px) {PAD}">
<div class="rv" style="max-width: 880px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #D7DF23">THE CANOPY REPORT · Q1 2027</span>
<h2 class="serif" style="margin: 0; font-size: clamp(38px, 4.4vw, 66px); line-height: 1; letter-spacing: -.03em">Get the next report <span style="font-style: italic; color: #D7DF23">first.</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("join")}" class="btn-lime">Get the public edition</a><a href="{EXC}" class="btn-line-dark">Become a member →</a></div>
</div></section>'''
    items=[('Home',HOME),('The Exchange',EXC),('Shares',link('shares')),('Ledger',link('ledger')),('The Registry',RG),('Spotlight',link('spotlight')),('FAQ',link('faq'))]
    footer=f'''<!-- Footer (compact) -->
<div style="padding: 32px {PAD}; background: #0B1A0D; font-size: 14px; color: #9FB397">
<div class="wrap" style="display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap"><span>© 2026 Germination Shares. Sample data shown.</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{"".join(f'<a href="{h}" style="color: #9FB397; text-decoration: none">{t}</a>' for t,h in items)}</span></div>
</div>'''
    return f'<div class="sp-root" style="font-family: Inter, system-ui, sans-serif; color: #152016; background: #FBFCF7; width: 100%; overflow-x: clip">\n'+'\n\n'.join([gnav(link,'light','spotlight'),mast+front+stories,report,events,access,cta,footer])+'\n</div>'

CSS=NAV_CSS+open(HERE+'/spotlight.css').read()
JS=open(HERE+'/shares.js').read()+'\n'+NAV_JS
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&amp;family=Inter:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">'
web_logo=re.search(r'src="(data:image/svg\+xml;base64,[^"]+)"',open(HERE+'/logo_source.html',encoding='utf-8').read()).group(1)
BM={'LOGO':'/_blob/d143b2e1b188841cabae9f68adeb03a7','IMG1':'/_blob/01ac791f3f870e6c60ca5e5dd6305fab','IMG2':'/_blob/10e49c5a10af72ceb67dfb4889321705','home':'Main.dc.html','exchange':'Exchange.dc.html','shares':'Shares.dc.html','ledger':'Ledger.dc.html','registry':'Registry.dc.html','law':'LawFirms.dc.html','health':'HealthSystems.dc.html','nonprofits':'Nonprofits.dc.html','volunteers':'Volunteers.dc.html','corp':'CorporateGiving.dc.html','spotlight':'Spotlight.dc.html','pricing':'Pricing.dc.html','about':'About.dc.html','faq':'FAQ.dc.html','demo':'Demo.dc.html','join':'Join.dc.html','top':'Main.dc.html'}
WM={'LOGO':web_logo,'IMG1':'images/gala-ballroom.jpg','IMG2':'images/gala-union-league.jpg','home':'index.html','exchange':'exchange.html','shares':'shares.html','ledger':'ledger.html','registry':'registry.html','law':'law-firms.html','health':'health-systems.html','nonprofits':'nonprofits.html','volunteers':'volunteers.html','corp':'corporate-giving.html','spotlight':'spotlight.html','pricing':'pricing.html','about':'about.html','faq':'faq.html','demo':'demo.html','join':'join.html','top':'index.html'}
H=int(sys.argv[1]) if len(sys.argv)>1 else 4600
board=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Spotlight — Germination Shares</title>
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
<title>Spotlight — Germination Shares</title>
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
open(BOARD+'/Spotlight.dc.html','w',encoding='utf-8').write(board)
open(SITE+'/spotlight.html','w',encoding='utf-8').write(web)
print('written')
