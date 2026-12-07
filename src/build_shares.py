import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import re, sys, math
sys.path.insert(0,HERE)
from gnav import gnav, NAV_CSS, NAV_JS
PAD='clamp(24px, 4vw, 72px)'; INK='#152016'; MUTE='#55604E'

def guilloche(size=400, rings=((150,46,0.55),(118,40,0.45),(86,30,0.4)), color='#C9A44C'):
    """Engraved rosette for the seal: rotated ellipses, like banknote guilloche."""
    c=size/2; out=[]
    for (R,n,op) in rings:
        for i in range(n):
            a=180*i/n
            out.append(f'<ellipse cx="{c}" cy="{c}" rx="{R}" ry="{R*0.38:.1f}" transform="rotate({a:.2f} {c} {c})" fill="none" stroke="{color}" stroke-width="0.6" opacity="{op}"></ellipse>')
    out.append(f'<circle cx="{c}" cy="{c}" r="{size*0.47}" fill="none" stroke="{color}" stroke-width="1.2" opacity=".8"></circle>')
    out.append(f'<circle cx="{c}" cy="{c}" r="{size*0.445}" fill="none" stroke="{color}" stroke-width="0.6" stroke-dasharray="2 4" opacity=".7"></circle>')
    # text around the rim
    out.append(f'<defs><path id="rim" d="M {c} {c} m -{size*0.41} 0 a {size*0.41} {size*0.41} 0 1 1 {size*0.82} 0 a {size*0.41} {size*0.41} 0 1 1 -{size*0.82} 0"></path></defs>')
    out.append(f'<text font-family="IBM Plex Mono, monospace" font-size="11" letter-spacing="5" fill="{color}"><textPath href="#rim">ISSUED ONCE · CONFIRMED AT THE SOURCE · NEVER REWRITTEN · ISSUED ONCE · CONFIRMED AT THE SOURCE ·</textPath></text>')
    return f'<svg class="seal-rot" viewBox="0 0 {size} {size}" aria-hidden="true">{"".join(out)}</svg>'

def engraving():
    """Faint concentric engraving lines behind the hero card."""
    lines=''.join(f'<ellipse cx="720" cy="560" rx="{180+i*38}" ry="{70+i*16}" fill="none" stroke="#3F6F12" stroke-width="0.7" opacity="{max(0.05,0.22-i*0.012):.3f}"></ellipse>' for i in range(18))
    return f'<svg class="sh-engrave" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{lines}</svg>'

SEAL_ICON='<svg width="14" height="14" viewBox="0 0 48 48" fill="none" stroke="#E8CB7A" stroke-width="3" aria-hidden="true"><path d="M24 4l17 10v20L24 44 7 34V14z"></path><path d="M24 14l8 5v10l-8 5-8-5V19z"></path></svg>'

G_ICON='<svg width="14" height="14" viewBox="0 0 48 48" fill="none" stroke="#1B3A1E" stroke-width="4" aria-hidden="true"><path d="M24 4l17 10v20L24 44 7 34V14z"></path></svg>'
def share_card(cls='sc-hero', pins=False, qty='2.40', service='Tenant clinic', meta='LEGAL AID · PHILADELPHIA', hours='26.5', host='Northside Legal Aid', serial='GS-2027-004812', holder='V-7Q4K', vintage='2027'):
    P=(lambda n,top,side: f'<span class="pin" style="top: {top}; {side}; transform: translateY(-50%)">{n}</span>') if pins else (lambda *a: '')
    card=f'''<div class="sc {cls}" role="img" aria-label="Sample Share record: {qty} Shares, {service}, {hours} confirmed hours, confirmed by {host}, serial {serial}">
<div class="sc-head"><span class="sc-brand"><span class="g">{G_ICON}</span>Germination Shares</span><span class="sc-kind">SHARE RECORD</span></div>
<div class="sc-body">
<div class="sc-row1"><span class="sc-qty"><span class="num">{qty}</span><span>Shares</span></span><span class="sc-stamp">CONFIRMED<br>AT SOURCE</span></div>
<div class="sc-service">{service}<span>{meta}</span></div>
<div class="sc-host"><span><b>{hours}</b> confirmed hours</span><span>Confirmed by <b>{host}</b></span></div>
<div class="sc-bottom"><div><span class="v">{serial}</span><span class="l">SERIAL</span></div><div><span class="v">{holder}</span><span class="l">HOLDER</span></div><div><span class="v">{vintage}</span><span class="l">VINTAGE</span></div></div>
</div>
</div>'''
    if pins:
        card=card+f'{P(1,"30%","left: -13px")}{P(2,"52%","left: -13px")}{P(3,"70%","left: -13px")}{P(4,"70%","right: -13px")}{P(5,"88%","right: -13px")}'
        card=f'<div class="sc-pinwrap">{card}</div>'
    return card

