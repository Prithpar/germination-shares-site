import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import re, sys
sys.path.insert(0,HERE)
from gnav import gnav, NAV_CSS, NAV_JS
PAD='clamp(24px, 4vw, 72px)'; INK='#152016'; MUTE='#55604E'

def build(link):
    HOME=link('home'); EXC=link('exchange'); SH=link('shares'); LG=link('ledger')
    header=gnav(link,'light','platform')
    hero=f'''<!-- Hero: search the record -->
<div class="rg-hero">
<div class="wrap">
<div class="in-1" style="font-size: 13px; color: {MUTE}"><a href="{HOME}" style="color: {MUTE}; text-decoration: none">Home</a> / Platform / The Registry</div>
<h1 class="serif in-2" style="margin: 18px 0 0; font-size: clamp(56px, 7vw, 116px); line-height: .92; letter-spacing: -.045em">The <span style="font-style: italic; color: #3F6F12">Registry.</span></h1>
<p class="serif in-3" style="margin: 18px auto 0; max-width: 760px; font-size: clamp(22px, 2vw, 30px); line-height: 1.25">Every Share of verified service, on one public record.</p>
<form class="rg-search in-4" id="rg-form" role="search"><label class="rg-in"><span aria-hidden="true">⌕</span><input id="rg-id" value="GS-2027-004812" aria-label="Search by Share ID, nonprofit or company" spellcheck="false" autocomplete="off"></label><button class="btn-lime" type="submit">Search</button></form>
<p class="rg-hint in-4">Search by Share ID, nonprofit or company.</p>
<div class="entry in-4" id="rg-rec" aria-label="Sample Registry entry">
<div class="en-row en-h"><span>SHARE ID</span><span class="c2">SERVICE</span><span>HOST</span><span class="c4">DATE</span><span class="c5">CONFIRMED BY</span><span class="c6">FUNDED BY</span><span class="st">SIZE</span></div>
<div class="en-row gh g1" aria-hidden="true"><span class="id">GS-2027-004810</span><span class="c2">After-school tutoring</span><span>West Philly Tutors</span><span class="c4">Mar 13, 2027</span><span class="c5">West Philly Tutors</span><span class="c6">Harbor &amp; Pine</span><span class="st sz">1.2</span></div><div class="en-row gh g2" aria-hidden="true"><span class="id">GS-2027-004811</span><span class="c2">Park cleanup</span><span>Street Trees Collective</span><span class="c4">Mar 14, 2027</span><span class="c5">Street Trees Collective</span><span class="c6">Delaware Valley Health</span><span class="st sz">0.8</span></div><div class="en-row cur"><span class="id">GS-2027-004812</span><span class="c2">Tenant clinic · intake</span><span>Northside Legal Aid</span><span class="c4">Mar 14, 2027</span><span class="c5">Northside Legal Aid</span><span class="c6">Keystone Mutual</span><span class="st"><span class="stamp"><b>1.4</b>SHARES</span></span></div>
<div class="en-foot"><span>VOLUNTEER <b>V-7Q4K</b> · UPLOADED MAR 14 · CONFIRMED MAR 16 · CLAIMED APR 02</span><span>SAMPLE ENTRY</span></div>
<p class="en-miss" style="margin: 0">That’s not in this sample. Try GS-2027-004812.</p>
</div>
<div class="counts rv">
<div><span class="num cu" data-to="1284">1,284</span><span>SHARES THIS QUARTER</span></div>
<div><span class="num cu" data-to="31">31</span><span>NONPROFITS</span></div>
<div><span class="num cu" data-to="18">18</span><span>COMPANIES</span></div>
<div><span class="num cu" data-to="15">15</span><span>NEIGHBORHOODS</span></div>
</div>
</div></div>'''

    # hex map of Philadelphia neighborhoods (stylized, not to scale)
    hexes=[(0,1,'Roxborough',24),(0,2,'Germantown',88),(0,3,'Olney',44),(0,4,'Northeast',20),
           (1,1,'East Falls',28),(1,2,'North Philly',164),(1,3,'Kensington',238),(1,4,'Frankford',58),
           (2,0,'West Philly',211),(2,1,'Fairmount',64),(2,2,'Center City',96),(2,3,'Fishtown',40),
           (3,0,'Southwest',52),(3,1,'Point Breeze',36),(3,2,'South Philly',121)]
    import math
    R=62; w=math.sqrt(3)*R
    def fill(v):
        if v>=150: return ('#D7DF23','#1B3A1E')
        if v>=80: return ('#8EB936','#0F2311')
        if v>=40: return ('#3F6F12','#FFFFFF')
        return ('#2D5A31','#C9D8C2')
    hs=[]
    for i,(r,c,n,v) in enumerate(hexes):
        cx=w*c+(w/2 if r%2 else 0)+w/2+4; cy=R*1.5*r+R+4
        pts=' '.join(f'{cx+R*math.cos(math.radians(60*k-30)):.1f},{cy+R*math.sin(math.radians(60*k-30)):.1f}' for k in range(6))
        f,t=fill(v); nm=n.split(' ')
        lab=(f'<text class="n" x="{cx:.1f}" y="{cy-8:.1f}" fill="{t}">{n}</text>' if len(n)<=11 else f'<text class="n" x="{cx:.1f}" y="{cy-16:.1f}" fill="{t}">{nm[0]}</text><text class="n" x="{cx:.1f}" y="{cy-3:.1f}" fill="{t}">{" ".join(nm[1:])}</text>')
        hs.append(f'<g class="hx" style="transition-delay: {i*0.05:.2f}s"><title>{n}: {v} Shares</title><polygon points="{pts}" fill="{f}"></polygon>{lab}<text class="v" x="{cx:.1f}" y="{cy+ (16 if len(n)<=11 else 18):.1f}" fill="{t}">{v}</text></g>')
    W=w*5+w/2+8; Hh=R*1.5*3+2*R+8
    hexsvg=f'<svg class="hexmap" viewBox="0 0 {W:.0f} {Hh:.0f}" role="img" aria-label="Confirmed Shares by Philadelphia neighborhood this quarter, sample data">{"".join(hs)}</svg>'
    causes=[('Legal access',352),('Food security',318),('Education',254),('Health',198),('Environment',162)]
    cz=''.join(f'<div class="cz"><b>{n}</b><span>{v}</span><span class="bar"><i style="--w: {v/352*100:.0f}%; transition-delay: {.1*i:.1f}s"></i></span></div>' for i,(n,v) in enumerate(causes))
    why=f'''<!-- Across regions -->
<section style="background: radial-gradient(60% 70% at 20% 30%, rgba(215,223,35,.1) 0%, rgba(215,223,35,0) 60%), #1B3A1E; color: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 40px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap"><h2 class="serif h2">Service, mapped <span style="font-style: italic; color: #D7DF23">across regions.</span></h2><p style="margin: 0; max-width: 380px; font-size: 18px; line-height: 1.5; color: #C9D8C2">Where confirmed Shares happened this quarter, and for which causes.</p></div>
<div class="mp">
<div class="rv d1">{hexsvg}<div class="legend"><i style="background: #2D5A31"></i>UNDER 40<i style="background: #3F6F12"></i>40+<i style="background: #8EB936"></i>80+<i style="background: #D7DF23"></i>150+ SHARES · NOT TO SCALE · SAMPLE</div><p style="margin: 10px 0 0; font-size: 13px; color: #9FB397">Shown: Philadelphia, by neighborhood.</p></div>
<div class="rv d2" style="display: flex; flex-direction: column; gap: 22px"><span class="eyebrow" style="color: #D7DF23">BY CAUSE · Q1 2027</span><div class="causes">{cz}</div></div>
</div>
</div></section>'''

    uses=[('<em>Companies</em> cite it in their reports.','CERTIFICATES · ANNUAL REPORTS'),
          ('<em>Nonprofits</em> show it to their funders.','GRANT REPORTS · BOARD UPDATES'),
          ('<em>Volunteers</em> carry it to what’s next.','APPLICATIONS · RÉSUMÉS'),
          ('<em>Anyone</em> can see where service is happening.','BY NEIGHBORHOOD · BY CAUSE')]
    ul=''.join(f'<div class="use rv d{i%3+1}"><p>{p}</p><span>{t}</span></div>' for i,(p,t) in enumerate(uses))
    usesec=f'''<!-- What it's for -->
<section style="background: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 36px">
<h2 class="serif h2 rv" style="color: {INK}">One record, <span style="font-style: italic; color: #3F6F12">used everywhere.</span></h2>
<div class="uses">{ul}</div>
</div></section>'''

    nps=[('Northside Legal Aid','Legal access · Kensington',186),('Riverside Food','Food security · West Philly',164),('West Philly Tutors','Education · West Philly',131),('Street Trees Collective','Environment · Citywide',102),('Kensington Health Outreach','Health · Kensington',88)]
    cos=[('Keystone Mutual','Insurance · 12 nonprofits',146),('Harbor & Pine','Law · 7 nonprofits',118),('Delaware Valley Health','Health system · 9 nonprofits',97),('Schuylkill Partners','Finance · 6 nonprofits',74),('Brandywine Analytics','Technology · 5 nonprofits',52)]
    def lb(data,unit,key,label):
        mx=data[0][2]
        order=[(1,'p2'),(0,'p1'),(2,'p3')]
        pod=''.join(f'<div class="pc {c}"><div class="who"><b>{data[i][0]}</b><span>{data[i][1]}</span></div><div class="blk" style="--p: {max(45,data[i][2]/mx*100):.0f}"><span class="rk">{i+1}</span><span class="sh">{data[i][2]}</span><small>{unit}</small></div></div>' for i,c in order)
        rest=''.join(f'<div class="rr"><span class="rk">{i+1}</span><span class="nm"><b>{n}</b><span>{d}</span></span><span class="sh">{v}</span></div>' for i,(n,d,v) in enumerate(data) if i>=3)
        return f'<div class="lb lb-{key}" role="tabpanel" aria-label="{label}"><div class="pod">{pod}</div><div><div class="rest">{rest}</div><div class="bd-note"><span>Ranked by confirmed Shares, never by spend</span><span>Resets each quarter. All-time totals live on every profile.</span><span>Volunteers aren’t ranked. They can show their record on a profile if they choose.</span></div></div></div>'
    board=f'''<!-- Leaderboard -->
<section id="board" style="scroll-margin-top: var(--gn-h, 65px); background: radial-gradient(60% 70% at 85% 20%, rgba(215,223,35,.12) 0%, rgba(215,223,35,0) 60%), #0F2311; color: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 32px">
<h2 class="serif h2 rv">Leading <span style="font-style: italic; color: #D7DF23">this quarter.</span></h2>
<div class="board rv d1">
<input type="radio" name="bd" id="b-n" class="tr" checked><input type="radio" name="bd" id="b-c" class="tr">
<div class="bd-bar"><div class="tabs" role="tablist"><label for="b-n" class="tb tb-n">Nonprofits</label><label for="b-c" class="tb tb-c">Companies</label></div><span class="period">Q1 2027 · PHILADELPHIA · SAMPLE</span></div>
<div class="lbs">{lb(nps,'SHARES HOSTED','n','Nonprofits by Shares hosted')}{lb(cos,'SHARES FUNDED','c','Companies by Shares funded')}</div>
</div>
</div></section>'''

    privacy=f'''<!-- Privacy -->
<section style="background: #EEF5E1; padding: clamp(80px, 7vw, 120px) {PAD}">
<div class="wrap pv">
<div class="rv" style="display: flex; flex-direction: column; gap: 14px"><h2 class="serif h2" style="color: {INK}; font-size: clamp(32px, 3vw, 48px)">Public record. <span style="font-style: italic; color: #3F6F12">Private people.</span></h2><p style="margin: 0; font-size: 17px; line-height: 1.5; color: {MUTE}">The Registry shows the service, not the person behind it.</p></div>
<div class="yes rv d1"><span class="cap">ON EVERY SHARE</span><ul><li>Share ID, size and type of service</li><li>Host and date</li><li>Who confirmed it, and who funded it</li><li>A volunteer ID, not a name</li></ul></div>
<div class="no rv d2"><span class="cap">NEVER PUBLIC</span><ul><li>A volunteer’s name, unless they choose</li><li>Contact details or exact addresses</li><li>Evidence files and sign-in sheets</li><li>Anything about the people served</li></ul></div>
</div></section>'''

    cta=f'''<!-- CTA -->
<section style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.3) 0%, rgba(215,223,35,0) 60%), #0F2311; color: #FFFFFF; text-align: center; padding: clamp(96px, 9vw, 150px) {PAD}">
<div class="rv" style="max-width: 860px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #D7DF23">OPEN TO EVERYONE</span>
<h2 class="serif h2">Get your service <span style="font-style: italic; color: #D7DF23">on the record.</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{EXC}" class="btn-lime">Explore The Exchange →</a><a href="{SH}" class="btn-line-dark">How Shares work</a></div>
</div></section>'''
    footer=f'''<!-- Footer (compact) -->
<div style="padding: 32px {PAD}; background: #0B1A0D; font-size: 14px; color: #9FB397">
<div class="wrap" style="display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap"><span>© 2026 Germination Shares. Sample data shown.</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{"".join(f'<a href="{h}" style="color: #9FB397; text-decoration: none">{t}</a>' for t,h in [('Home',HOME),('The Exchange',EXC),('Shares',SH),('Ledger',LG),('The Registry',link('registry')),('FAQ',link('faq'))])}</span></div>
</div>'''
    return f'<div class="rg-root" style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #F7F9F3; width: 100%; overflow-x: clip">\n'+'\n\n'.join([header,hero,why,usesec,board,privacy,cta,footer])+'\n</div>'

