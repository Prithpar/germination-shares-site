import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import re, sys
sys.path.insert(0,HERE)
from gnav import gnav, NAV_CSS, NAV_JS
PAD='clamp(24px, 4vw, 72px)'; INK='#152016'; MUTE='#55604E'

def build(link):
    HOME=link('home'); EXC=link('exchange')
    hero=f'''<!-- Hero: the equation -->
<div class="pr-hero">
<div class="wrap">
<div class="in-1" style="font-size: 13px; color: {MUTE}"><a href="{HOME}" style="color: {MUTE}; text-decoration: none">Home</a> / Pricing</div>
<h1 class="serif in-2" style="margin-top: 16px">Simple <i>pricing.</i></h1>
<p class="sub in-3">A membership for the platform. Funding for the service, in any amount. Billed only as nonprofits confirm the work.</p>
<div class="eq in-4">
<div class="eqc"><span class="k">MEMBERSHIP</span><b>From $15,000<small>/ year</small></b><span>The platform, your dashboard, the member report and invitations to the annual gala.</span></div>
<span class="eq-op" aria-hidden="true">+</span>
<div class="eqc mid"><span class="k">FUNDING</span><b>$150<small>/ Share</small></b><span>Any amount from $7,500 a year. Each confirmed Share sends a grant to the nonprofit that hosted it.</span></div>
<span class="eq-op" aria-hidden="true">+</span>
<div class="eqc"><span class="k">ADD-ONS · OPTIONAL</span><b>Priced by event</b><span>Select events, gala tables and a hosted service day for your employees.</span></div>
</div>
<p class="free-line in-4"><b>Volunteers and nonprofits never pay.</b> The public edition of The Canopy Report is free for everyone.</p>
</div></div>'''
    calc=f'''<!-- Funding calculator -->
<section class="calc-sec" id="calculator" style="scroll-margin-top: var(--gn-h, 65px)">
<div class="wrap calc-g">
<div class="rv">
<span class="eyebrow" style="color: #D7DF23">FUNDING CALCULATOR</span>
<h2 class="serif h2" style="margin-top: 14px">See what your budget <span>funds.</span></h2>
<p class="lede">Enter an annual amount. We’ll show about how many Shares it funds, how many nonprofits it reaches and how long it should take to fill at current capacity.</p>
<p class="lede" style="font-size: 15px; color: #9FB397">Commitments of $50,000 or more open in four quarterly tranches, so each quarter is matched to service that’s actually planned.</p>
</div>
<div class="calc rv d1" aria-label="Funding calculator">
<div class="c-top"><label for="c-amt">ANNUAL FUNDING</label><span class="c-amt">$<input id="c-amt" inputmode="numeric" value="100,000" aria-label="Annual funding in dollars"></span></div>
<input id="c-rng" class="c-range" type="range" min="7500" max="1000000" step="2500" value="100000" aria-label="Annual funding slider">
<div class="c-ticks"><span>$7.5K MINIMUM</span><span>$1M</span></div>
<div class="c-out"><div><b id="o-sh">666</b><span>SHARES, ABOUT</span></div><div><b id="o-np">27</b><span>NONPROFITS, ABOUT</span></div><div><b id="o-fill">2–3 qtrs</b><span>ESTIMATED TO FILL</span></div></div>
<div class="c-q"><span class="k"><span>HOW IT OPENS</span><span id="o-tr">OPENS IN 4 QUARTERLY TRANCHES</span></span><div class="qbar"><div class="on"><span>Q1</span><b>$25,000</b></div><div class="on"><span>Q2</span><b>$25,000</b></div><div class="on"><span>Q3</span><b>$25,000</b></div><div class="on"><span>Q4</span><b>$25,000</b></div></div></div>
<p class="c-note">Estimates based on current portfolios. Fill times vary by cause and region. You’re billed only for Shares nonprofits confirm.</p>
</div>
</div></section>'''
    steps=[('01','Commit an amount','Any amount from $7,500 a year, across the causes and regions you choose.'),
           ('02','Open by quarter','Large commitments open in quarterly tranches, matched to service nonprofits have planned.'),
           ('03','Billed as confirmed','You pay only when a nonprofit confirms the service. Each Share sends it a grant.'),
           ('04','Roll over or refund','Anything unfilled at year-end rolls over or is refunded, as your contract sets.')]
    f4=''.join(f'<div class="f4"><span class="n">{n}</span><h3>{h}</h3><p>{p}</p></div>' for n,h,p in steps)
    how=f'''<!-- How funding works -->
<section class="how">
<div class="wrap">
<h2 class="serif h2 rv" style="color: {INK}">How funding <span style="font-style: italic; color: #3F6F12">works.</span></h2>
<div class="flow4 rv d1">{f4}</div>
<div class="slow rv"><span class="k">IF A PORTFOLIO RUNS SLOW</span><ol><li>We show the estimated fill time before you commit, and update it every month.</li><li>Within the cause and region you chose, other vetted nonprofits fill the gap.</li><li>If needed, you can adopt a limited number of Shares already confirmed this year or last. Adoption is capped for each partner and reported on its own line.</li></ol></div>
</div></section>'''
    plans=f'''<!-- What's included -->
<section class="plans">
<div class="wrap">
<h2 class="serif h2 rv" style="color: {INK}">What’s <span style="font-style: italic; color: #3F6F12">included.</span></h2>
<div class="pl3">
<div class="pc rv"><span class="k">FREE</span><b>$0</b><span class="who">Volunteers and nonprofits</span><ul><li>Log service and get it confirmed</li><li>Host, confirm and receive grants</li><li>Ledger’s basic assistant</li><li>The public edition of The Canopy Report</li></ul></div>
<div class="pc dark rv d1"><span class="k">MEMBERSHIP</span><b>From $15,000<small> / year</small></b><span class="who">Companies</span><ul><li>Partner Console</li><li>Impact Data, with Ledger</li><li>Certificates &amp; Partner Profile</li><li>Workforce Service</li><li>The member edition of The Canopy Report</li><li>Invitations to the annual gala</li></ul></div>
<div class="pc rv d2"><span class="k">ADD-ONS</span><b>Priced by event</b><span class="who">Member companies</span><ul><li>Access to select events throughout the year</li><li>Reserved gala tables and sponsorship</li><li>A Canopy briefing for your leadership team</li><li>A hosted service day for your employees</li></ul></div>
</div>
</div></section>'''
    qa=[('Is this paying for volunteering?','No. Volunteers are never paid. Each funded Share sends a grant to the nonprofit that hosted the service, to spend on what it takes to run it.'),
        ('Why one price for every Share?','A Share is a standard unit, sized by what the work took. One price keeps every Share comparable and keeps each nonprofit’s grant whole.'),
        ('What if my commitment doesn’t fill in time?','You’re billed only for confirmed Shares, so unfilled dollars are never spent. They roll over or are refunded, as your contract sets.'),
        ('Can we start smaller?','Funding starts at $7,500 a year. Membership is required to fund.'),
        ('How are payments recorded for tax purposes?','It depends on how your company gives. We’ll walk your finance team through it before you commit.')]
    qas=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in qa)
    faq=f'''<!-- Questions -->
<section class="pfaq">
<div class="wrap"><h2 class="serif h2 rv" style="color: {INK}; font-size: clamp(34px, 3.4vw, 54px)">Questions.</h2><div class="qa rv d1">{qas}</div></div>
</section>'''
    cta=f'''<!-- CTA -->
<section style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.3) 0%, rgba(215,223,35,0) 60%), #0F2311; color: #FFFFFF; text-align: center; padding: clamp(88px, 8vw, 130px) {PAD}">
<div class="rv" style="max-width: 860px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #D7DF23">PRICING</span>
<h2 class="serif h2">Plan your commitment <span style="font-style: italic; color: #D7DF23">with us.</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("demo")}" class="btn-lime">Book a demo</a><a href="{EXC}" class="btn-line-dark">See The Exchange →</a></div>
</div></section>'''
    items=[('Home',HOME),('The Exchange',EXC),('Shares',link('shares')),('Ledger',link('ledger')),('The Registry',link('registry')),('Spotlight',link('spotlight')),('Pricing',link('pricing')),('FAQ',link('faq'))]
    footer=f'''<!-- Footer (compact) -->
<div style="padding: 32px {PAD}; background: #0B1A0D; font-size: 14px; color: #9FB397">
<div class="wrap" style="display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap"><span>© 2026 Germination Shares. Sample data shown.</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{"".join(f'<a href="{h}" style="color: #9FB397; text-decoration: none">{t}</a>' for t,h in items)}</span></div>
</div>'''
    return f'<div class="pr-root" style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #F7F9F3; width: 100%; overflow-x: clip">\n'+'\n\n'.join([gnav(link,'light','pricing'),hero,calc,how,plans,faq,cta,footer])+'\n</div>'