def gauge(name,line,pct,color,cls=''):
    off=round(289*(1-pct),1)
    return f'''<div class="gauge rv {cls}" style="--off: {off}"><svg viewBox="0 0 112 112" aria-hidden="true"><circle class="g-track" cx="56" cy="56" r="46"></circle><circle class="g-fill" cx="56" cy="56" r="46" stroke="{color}" style="stroke-dashoffset: {off}"></circle></svg><div><h3>{name}</h3><p>{line}</p></div></div>'''

def mbar(n,w): return f'<div class="mbar"><span>{n}</span><span class="tr"><span class="fl" style="width: {w}%"></span></span></div>'

def build(link):
    HOME=link('home'); EXC=link('exchange'); REG=HOME+'#trust'
    header=gnav(link,'light','platform')
    hero=f'''<!-- Hero -->
<div class="sh-hero">
{engraving()}
<div class="wrap" style="position: relative; display: flex; flex-direction: column; align-items: center; gap: 22px">
<div class="in-1" style="font-size: 13px; color: {MUTE}"><a href="{HOME}" style="color: {MUTE}; text-decoration: none">Home</a> / Platform / Shares</div>
<span class="eyebrow in-1" style="color: #3F6F12">THE STANDARD UNIT</span>
<h1 class="serif in-2" style="margin: 0; font-size: clamp(52px, 6.2vw, 104px); line-height: .94; letter-spacing: -.04em; color: {INK}">Shares.<br><span style="font-style: italic; color: #3F6F12">The standard unit of civic service.</span></h1>
<p class="in-3" style="margin: 0; max-width: 680px; font-size: 19px; line-height: 1.55; color: {MUTE}">A fixed amount of confirmed service, sized by what the work did. It means the same thing everywhere.</p>
<div class="in-4" style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{REG}" class="btn-ink">Look up a Share</a><a href="{EXC}" class="btn-line">Fund Shares on The Exchange →</a></div>
<div class="card-stage" style="width: 100%; margin-top: clamp(40px, 4vw, 64px)"><div class="sc-stack"><div class="sc-ghost g2"></div><div class="sc-ghost g1"></div>{share_card(cls="")}<div class="sc-glare"></div></div></div>
</div></div>'''

    need=f'''<!-- Why a standard unit -->
<section class="sheet" style="background: #F4F8EA; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 44px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; flex-wrap: wrap"><h2 class="serif" style="margin: 0; font-size: clamp(40px, 4.6vw, 76px); line-height: 1; letter-spacing: -.03em; color: {INK}">Why a standard unit?<br><span style="font-style: italic; color: #3F6F12">So service counts the same for everyone.</span></h2><p style="margin: 0; max-width: 460px; font-size: 19px; line-height: 1.5; color: {MUTE}">One record that everyone who does, hosts and funds service can rely on.</p></div>
<div class="need">
<div class="need-c rv d1"><span class="n">01</span><h3>Funding should follow the work nonprofits already do.</h3><p>A roster the nonprofit already keeps becomes evidence funders accept.</p></div>
<div class="need-c rv d2"><span class="n">02</span><h3>A person’s service should stay with them.</h3><p>A lasting record a school or employer can check. The person decides who sees it.</p></div>
<div class="need-c rv d3"><span class="n">03</span><h3>What companies report should hold up.</h3><p>Confirmed at the source and traceable to the work.</p></div>
</div>
</div></section>'''
    notes_l=[('1','Shares','The standard unit. Comparable and additive across causes.'),
             ('2','Service','What was done, the cause and the city.'),
             ('3','Confirmed hours','Confirmed by a third party, never self-reported alone.')]
    notes_r=[('4','Confirmed by','The organization that signed off on the work.'),
             ('5','Serial · holder · vintage','Issued once. A private handle unless the holder chooses their name.')]
    note=lambda n,h,p,d: f'<div class="note rv {d}"><span class="pin">{n}</span><div><h3>{h}</h3><p>{p}</p></div></div>'
    explained=f'''<!-- The Share card, explained -->
<section class="sheet" style="background: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 52px">
<div class="rv" style="text-align: center; display: flex; flex-direction: column; gap: 14px; align-items: center"><span class="eyebrow" style="color: #3F6F12">READING A SHARE</span><h2 class="serif" style="margin: 0; font-size: clamp(40px, 4.6vw, 76px); line-height: 1; letter-spacing: -.03em; color: {INK}">Five things on <span style="font-style: italic; color: #3F6F12">every Share.</span></h2></div>
<div class="ex-grid">
<div>{''.join(note(*x,d=f'd{i+1}') for i,x in enumerate(notes_l))}</div>
<div class="ex-card rv rv-scale" style="display: flex; justify-content: center">{share_card(cls='', pins=True)}</div>
<div>{''.join(note(*x,d=f'd{i+1}') for i,x in enumerate(notes_r))}</div>
</div>
</div></section>'''

    why=f'''<!-- Why Shares measure more than hours -->
<section class="sheet" style="background: #FBFCF7; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 56px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; flex-wrap: wrap"><h2 class="serif" style="margin: 0; font-size: clamp(40px, 4.6vw, 76px); line-height: 1; letter-spacing: -.03em; color: {INK}">Why Shares measure<br><span style="font-style: italic; color: #3F6F12">more than hours.</span></h2><p style="margin: 0; max-width: 460px; font-size: 19px; line-height: 1.5; color: {MUTE}">An hour of service isn’t one thing. A Share accounts for what the hour did.</p></div>
<div class="issue rv">
<div class="is-step d1"><span class="is-n">1</span><div><h3>Upload</h3><p>Volunteers log each act of service with evidence: a sign-in sheet, photos or a contact.</p></div></div>
<span class="is-arrow" aria-hidden="true">→</span>
<div class="is-step d2"><span class="is-n">2</span><div><h3>Third-party confirmation</h3><p>Usually the organization served confirms the work. Nothing is issued before this.</p></div></div>
<span class="is-arrow" aria-hidden="true">→</span>
<div class="is-step d3"><span class="is-n">3</span><div><h3>Measured and issued</h3><p>Confirmed service is measured and issued, each Share with its own serial.</p></div></div>
</div>
<div class="eq rv">
<div class="eq-t"><span class="k">INPUT</span><span class="h">Confirmed hours</span><span class="d">Confirmed by a third party, usually the host.</span></div>
<span class="eq-op" aria-hidden="true">×</span>
<div class="eq-t depth"><span class="k">INPUT</span><span class="h">Depth</span><span class="d">Impact, scalability and complexity, against a fixed baseline.</span></div>
<span class="eq-op" aria-hidden="true">×</span>
<div class="eq-t"><span class="k">INPUT</span><span class="h">Evidence</span><span class="d">How well the upload supports the work.</span></div>
<span class="eq-op" aria-hidden="true">=</span>
<div class="eq-t result"><span class="k">RESULT</span><span class="h">Shares</span><span class="d">A stable unit that means the same thing everywhere.</span></div>
</div>
<div class="gauges">
{gauge('Impact','What changed for the people served.',0.8,'#8EB936','d1')}
{gauge('Scalability','Whether the work lasts and spreads.',0.6,'#C9A44C','d2')}
{gauge('Complexity','The skill and coordination it took.',0.7,'#1B3A1E','d3')}
</div>
<div class="sized rv"><span class="sized-badge"><b>100+</b> ACTS OF SERVICE · <b>2</b> STUDIES</span><span style="font-size: 17px; color: #2E3A2A; max-width: 640px">Sized on more than 100 acts of service across two studies, using a standardized rubric.</span></div>
</div></section>'''

    example=f'''<!-- Every hour counts. Depth counts too. -->
<section class="sheet" style="background: #EEF5E1; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 48px">
<div class="rv" style="text-align: center; display: flex; flex-direction: column; gap: 14px; align-items: center"><h2 class="serif" style="margin: 0; font-size: clamp(38px, 4.2vw, 68px); line-height: 1; letter-spacing: -.03em; color: {INK}">Every hour counts. <span style="font-style: italic; color: #3F6F12">Depth counts too.</span></h2><p style="margin: 0; max-width: 720px; font-size: 18px; line-height: 1.5; color: {MUTE}">Shares don’t rank causes or people. Same pantry, same hours, both earn Shares.</p></div>
<div class="cmp">
<div class="mini rv d1"><span class="meta">12 CONFIRMED HOURS · ILLUSTRATIVE</span><span class="t">Sorting donations at the pantry’s weekend drive</span>{mbar('IMPACT',62)}{mbar('SCALABILITY',30)}{mbar('COMPLEXITY',34)}<span class="note2">Real, needed work that puts food on shelves.</span><div class="res"><span class="num cu" data-to="0.9" data-dec="1">0.9</span><span style="color: {MUTE}">Shares</span></div></div>
<span class="cmp-vs rv" aria-hidden="true">and</span>
<div class="mini deep rv d2"><span class="meta">12 CONFIRMED HOURS · ILLUSTRATIVE</span><span class="t">Setting up a weekly sorting shift the pantry’s team now runs</span>{mbar('IMPACT',68)}{mbar('SCALABILITY',78)}{mbar('COMPLEXITY',66)}<span class="note2">The same need, met every week, without the volunteer.</span><div class="res"><span class="num cu" data-to="1.4" data-dec="1">1.4</span><span style="color: #C9D8C2">Shares</span></div></div>
</div>
<div class="rv" style="display: flex; flex-direction: column; gap: 16px; align-items: center"><span class="eyebrow" style="color: #3F6F12">WHAT NEVER COUNTS</span><div class="never"><span>Social media views</span><span>An organization’s total reach</span><span>Unconfirmed hours</span><span>Inflated dollar figures</span><span>Money. Funding never changes a score.</span></div></div>
</div></section>'''

    who=f'''<!-- What a Share means for you -->
<section class="sheet" style="background: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 44px">
<div class="rv"><h2 class="serif" style="margin: 0; font-size: clamp(40px, 4.6vw, 76px); line-height: 1; letter-spacing: -.03em; color: {INK}">What a Share means <span style="font-style: italic; color: #3F6F12">for you.</span></h2></div>
<div class="who">
<div class="who-c rv d1"><span class="k">COMPANIES</span><h3>One unit across every cause.</h3><ul><li>Comparable across causes and regions</li><li>Claims that hold up in reports</li></ul></div>
<div class="who-c gold rv d2"><span class="k">VOLUNTEERS</span><h3>Yours for life.</h3><ul><li>Never spent, sold or transferred</li><li>You choose who sees it</li></ul></div>
<div class="who-c rv d3"><span class="k">NONPROFITS</span><h3>Recognition for the work you host.</h3><ul><li>Confirm a roster in one step</li><li>A grant for each confirmed Share</li></ul></div>
</div>
</div></section>'''

    tiles=[('Issued once','One serial, one claim.'),('Confirmed at the source','The organization served signs off.'),('Ledger scores, people check','Reviewers audit a sample and anything flagged.'),
           ('Never rewritten','Corrections are added, never erased.'),('Private by default','A handle unless someone chooses their name.'),('Funding firewall','Funders never touch scoring.')]
    tile=lambda h,p,d: f'<div class="tt rv {d}"><span class="ic"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#D7DF23" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg></span><h3>{h}</h3><p>{p}</p></div>'
    stats=[('1,284','cu" data-to="1284','Shares issued'),('12.1','cu" data-to="12.1" data-dec="1','Confirmed hours per Share (median)'),('6 days','cu" data-to="6" data-suf=" days','Service to Share issued (median)'),
           ('68%','cu" data-to="68" data-suf="%','Volunteers who serve again within 90 days'),('0.82','cu" data-to="0.82" data-dec="2','Agreement between Ledger and reviewers'),('0.4%','cu" data-to="0.4" data-dec="1" data-suf="%','Shares voided and replaced')]
    stat_html=''.join(f'<div class="stat rv d{(i%3)+1}"><span class="num {c}">{v if "suf" not in c else v}</span><span>{l}</span></div>' for i,(v,c,l) in enumerate(stats))
    trust=f'''<!-- Built to be trusted + the numbers (dark) -->
<section class="sheet sheet-dark" style="background: radial-gradient(60% 50% at 50% 30%, rgba(215,223,35,.10) 0%, rgba(215,223,35,0) 70%), #0F2311; color: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 60px">
<div class="rv" style="text-align: center; display: flex; flex-direction: column; gap: 14px; align-items: center"><span class="eyebrow" style="color: #D7DF23">PROTECTED BY DESIGN</span><h2 class="serif" style="margin: 0; font-size: clamp(40px, 4.6vw, 76px); line-height: 1; letter-spacing: -.03em">Built to be <span style="font-style: italic; color: #D7DF23">trusted.</span></h2></div>
<div class="trust3"><div class="tcol">{"".join(tile(*tiles[i],d=f"d{i+1}") for i in range(3))}</div>
<div class="hist rv rv-scale"><div class="hist-head"><span>GS-2027-004812</span><span>HISTORY · SAMPLE</span></div><ol>
<li><span class="d">MAR 14</span><span class="e"><b>Service confirmed</b> by Northside Legal Aid from its roster</span></li>
<li><span class="d">MAR 16</span><span class="e"><b>Measured</b> by Ledger and a trained reviewer, in agreement</span></li>
<li><span class="d">MAR 16</span><span class="e"><b>Issued</b> · 2.40 Shares to V-7Q4K</span></li>
<li><span class="d">APR 02</span><span class="e"><b>Funded</b> through the Legal Access portfolio</span></li>
<li><span class="d">JUN 30</span><span class="e"><b>Claimed</b> by Keystone Mutual · CR-2027-0412</span></li>
</ol><div class="hist-foot">EACH ENTRY IS ADDED, NEVER EDITED</div></div>
<div class="tcol">{"".join(tile(*tiles[i],d=f"d{i-2}") for i in range(3,6))}</div></div>
<div style="display: flex; flex-direction: column; gap: 22px; padding-top: 20px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px; flex-wrap: wrap"><h3 class="serif" style="margin: 0; font-size: clamp(30px, 2.8vw, 44px); line-height: 1.05">The standard, <span style="font-style: italic; color: #D7DF23">by the numbers.</span></h3><span class="eyebrow" style="color: #9FB397">PILOT FIGURES · UPDATED EACH QUARTER</span></div>
<div class="stats">{stat_html}</div>
</div>
</div></section>'''

    method=f'''<!-- The method, in brief + look up a Share -->
<section class="sheet" style="background: #FBFCF7; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap ml">
<div class="rv" style="display: flex; flex-direction: column; gap: 20px">
<span class="eyebrow" style="color: #3F6F12">THE METHOD, IN BRIEF</span>
<h2 class="serif" style="margin: 0; font-size: clamp(36px, 3.6vw, 58px); line-height: 1.02; letter-spacing: -.02em; color: {INK}">Rigorous where it counts. <span style="font-style: italic; color: #3F6F12">Proprietary where it should be.</span></h2>
<ul class="mlist"><li><span>01</span>Sized on 100+ acts of service across two studies.</li><li><span>02</span>Governed by The Germination Project, never paid per Share.</li><li><span>03</span>Each method version is frozen and dated.</li><li><span>04</span>Reviewer agreement published quarterly.</li></ul>
<p style="margin: 0; font-size: 15px; color: {MUTE}">Full methodology available to members and auditors under agreement.</p>
</div>
<div class="lookup rv rv-scale d2">
<span class="eyebrow" style="color: #D7DF23">THE REGISTRY</span>
<h3 class="serif" style="margin: 10px 0 0; font-size: 34px; line-height: 1.05">Look up any Share.</h3>
<div class="lk-row"><div class="lk-in"><span style="color: #9FB397">⌕</span><span class="lk-type">GS-2027-004812</span></div><a href="{REG}" class="btn-lime" style="padding: 14px 18px">Look up</a></div>
<div class="lk-res"><div><span class="l">STATUS</span><span class="v">Claimed</span></div><div><span class="l">CONFIRMED BY</span><span class="v">Northside Legal Aid</span></div><div><span class="l">CLAIMED BY</span><span class="v">Keystone Mutual</span></div></div>
<p style="margin: 14px 0 0; font-size: 13px; color: #9FB397">Sample result.</p>
</div>
</div></section>'''

    faqs=[('Is a Share money?','No. A Share is a measured record of service. Companies fund new Shares at a set rate on The Exchange, but a Share itself has no cash value.'),
          ('Can I buy or sell a Share?','No. Shares are never sold or transferred. A company can fund new Shares and claim them once.'),
          ('Who owns a Share?','The person who did the service. A company’s claim is recorded on the Share, not taken from them.'),
          ('What if something’s wrong?','The Share is voided and replaced from a reserve, so any claim on it stays whole. The correction is added to its history.')]
    faq=f'''<!-- Questions -->
<section class="sheet" style="background: #FFFFFF; padding: clamp(80px, 7vw, 120px) {PAD} clamp(100px, 9vw, 160px)">
<div class="wrap" style="display: flex; flex-direction: column; gap: 36px">
<h2 class="serif rv" style="margin: 0; font-size: clamp(36px, 3.6vw, 58px); line-height: 1; letter-spacing: -.02em; color: {INK}">Quick questions.</h2>
<div class="faq">{''.join(f'<details class="rv d{(i%2)+1}"><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(faqs))}</div>
</div></section>'''

    cta=f'''<!-- CTA -->
<section class="sheet sheet-dark" style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.32) 0%, rgba(215,223,35,0) 60%), #1B3A1E; color: #FFFFFF; text-align: center; padding: clamp(96px, 9vw, 150px) {PAD}">
<div class="rv" style="max-width: 900px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #D7DF23">PUT SHARES TO WORK</span>
<h2 class="serif" style="margin: 0; font-size: clamp(40px, 5vw, 84px); line-height: .98; letter-spacing: -.03em">Fund Shares on <span style="font-style: italic; color: #D7DF23">The Exchange.</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{EXC}" class="btn-lime">Explore The Exchange →</a><a href="{REG}" class="btn-line-dark">Look up a Share</a></div>
</div></section>'''
    footer=f'''<!-- Footer (compact) -->
<div style="padding: 32px {PAD}; background: #0B1A0D; font-size: 14px; color: #9FB397">
<div class="wrap" style="display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap"><span>© 2026 Germination Shares. Shares are provisional during the pilot. Sample data shown.</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{"".join(f'<a href="{h}" style="color: #9FB397; text-decoration: none">{t}</a>' for t,h in [('Home',HOME),('The Exchange',EXC),('Shares',link('shares')),('Pricing',HOME+'#partners'),('FAQ',link('faq'))])}</span></div>
</div>'''
    return f'<div class="sh-root" style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #FBFCF7; width: 100%; overflow-x: clip">\n'+'\n\n'.join([header,hero,need,explained,why,example,who,trust,faq,cta,footer])+'\n</div>'