CSS=NAV_CSS+open(HERE+'/registry.css').read()
JS=open(HERE+'/shares.js').read()+'\n'+NAV_JS+'\n'+open(HERE+'/registry_extra.js').read()
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;1,8..60,400&amp;family=Inter:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">'
web_logo=re.search(r'src="(data:image/svg\+xml;base64,[^"]+)"',open(HERE+'/logo_source.html',encoding='utf-8').read()).group(1)
board_link=lambda n:{'LOGO':'/_blob/d143b2e1b188841cabae9f68adeb03a7','home':'Main.dc.html','exchange':'Exchange.dc.html','shares':'Shares.dc.html','ledger':'Ledger.dc.html','registry':'Registry.dc.html','law':'LawFirms.dc.html','health':'HealthSystems.dc.html','nonprofits':'Nonprofits.dc.html','volunteers':'Volunteers.dc.html','corp':'CorporateGiving.dc.html','spotlight':'Spotlight.dc.html','pricing':'Pricing.dc.html','about':'About.dc.html','faq':'FAQ.dc.html','demo':'Demo.dc.html','join':'Join.dc.html','top':'Main.dc.html'}[n]
web_link=lambda n:{'LOGO':web_logo,'home':'index.html','exchange':'exchange.html','shares':'shares.html','ledger':'ledger.html','registry':'registry.html','law':'law-firms.html','health':'health-systems.html','nonprofits':'nonprofits.html','volunteers':'volunteers.html','corp':'corporate-giving.html','spotlight':'spotlight.html','pricing':'pricing.html','about':'about.html','faq':'faq.html','demo':'demo.html','join':'join.html','top':'index.html'}[n]
H=int(sys.argv[1]) if len(sys.argv)>1 else 4200
board=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The Registry — Germination Shares</title>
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
{build(board_link)}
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
<title>The Registry — Germination Shares</title>
{FONTS}
<style>
{CSS}
</style>
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
{build(web_link)}
<script>
{JS}
</script>
</body>
</html>
'''
open(BOARD+'/Registry.dc.html','w',encoding='utf-8').write(board)
open(SITE+'/registry.html','w',encoding='utf-8').write(web)
print('written')
