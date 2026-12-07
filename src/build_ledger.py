import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import re, sys
sys.path.insert(0,HERE)
from gnav import gnav, NAV_CSS, NAV_JS
PAD='clamp(24px, 4vw, 72px)'; INK='#152016'; MUTE='#55604E'

def build(link):
    HOME=link('home'); EXC=link('exchange'); SH=link('shares')
    header=gnav(link,'dark','platform')
    CANS=open(HERE+'/cans_svg.html').read()
    hero=f'''<!-- Hero: Ledger reads an upload -->
<div class="lg-hero">
<div class="wrap lg-grid">
<div style="display: flex; flex-direction: column; gap: 22px">
<div class="in-1" style="font-size: 13px; color: #9FB397"><a href="{HOME}" style="color: #9FB397; text-decoration: none">Home</a> / Platform / Ledger</div>
<h1 class="serif in-2" style="margin: 0; font-size: clamp(52px, 6.2vw, 100px); line-height: .95; letter-spacing: -.04em">Ledger <span style="color: #D7DF23">by Germination.</span></h1>
<p class="serif in-3" style="margin: 0; font-size: clamp(22px, 2vw, 30px); line-height: 1.25; color: #FFFFFF">The AI agent that helps volunteers, nonprofits and companies get service on the record and put it to use.</p>
<p class="in-3" style="margin: 0; font-size: 17px; line-height: 1.5; color: #B9CBB1">Ask it anything. It checks every claim along the way.</p>
<div class="in-4" style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 6px"><a href="#ask" class="btn-lime">Ask Ledger ↓</a><a href="#different" class="btn-line-dark">What makes it different →</a></div>
</div>
<div class="desk" aria-label="Sample: Ledger checking a volunteer's sign-in sheet">
<div class="sheet-doc">
<span class="doc-k">UPLOAD · SIGN-IN SHEET</span>
<div class="doc-t">Northside Legal Aid · Tenant clinic</div>
<span class="doc-k"><span class="mark m1">SAT, MAR 14</span> · 9:00–4:00</span>
<div class="doc-row hd"><span>VOLUNTEER</span><span>IN · OUT</span><span>HOURS</span></div>
<div class="doc-row"><span>R. Santos</span><span>9:00 3:30</span><span>6.5</span></div>
<div class="doc-row"><span><span class="mark m2">J. Mehta</span></span><span>9:00 3:30</span><span><span class="mark m3">6.5</span></span></div>
<div class="doc-row"><span>A. Lin</span><span>10:00 4:00</span><span>6.0</span></div>
<div class="doc-quote">“I ran intake at the clinic and <span class="mark flag m4">helped 60 tenants</span>.”</div>
</div>
<div class="notes">
<div class="note n1"><span class="i ok">✓</span>Date matches the clinic</div>
<div class="note n2"><span class="i ok">✓</span>Name is on the host’s sheet</div>
<div class="note n3"><span class="i ok">✓</span>6.5 hours fits the shift</div>
<div class="note flag n4"><span class="i fl">!</span>The clinic logged 48 tenants that day, across 3 intake volunteers. Asking which were yours.</div>
</div>
</div>
</div></div>'''

    rows=[('01','Reads the upload','A photo, sign-in sheet, letter or plain description. Asks when something’s missing.','CHECKED','.0s'),
          ('02','Checks the evidence','Against the host’s own record and other uploads from the same event. Catches reused photos and claims bigger than the event.','CHECKED','.5s'),
          ('03','Runs confirmation','Asks the organization served to confirm, with reminders. Nothing is issued until it does.','CONFIRMED','1s'),
          ('04','Sizes it, with a person checking','Sizes each Share by depth and evidence. Flagged and sampled items go to a trained reviewer.','PERSON CHECKED','1.5s')]
    ck=''.join(f'''<div class="ck-row"><span class="ck-n">{n}</span><span class="ck-h">{h}</span><span class="ck-p">{p}</span><span class="ck-s" style="--d: {d}"><span class="wait"><span class="spin"></span>CHECKING</span><span class="done{" person" if s=="PERSON CHECKED" else ""}">✓ {s}</span></span></div>''' for n,h,p,s,d in rows)
    does=f'''<!-- What Ledger does -->
<section style="background: #FBFCF7; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 40px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap"><h2 class="serif h2" style="color: {INK}">Every act of service, <span class="hl">read and checked.</span></h2><p style="margin: 0; max-width: 400px; font-size: 18px; line-height: 1.5; color: {MUTE}">Before any Share exists.</p></div>
<div class="ck rv">{ck}</div>
</div></section>'''

    def panel(key,label,tag,lead,abil,chat_head,chat):
        li=''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t,d in abil)
        return f'''<div class="pn pn-{key}" role="tabpanel" aria-label="{label}">
<div class="pn-l"><span class="eyebrow" style="color: #D7DF23">{tag}</span><p class="serif pn-lead">{lead}</p><ul class="cap">{li}</ul></div>
<div class="chat"><div class="chat-h"><span>{chat_head}</span><span>SAMPLE</span></div>{chat}</div>
</div>'''
    pv=panel('v','Volunteers','VOLUNTEERS · FREE','Get your service on the record without the paperwork.',
      [('Log it in a sentence','Say what you did. Ledger fills in the record and only asks for what’s missing.'),
       ('Know what proof to send','Before you upload, it tells you what counts for that kind of service.'),
       ('See where your Share stands','It follows up with the host and tells you the moment it’s issued.')],'LEDGER · VOLUNTEER',
      '<div class="q">I sorted cans at the food drive Saturday. What do I upload?</div>'
      '<div class="a">A photo from the drive works, or I can look for your name on Riverside Food’s roster. What time were you there?</div>'
      '<div class="q">10 to 2.</div>'
      '<div class="a">Logged 4 hours with Riverside Food. They’ll confirm, and I’ll tell you when your Share is issued.<div class="src"><span>WAITING ON HOST</span></div></div>')
    pn=panel('n','Nonprofits','NONPROFITS · FREE','Confirm your volunteers and report to your board in minutes.',
      [('Confirm a whole event at once','Uploads arrive matched to your roster. One step confirms them all.'),
       ('Skip the back-and-forth','When something doesn’t match, Ledger asks the volunteer, not you.'),
       ('Reports written for you','Board updates and grant summaries, drafted from your confirmed Shares.')],'LEDGER · RIVERSIDE FOOD',
      '<div class="q">Who’s waiting on us?</div>'
      '<div class="a">38 uploads from the Mar 14 drive. 36 match your roster.<div class="acts"><span class="act on">Confirm 36</span><span class="act">Review 2</span></div></div>'
      '<div class="q">Draft our March board update.</div>'
      '<div class="a">Done: 38 volunteers, 152 hours, 41 Shares confirmed and $6,150 in grants received. Edit or download?</div>')
    pm=panel('m','Members','MEMBERS · FULL RECORD','Know, say and prove exactly what your company funded.',
      [('Answers with receipts','Ask anything about your record. Every answer cites the Shares behind it.'),
       ('Say it so it holds up','Ledger checks public claims and suggests wording your record supports.'),
       ('Hear about problems early','Alerts when a portfolio falls behind or confirmations stall.'),
       ('Where to fund next','Recommendations from your own history, as it builds.')],'LEDGER · KEYSTONE MUTUAL',
      '<div class="q">How many Shares did our Philadelphia office fund this year?</div>'
      '<div class="a">146 Shares with 12 nonprofits, mostly legal aid and food security.<div class="src"><span>GS-2027-004812</span><span>GS-2027-003377</span><span>+144</span></div></div>'
      '<div class="q">Can we say we fed 400 families?</div>'
      '<div class="claim"><span class="k">CLAIM CHECK</span><span><s>We fed 400 families.</s></span><span class="fix">We funded 12 Shares of food security service with Riverside Food.</span></div>')
    members=f'''<!-- Ask Ledger: one assistant, three audiences -->
<section id="ask" class="on-dark" style="scroll-margin-top: var(--gn-h, 65px); background: radial-gradient(60% 70% at 80% 50%, rgba(215,223,35,.12) 0%, rgba(215,223,35,0) 60%), #1B3A1E; color: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 36px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap"><h2 class="serif h2">Ask Ledger. <span class="hl">Free for the people doing the work.</span></h2><p style="margin: 0; max-width: 360px; font-size: 18px; line-height: 1.5; color: #C9D8C2">Members get the full record, with sources.</p></div>
<div class="ask rv d1">
<input type="radio" name="ask" id="t-v" class="tr" checked><input type="radio" name="ask" id="t-n" class="tr"><input type="radio" name="ask" id="t-m" class="tr">
<div class="tabs" role="tablist"><label for="t-v" class="tb tb-v">Volunteers <em>Free</em></label><label for="t-n" class="tb tb-n">Nonprofits <em>Free</em></label><label for="t-m" class="tb tb-m">Members <em>Full record</em></label></div>
<div class="pns">{pv}{pn}{pm}</div>
</div>
</div></section>'''

    rowsd=[('Evidence','Hours typed in','Photos, rosters and letters, read and cross-checked'),
           ('Who signs off','A company admin, or automatic approval','The organization served, for every act'),
           ('What’s measured','Hours','Hours, depth and evidence, sized as a Share'),
           ('Afterwards','An internal report','A permanent record, audited by people')]
    tr=''.join(f'<div class="cmp-r"><span class="cmp-k">{k}</span><span class="cmp-a">{x}</span><span class="cmp-b">{y}</span></div>' for k,x,y in rowsd)
    helps=f'''<!-- What makes it different -->
<section id="different" style="scroll-margin-top: var(--gn-h, 65px); background: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 40px">
<div class="df-top rv">
<h2 class="serif h2" style="color: {INK}">Most platforms approve hours. <span class="hl">Ledger checks the service.</span></h2>
<div class="stat"><span class="num cu" data-to="61" data-suf="%">61%</span><span>of corporate citizenship leaders name accuracy as their top reporting challenge.<i>The Conference Board, 2024</i></span></div>
</div>
<div class="cmp rv d1"><div class="cmp-r cmp-h"><span></span><span class="cmp-a">Typical volunteer tracking</span><span class="cmp-b">Ledger</span></div>{tr}</div>
<div class="moat rv d2"><p class="serif">Any AI model can look at a photo. Ledger checks it against what only Germination has: <span class="hl">the host’s own record, confirmations from the people served, and every Share before it.</span></p><span class="moat-n">Some platforms ask a nonprofit to verify hours before a matching grant. None we know of check the evidence, confirm every act and size it on one public record.</span></div>
</div></section>'''

    guard=f'''<!-- Guardrails -->
<section style="background: #EEF5E1; padding: clamp(80px, 7vw, 130px) {PAD}">
<div class="wrap gr">
<div class="rv" style="display: flex; flex-direction: column; gap: 24px">
<h2 class="serif h2" style="color: {INK}; font-size: clamp(34px, 3.4vw, 54px)">What Ledger <span class="hl">never does.</span></h2>
<ul class="never"><li>Issue a Share without third-party confirmation</li><li>See who funded a Share while scoring it</li><li>Rewrite a record. Corrections are added.</li><li>Publish or contact anyone without approval</li><li>Show a volunteer’s name unless they choose to</li></ul>
</div>
<div class="check rv d2">
<span class="eyebrow" style="color: #D7DF23">LEDGER SCORES, PEOPLE CHECK</span>
<span class="num cu" data-to="0.82" data-dec="2">0.82</span>
<span style="font-size: 16px; line-height: 1.5; color: #C9D8C2">Agreement between Ledger and trained reviewers, who audit a sample and anything flagged. Published every quarter.</span>
<span class="eyebrow" style="color: #9FB397">PILOT FIGURE</span>
</div>
</div></section>'''

    cta=f'''<!-- CTA -->
<section style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.3) 0%, rgba(215,223,35,0) 60%), #0F2311; color: #FFFFFF; text-align: center; padding: clamp(96px, 9vw, 150px) {PAD}">
<div class="rv" style="max-width: 860px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #D7DF23">INCLUDED IN MEMBERSHIP</span>
<h2 class="serif h2 on-dark">Put Ledger to work on <span class="hl" style="color: #D7DF23">your record.</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{EXC}" class="btn-lime">Explore The Exchange →</a><a href="{link("demo")}" class="btn-line-dark">Book a demo</a></div>
</div></section>'''
    footer=f'''<!-- Footer (compact) -->
<div style="padding: 32px {PAD}; background: #0B1A0D; font-size: 14px; color: #9FB397">
<div class="wrap" style="display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap"><span>© 2026 Germination Shares. Sample data shown.</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{"".join(f'<a href="{h}" style="color: #9FB397; text-decoration: none">{t}</a>' for t,h in [('Home',HOME),('The Exchange',EXC),('Shares',SH),('Ledger',link('ledger')),('FAQ',link('faq'))])}</span></div>
</div>'''
    return f'<div class="lg-root" style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #FBFCF7; width: 100%; overflow-x: clip">\n'+'\n\n'.join([header,hero,does,members,helps,guard,cta,footer])+'\n</div>'