CSS=NAV_CSS+open(HERE+'/shares.css').read()
JS=open(HERE+'/shares.js').read()+'\n'+NAV_JS
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;1,8..60,400&amp;family=Inter:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500&amp;display=swap" rel="stylesheet">'
web_logo=re.search(r'src="(data:image/svg\+xml;base64,[^"]+)"',open(HERE+'/logo_source.html',encoding='utf-8').read()).group(1)
board_link=lambda n:{'LOGO':'/_blob/d143b2e1b188841cabae9f68adeb03a7','home':'Main.dc.html','exchange':'Exchange.dc.html','shares':'Shares.dc.html','ledger':'Ledger.dc.html','registry':'Registry.dc.html','law':'LawFirms.dc.html','health':'HealthSystems.dc.html','nonprofits':'Nonprofits.dc.html','volunteers':'Volunteers.dc.html','corp':'CorporateGiving.dc.html','spotlight':'Spotlight.dc.html','pricing':'Pricing.dc.html','about':'About.dc.html','faq':'FAQ.dc.html','demo':'Demo.dc.html','join':'Join.dc.html','top':'Main.dc.html'}[n]
web_link=lambda n:{'LOGO':web_logo,'home':'index.html','exchange':'exchange.html','shares':'shares.html','ledger':'ledger.html','registry':'registry.html','law':'law-firms.html','health':'health-systems.html','nonprofits':'nonprofits.html','volunteers':'volunteers.html','corp':'corporate-giving.html','spotlight':'spotlight.html','pricing':'pricing.html','about':'about.html','faq':'faq.html','demo':'demo.html','join':'join.html','top':'index.html'}[n]
H=int(sys.argv[1]) if len(sys.argv)>1 else 8000
board=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Shares — Germination Shares</title>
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
<title>Shares — Germination Shares</title>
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
open(BOARD+'/Shares.dc.html','w',encoding='utf-8').write(board)
open(SITE+'/shares.html','w',encoding='utf-8').write(web)
print('written',len(board),len(web))