CSS=NAV_CSS+open(HERE+'/pricing.css').read()
JS=open(HERE+'/shares.js').read()+'\n'+NAV_JS+'\n'+open(HERE+'/pricing_extra.js').read()
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;1,8..60,400&amp;family=Inter:wght@300;400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">'
web_logo=re.search(r'src="(data:image/svg\+xml;base64,[^"]+)"',open(HERE+'/logo_source.html',encoding='utf-8').read()).group(1)
BM={'LOGO':'/_blob/d143b2e1b188841cabae9f68adeb03a7','home':'Main.dc.html','exchange':'Exchange.dc.html','shares':'Shares.dc.html','ledger':'Ledger.dc.html','registry':'Registry.dc.html','law':'LawFirms.dc.html','health':'HealthSystems.dc.html','nonprofits':'Nonprofits.dc.html','volunteers':'Volunteers.dc.html','corp':'CorporateGiving.dc.html','spotlight':'Spotlight.dc.html','pricing':'Pricing.dc.html','about':'About.dc.html','faq':'FAQ.dc.html','demo':'Demo.dc.html','join':'Join.dc.html','top':'Main.dc.html'}
WM={'LOGO':web_logo,'home':'index.html','exchange':'exchange.html','shares':'shares.html','ledger':'ledger.html','registry':'registry.html','law':'law-firms.html','health':'health-systems.html','nonprofits':'nonprofits.html','volunteers':'volunteers.html','corp':'corporate-giving.html','spotlight':'spotlight.html','pricing':'pricing.html','about':'about.html','faq':'faq.html','demo':'demo.html','join':'join.html','top':'index.html'}
H=int(sys.argv[1]) if len(sys.argv)>1 else 4200
board=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Pricing — Germination Shares</title>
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
<title>Pricing — Germination Shares</title>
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
open(BOARD+'/Pricing.dc.html','w',encoding='utf-8').write(board)
open(SITE+'/pricing.html','w',encoding='utf-8').write(web)
print('written')