CSS=NAV_CSS+open(HERE+'/ledger.css').read()
JS=open(HERE+'/shares.js').read()+'\n'+NAV_JS
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;1,8..60,400&amp;family=Inter:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500&amp;display=swap" rel="stylesheet">'
web_logo=re.search(r'src="(data:image/svg\+xml;base64,[^"]+)"',open(HERE+'/logo_source.html',encoding='utf-8').read()).group(1)
board_link=lambda n:{'LOGO':'/_blob/d143b2e1b188841cabae9f68adeb03a7','home':'Main.dc.html','exchange':'Exchange.dc.html','shares':'Shares.dc.html','ledger':'Ledger.dc.html','registry':'Registry.dc.html','law':'LawFirms.dc.html','health':'HealthSystems.dc.html','nonprofits':'Nonprofits.dc.html','volunteers':'Volunteers.dc.html','corp':'CorporateGiving.dc.html','spotlight':'Spotlight.dc.html','pricing':'Pricing.dc.html','about':'About.dc.html','faq':'FAQ.dc.html','demo':'Demo.dc.html','join':'Join.dc.html','top':'Main.dc.html'}[n]
web_link=lambda n:{'LOGO':web_logo,'home':'index.html','exchange':'exchange.html','shares':'shares.html','ledger':'ledger.html','registry':'registry.html','law':'law-firms.html','health':'health-systems.html','nonprofits':'nonprofits.html','volunteers':'volunteers.html','corp':'corporate-giving.html','spotlight':'spotlight.html','pricing':'pricing.html','about':'about.html','faq':'faq.html','demo':'demo.html','join':'join.html','top':'index.html'}[n]
H=int(sys.argv[1]) if len(sys.argv)>1 else 5200
board=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Ledger by Germination — Germination Shares</title>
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
<title>Ledger by Germination — Germination Shares</title>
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
open(BOARD+'/Ledger.dc.html','w',encoding='utf-8').write(board)
open(SITE+'/ledger.html','w',encoding='utf-8').write(web)
print('written',len(board),len(web))
