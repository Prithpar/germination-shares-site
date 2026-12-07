import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import re, sys
sys.path.insert(0,HERE)
from gnav import gnav, NAV_CSS, NAV_JS
PAD='clamp(24px, 4vw, 72px)'; INK='#152016'; MUTE='#55604E'
PROD={'console':('Partner Console','#8EB936'),'data':('Impact Data','#D7DF23'),'cert':('Certificates &amp; Profile','#FFD978'),'workforce':('Workforce Service','#B9D36A')}

def footer(link):
    HOME=link('home')
    items=[('Home',HOME),('The Exchange',link('exchange')),('Shares',link('shares')),('Ledger',link('ledger')),('The Registry',link('registry')),('FAQ',link('faq'))]
    return f'''<!-- Footer (compact) -->
<div style="padding: 32px {PAD}; background: #0B1A0D; font-size: 14px; color: #9FB397">
<div class="wrap" style="display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap"><span>© 2026 Germination Shares. Sample data shown.</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{"".join(f'<a href="{h}" style="color: #9FB397; text-decoration: none">{t}</a>' for t,h in items)}</span></div>
</div>'''


def ind_hero(link,crumb,eyebrow,h1,sub,art):
    HOME=link('home'); EXC=link('exchange')
    return f"""<!-- Hero -->
<div class="ind-hero">
<div class="wrap ind-grid">
<div class="ind-copy">
<div class="in-1" style="font-size: 13px; color: #9FB397"><a href="{HOME}" style="color: #9FB397; text-decoration: none">Home</a> / Solutions / {crumb}</div>
<span class="eyebrow in-1" style="color: #FFD978">{eyebrow}</span>
<h1 class="serif in-2">{h1}</h1>
<p class="in-3" style="margin: 0; font-size: clamp(18px, 1.5vw, 21px); line-height: 1.5; color: #C9D8C2; max-width: 580px">{sub}</p>
<div class="in-4" style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 4px"><a href="{link("demo")}" class="btn-lime">Book a demo</a><a href="{EXC}" class="btn-line-dark">See The Exchange →</a></div>
</div>
{art}
</div></div>"""

def ind_assure(h,p):
    return f"""<!-- Assurance -->
<section class="assure">
<div class="wrap rv"><span class="ic"><svg width="30" height="30" viewBox="0 0 48 48" fill="none" stroke="#D7DF23" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M24 5l15 6v11c0 10-6.5 17-15 21C15.5 39 9 32 9 22V11z"></path><path d="M17 24l5 5 9-10"></path></svg></span><div><h3>{h}</h3><p>{p}</p></div></div>
</section>"""

def ind_cta(link,k,h):
    HOME=link('home'); EXC=link('exchange')
    return f"""<!-- CTA -->
<section style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(255,217,120,.22) 0%, rgba(255,217,120,0) 60%), #0F2311; color: #FFFFFF; text-align: center; padding: clamp(96px, 9vw, 150px) {PAD}">
<div class="rv" style="max-width: 900px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #FFD978">{k}</span>
<h2 class="serif h2">{h}</h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("demo")}" class="btn-lime">Book a demo</a><a href="{EXC}" class="btn-line-dark">See The Exchange →</a></div>
</div></section>"""

def stats3(rows):
    return '<div class="stats3">'+''.join(f'<div class="st3 rv d{i+1}"><span class="big">{b}</span><p>{p}</p><span class="src">{s}</span></div>' for i,(b,p,s) in enumerate(rows))+'</div>'

def pchips(link,keys):
    EXC=link('exchange')
    return '<div class="pchips in-4"><span>PRODUCTS</span>'+''.join(f'<a href="{EXC}#{k}"><i style="background: {PROD[k][1]}"></i>{PROD[k][0]}</a>' for k in keys)+'</div>'

def uses_rows(rows):
    out=''
    for i,(role,h,p,lis,prod,ui) in enumerate(rows):
        li=''.join(f'<li>{x}</li>' for x in lis)
        out+=f'<div class="ur rv{" flip" if i%2 else ""}"><div class="ur-copy"><span class="role">{role}</span><h3>{h}</h3><p>{p}</p><ul>{li}</ul><span class="pr">PRODUCT · <b>{prod}</b></span></div><div class="ui">{ui}</div></div>'
    return out

def ui_win(head,right,body):
    return f'<div class="ui-w"><div class="ui-h"><span>{head}</span><b>{right}</b></div><div class="ui-b">{body}</div></div>'

def uir(b,s,pill,cls='l'):
    return f'<div class="ui-r"><span><b>{b}</b>{s}</span><span class="pill {cls}">{pill}</span></div>'

def roll(rows):
    return '<div class="roll">'+''.join(f'<div class="rl rv d{i+1}"><span class="wk">{w}</span><h3>{h}</h3><p>{p}</p></div>' for i,(w,h,p) in enumerate(rows))+'</div>'

SHIELD='<svg width="22" height="22" viewBox="0 0 48 48" fill="none" stroke="#D7DF23" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M24 5l15 6v11c0 10-6.5 17-15 21C15.5 39 9 32 9 22V11z"></path></svg>'
CHECK='<svg width="22" height="22" viewBox="0 0 48 48" fill="none" stroke="#D7DF23" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="24" cy="24" r="18"></circle><path d="M16 24l6 6 11-12"></path></svg>'
LOCK='<svg width="22" height="22" viewBox="0 0 48 48" fill="none" stroke="#D7DF23" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="10" y="21" width="28" height="20" rx="4"></rect><path d="M16 21v-6a8 8 0 0116 0v6"></path></svg>'
EXPORT='<svg width="22" height="22" viewBox="0 0 48 48" fill="none" stroke="#D7DF23" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M24 30V8M15 17l9-9 9 9"></path><path d="M8 30v10h32V30"></path></svg>'

def trust_sec(items,head):
    t=''.join(f'<div class="tr4"><span class="ic">{ic}</span><h3>{h}</h3><p>{p}</p></div>' for ic,h,p in items)
    return f"""<!-- Trust -->
<section style="background: #0F2311; color: #FFFFFF; padding: clamp(80px, 7vw, 120px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 32px">
<h2 class="serif h2 rv" style="font-size: clamp(32px, 3.2vw, 50px)">{head}</h2>
<div class="trust rv d1">{t}</div>
</div></section>"""

def ind_cta2(link,k,h):
    HOME=link('home'); EXC=link('exchange')
    return f"""<!-- CTA -->
<section style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.35) 0%, rgba(215,223,35,0) 60%), #EEF5E1; color: #152016; text-align: center; padding: clamp(96px, 9vw, 140px) {PAD}">
<div class="rv" style="max-width: 900px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #3F6F12">{k}</span>
<h2 class="serif h2">{h}</h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("demo")}" class="btn-dark">Book a demo</a><a href="{EXC}" class="btn-line">See The Exchange →</a></div>
</div></section>"""

def law(link):
    hero=ind_hero(link,'Law firms','FOR LAW FIRMS','Pro bono matters, staffed. <em>Hours, confirmed by legal aid.</em>',
        'We line up scoped pro bono work with vetted legal aid partners in your city. When a matter closes, the partner confirms the hours and who did them. Your pro bono counsel gets numbers ready for the Challenge, rankings and client questions.',LAW_SLIP+'\n')
    hero=hero.replace('</a></div>\n</div>\n'+LAW_SLIP,'</a></div>\n'+pchips(link,['workforce','console','data'])+'\n</div>\n'+LAW_SLIP,1)
    ui1=ui_win('OPEN MATTERS · NORTHSIDE LEGAL AID + 6','SAMPLE',uir('Tenant clinic · intake','May 9 · Kensington','4 OF 6 SLOTS','g')+uir('Expungement petitions','Rolling · remote','2 OF 3','l')+uir('Small-business contracts','May 14 · West Philly','FULL','y'))
    ui2=ui_win('MY PRO BONO · J. MEHTA','2027',f'<div class="ui-k"><div><b>38.5</b><span>HOURS CONFIRMED</span></div><div><b>50</b><span>RULE 6.1 GOAL</span></div><div><b>3</b><span>MATTERS</span></div></div><div class="ui-bar"><i style="--w: 77%"></i></div>'+uir('Eviction defense · 3 hearings','Confirmed by Northside Legal Aid, Apr 23','CONFIRMED','l'))
    ui3=ui_win('FIRM REPORT · 2027 YTD','EXPORT ↓',f'<div class="ui-k"><div><b>3.4%</b><span>OF BILLABLE</span></div><div><b>68%</b><span>PARTICIPATING</span></div><div><b>118</b><span>SHARES FUNDED</span></div></div>'+uir('Philadelphia office','2,910 hours · 74% participating','3.6%','l')+uir('New York office','3,330 hours · 63% participating','3.2%','l'))
    rows=[('FOR PRO BONO COUNSEL','Fill clinics without a placement search.','Vetted legal aid partners post matters with dates, matter type and how many lawyers they need. You see what’s open across partners in one list.',['Matters scoped by the partner, not by you','Associates sign up from the list','Partners see who’s coming before the day'],'Workforce Service',ui1),
          ('FOR ASSOCIATES','Get credit for the work, without the form.','When a matter closes, the legal aid partner confirms the hours. Each associate sees their progress against the 50-hour goal.',['No separate pro bono time form','Hours confirmed by the partner, with dates','Counts toward the firm’s billable-hour credit policy, as your firm sets it'],'Workforce Service',ui2),
          ('FOR FIRM LEADERSHIP','Answer the Challenge, rankings and clients from one export.','Hours, participation and Shares by office, practice group and lawyer, each traced to a partner’s confirmation. Rule 6.1 giving shows up beside the hours.',['Percent of billable hours, by office','Participation, by lawyer level','Grants to legal aid, matter by matter'],'Impact Data + Partner Console',ui3)]
    uses=f"""<!-- How firms use it -->
<section class="brief">
<div class="wrap" style="display: flex; flex-direction: column; gap: 48px">
<h2 class="serif h2 rv" style="color: {INK}">How your firm <span style="font-style: italic; color: #3F6F12">uses it.</span></h2>
<div class="uses2">{uses_rows(rows)}</div>
</div></section>"""
    why=f"""<!-- Standards -->
<section style="background: #FFFFFF; padding: clamp(80px, 7vw, 120px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 32px">
<h2 class="serif h2 rv" style="color: {INK}; font-size: clamp(32px, 3.2vw, 50px)">The standards you’re <span style="font-style: italic; color: #3F6F12">already measured against.</span></h2>
{stats3([('50','Hours of pro bono a year that ABA Model Rule 6.1 asks each lawyer to aim for, plus financial support for legal aid.','ABA Model Rule 6.1'),
         ('3–5%','Of billable hours: what firms commit to under the Law Firm Pro Bono Challenge.','Pro Bono Institute'),
         ('29%','Of corporate legal departments weigh a firm’s pro bono when evaluating outside counsel.','Pro Bono Institute, 2026')])}
</div></section>"""
    goals=[('3.4%','of 3%','Pro bono as a share of billable hours',100),('68%','of 60%','Lawyers participating',100),('118','of 100','Shares funded with legal aid',100),('41','of 50','Average hours per lawyer',82)]
    def ring(pct):
        c=2*3.14159*26
        return f'<svg class="ring" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="26" fill="none" stroke="#E5EADF" stroke-width="7"></circle><circle class="rg" cx="32" cy="32" r="26" fill="none" stroke="url(#rgg)" stroke-width="7" stroke-linecap="round" stroke-dasharray="{c:.1f}" style="--off: {c*(1-pct/100):.1f}; --c: {c:.1f}" transform="rotate(-90 32 32)"></circle></svg>'
    gl=''.join(f'<div class="gl">{ring(w)}<span class="gl-t"><b>{v}</b> <em>{o}</em><span>{t}</span></span></div>' for v,o,t,w in goals)
    IC=lambda d: f'<svg width="20" height="20" viewBox="0 0 48 48" fill="none" stroke="#1B3A1E" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
    get=[(IC('<circle cx="24" cy="16" r="7"></circle><path d="M10 40c1-8 7-12 14-12s13 4 14 12"></path>'),'A named partner lead','One person who knows your firm, your focus areas and your goals.'),
         (IC('<path d="M8 14h32M8 24h32M8 34h20"></path>'),'Matters matched to your practice','Legal aid work chosen for your practice groups, posted before your lawyers need it.'),
         (IC('<path d="M10 38V22M22 38V12M34 38V28"></path>'),'Goals tracked all year','Progress against the targets you set, by office and lawyer level.'),
         (IC('<path d="M14 6h14l8 8v28H14z"></path><path d="M28 6v8h8"></path>'),'Numbers ready at year-end','Hours, participation and giving for the Challenge, rankings and client questions.')]
    ask=[(IC('<circle cx="24" cy="16" r="7"></circle><path d="M10 40c1-8 7-12 14-12s13 4 14 12"></path>'),'A pro bono lead on your side','Usually your pro bono counsel or coordinator.'),
         (IC('<circle cx="24" cy="24" r="16"></circle><path d="M24 14v10l7 5"></path>'),'Thirty minutes a month','A short check-in on matters, staffing and progress.'),
         (IC('<path d="M8 40l10-12 8 6 14-20"></path>'),'Goals for the year','What you want to reach, so we can build toward it together.')]
    li=lambda rows: ''.join(f'<li><span class="pi">{i}</span><span><b>{h}</b>{t}</span></li>' for i,h,t in rows)
    cad=[('KICKOFF','Set the year’s goals'),('MONTHLY','Check in on matters and staffing'),('QUARTERLY','Review progress against goals'),('YEAR-END','Numbers for the Challenge and rankings')]
    cd=''.join(f'<div class="cd"><span class="cd-dot"></span><span class="cd-k">{k}</span><span class="cd-t">{t}</span></div>' for k,t in cad)
    start=f"""<!-- Working together -->
<section class="brief" style="background: #F4F8EA">
<div class="wrap" style="display: flex; flex-direction: column; gap: 36px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap"><h2 class="serif h2" style="color: {INK}; font-size: clamp(34px, 3.4vw, 54px)">We work alongside <span style="font-style: italic; color: #3F6F12">your pro bono team.</span></h2><p style="margin: 0; max-width: 430px; font-size: 17px; line-height: 1.5; color: {MUTE}">Every firm gets a partner lead. Together you set goals for the year and work toward them each quarter.</p></div>
<div class="pt rv d1">
<div class="pt-goals"><span class="pt-k">GOALS YOU SET WITH US · SAMPLE FIRM · 2027</span><svg width="0" height="0" style="position: absolute"><defs><linearGradient id="rgg" x1="0" x2="1"><stop offset="0" stop-color="#3F6F12"></stop><stop offset="1" stop-color="#8EB936"></stop></linearGradient></defs></svg><div class="gls">{gl}</div></div>
<div class="pt-split"><div class="pt-col"><span class="pt-k">WHAT YOU GET</span><ul>{li(get)}</ul></div><span class="pt-seam" aria-hidden="true"><span>⇄</span></span><div class="pt-col"><span class="pt-k">WHAT WE ASK</span><ul>{li(ask)}</ul></div></div>
<div class="cads">{cd}</div>
</div>
</div></section>"""
    trust=trust_sec([(LOCK,'Privilege stays privileged','Matter type, hours, lawyers and confirming organization only. Never client names, facts or documents.'),
                     (CHECK,'Confirmed by the partner','Hours count when the legal aid organization confirms them, not when the firm logs them.'),
                     (SHIELD,'Funding can’t buy credit','Firms never influence how a Share is sized. Funded and served are reported separately.'),
                     (EXPORT,'Your data, exportable','Every report exports, with the confirmation behind each line.')],'Built for <span style="font-style: italic; color: #D7DF23">privileged work.</span>')
    return [gnav(link,'dark','solutions'),hero,uses,why,start,trust,
            ind_cta2(link,'FOR LAW FIRMS','Bring your pro bono program <span style="font-style: italic; color: #3F6F12">to Germination.</span>'),footer(link)]

def health(link):
    pr=[('1','Food access','41 Shares · 6 partners',100),('2','Chronic disease screening','28 Shares · 2 partners',68),('3','Behavioral health','18 Shares · 3 partners',44),('4','Maternal and child health','10 Shares · 2 partners',24)]
    rows_=''.join(f'<div class="trk-r"><span class="p">{n}</span><b>{t}</b><span class="v">{v}</span><span class="bar"><i style="--w: {w}%"></i></span></div>' for n,t,v,w in pr)
    art=f'''<div class="trk in-3" aria-label="Sample CHNA priority tracker">
<div class="trk-h"><span><span class="rpt-k">CHNA PRIORITIES · FY2027 · SAMPLE</span><br><b>Delaware Valley Health</b></span><span class="rpt-k">3 FACILITIES</span></div>
{rows_}
<div class="trk-f"><span>+ 38 SHARES OF STAFF OUTREACH</span><span>EXPORT FOR CHNA →</span></div>
</div>'''
    hero=ind_hero(link,'Health systems','FOR HEALTH SYSTEMS','Evidence for your next CHNA, <em>collected as the work happens.</em>',
        'Your next CHNA has to evaluate what you did about the last one. We fund vetted community partners against your named priorities and log confirmed results by priority and facility, so the evaluation is a report you export, not a scramble.',art)
    hero=hero.replace('</a></div>\n</div>\n<div class="trk','</a></div>\n'+pchips(link,['console','data','workforce'])+'\n</div>\n<div class="trk',1)
    st=[('YEAR 1','Assess','Name the significant health needs and adopt an implementation strategy.','<b>WITH GERMINATION</b>Each priority is matched to vetted partners and a fundable portfolio.',False),
        ('YEARS 1–3','Implement','Carry out the strategy with partners and your own staff.','<b>WITH GERMINATION</b>Partner service and staff outreach are confirmed by the organizations involved and logged by priority and facility.',True),
        ('YEAR 3','Evaluate','The next CHNA must include an evaluation of the impact of actions taken since the last one.','<b>WITH GERMINATION</b>Export the record of what was done, where and with whom, priority by priority.',False)]
    cs=''.join(f'<div class="cs{" hl" if h else ""}"><span class="yr">{y}</span><h3>{t}</h3><span class="req">{r}</span><span class="us">{u}</span></div>' for y,t,r,u,h in st)
    cyc=f"""<!-- The CHNA cycle -->
<section class="brief">
<div class="wrap" style="display: flex; flex-direction: column; gap: 32px">
<h2 class="serif h2 rv" style="color: {INK}">The three-year cycle, <span style="font-style: italic; color: #3F6F12">and where we fit.</span></h2>
<div class="cyc rv d1">{cs}</div>
<div class="cyc-stat rv"><span class="big">60%</span><p>On average, hospitals mentioned only 60 percent of the actions from their prior implementation strategy when they evaluated them in the next CHNA.<span class="src">Health Affairs Forefront · CHNAudit Project</span></p></div>
</div></section>"""
    ui1=ui_win('PORTFOLIOS · PRIORITY 1 · FOOD ACCESS','SAMPLE',uir('West Philly pantry network','Riverside Food + 2 partners · Q2','64% FUNDED','g')+uir('Mobile produce market','Kensington · Q2–Q3','22%','l')+uir('Senior meal delivery','Citywide · Q2','FULL','y'))
    ui2=ui_win('STAFF OUTREACH · MAY','SAMPLE',uir('Health fair · Fairmount','12 staff · confirmed by Fairmount Rec Center','CONFIRMED','l')+uir('Blood pressure screening','6 nurses · confirmed by Olney Library','CONFIRMED','l')+uir('Diabetes education night','4 staff · awaiting partner','PENDING','y'))
    ui3=ui_win('EXPORT · FY2027 · BY FACILITY','CSV ↓',f'<div class="ui-k"><div><b>97</b><span>SHARES FUNDED</span></div><div><b>38</b><span>STAFF SHARES</span></div><div><b>13</b><span>PARTNERS</span></div></div>'+uir('Main campus','Priorities 1, 2, 4 · 61 Shares','EXPORT','l')+uir('North campus','Priorities 1, 3 · 52 Shares','EXPORT','l'))
    tabs=[('cb','Community benefit','Turn each priority into partners you can fund.','For every need your CHNA names, you see vetted community partners already working on it, grouped into portfolios with dates and capacity. Funding reaches partners as service is confirmed.','Partner Console',ui1),
          ('cl','Clinical and staff','Log outreach once. The partner confirms it.','Health fairs, screenings and education nights are confirmed by the host organization. Staff time stops living in spreadsheets passed between departments.','Workforce Service',ui2),
          ('fi','Finance and tax','Records your Schedule H team can work from.','Funded and staff service export by facility and priority, each line traced to a confirmation. What counts as community benefit stays your team’s call.','Impact Data',ui3)]
    radios=''.join(f'<input type="radio" name="hrole" id="hr-{k}" class="tr"{" checked" if i==0 else ""}>' for i,(k,*_) in enumerate(tabs))
    labels=''.join(f'<label for="hr-{k}" class="rt-l rt-{k}">{t}</label>' for k,t,*_ in tabs)
    panels=''.join(f'<div class="rt-p rt-p-{k}" role="tabpanel" aria-label="{t}"><div class="rt-copy"><h3>{h}</h3><p>{p}</p><span class="pr">PRODUCT · <b>{pr}</b></span></div><div class="ui">{ui}</div></div>' for k,t,h,p,pr,ui in tabs)
    uses=f"""<!-- Three teams -->
<section style="background: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 36px">
<h2 class="serif h2 rv" style="color: {INK}">Three teams carry your CHNA. <span style="font-style: italic; color: #3F6F12">Each gets a view.</span></h2>
<div class="rtabs rv d1">{radios}<div class="rt-bar" role="tablist">{labels}</div><div class="rt-ps">{panels}</div></div>
</div></section>"""
    qa=[('Do you ever see patient data?','No. Records cover the service and the partner organization, never the people served. There is no field for patient information.'),
        ('Does staff outreach count on Schedule H?','That’s your finance team’s call. We give them confirmed records with dates, hours and the confirming organization, by facility.'),
        ('Can a funder change the results?','No. Funders never influence how a Share is sized, and funded service is reported separately from your staff’s service.'),
        ('What if we stop using Germination?','Every report exports, with the confirmation behind each line. The records are yours.')]
    qas=''.join(f'<details><summary>{q}</summary><p>{a_}</p></details>' for q,a_ in qa)
    trust=f"""<!-- Compliance questions -->
<section style="background: #F4F8EA; padding: clamp(80px, 7vw, 120px) {PAD}">
<div class="wrap hq">
<h2 class="serif h2 rv" style="color: {INK}; font-size: clamp(32px, 3.2vw, 50px)">Before your compliance office <span style="font-style: italic; color: #3F6F12">asks.</span></h2>
<div class="qa hqa rv d1">{qas}</div>
</div></section>"""
    start=f"""<!-- Start with one priority -->
<section class="pilot">
<div class="wrap rv"><div class="pl-l"><span class="eyebrow" style="color: #D7DF23">PILOT · ONE QUARTER</span><h2 class="serif">Start with one CHNA priority.</h2><p>Pick the need you most want evidence for. We build the partner portfolio around it and deliver a report at the end of the quarter.</p></div>
<ol class="pl-s"><li><b>01</b>Choose a priority</li><li><b>02</b>Fund one portfolio</li><li><b>03</b>Get a quarter of confirmed results</li></ol></div>
</section>"""
    return [gnav(link,'dark','solutions'),hero,cyc,uses,start,trust,
            ind_cta(link,'FOR HEALTH SYSTEMS','Start your next CHNA <span style="font-style: italic; color: #FFD978">with the evidence in hand.</span>'),footer(link)]

def jn_hero(link,crumb,free,h1,sub,cta1,mock):
    HOME=link('home')
    return f"""<!-- Hero -->
<div class="jn-hero">
<div class="wrap jn-grid">
<div class="jn-copy">
<div class="in-1" style="font-size: 13px; color: {MUTE}"><a href="{HOME}" style="color: {MUTE}; text-decoration: none">Home</a> / Solutions / {crumb}</div>
<span class="free in-1"><b>FREE</b>{free}</span>
<h1 class="in-2">{h1}</h1>
<p class="in-3">{sub}</p>
<div class="in-4" style="display: flex; gap: 12px; flex-wrap: wrap"><a href="{link("join")}#{"nonprofit" if "host" in cta1 else "volunteer"}" class="btn-dark">{cta1}</a><a href="#how" class="btn-line">How it works ↓</a></div>
</div>
{mock}
</div></div>"""

def jn_faq(rows):
    qa=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in rows)
    return f"""<!-- Questions -->
<section class="jfaq">
<div class="wrap"><h2 class="rv" style="margin: 0; font: 700 clamp(32px, 3.4vw, 50px)/1.05 Inter, system-ui, sans-serif; letter-spacing: -.035em">Questions.</h2><div class="qa rv d1">{qa}</div></div>
</section>"""

def jn_cta(link,h,p,cta1):
    HOME=link('home')
    return f"""<!-- CTA -->
<section class="jn-cta">
<div class="rv" style="max-width: 880px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<h2>{h}</h2>
<p style="margin: 0; font-size: 18px; color: #24492A">{p}</p>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("join")}#{"nonprofit" if "host" in cta1 else "volunteer"}" class="btn-dark">{cta1}</a><a href="{link('shares')}" class="btn-line">How Shares work →</a></div>
</div></section>"""

H2J='margin: 0; font: 700 clamp(36px, 4vw, 60px)/1 Inter, system-ui, sans-serif; letter-spacing: -.04em'

def vol(link):
    hero=jn_hero(link,'Volunteers','For students and adults','Proof of your service, <span>without the signature chase.</span>',
        'Log what you did in a sentence. The organization you served confirms it. You get a Share with an ID that a school, scholarship or employer can check.','Join free',VOL_MOCK)
    uc=[('SCHOOL','Service hour requirements','Share confirmed hours with your school instead of collecting signed forms.','GS-2027-004831 · 4.0 HRS'),
        ('APPLICATIONS','Scholarships and college','Add Share IDs so reviewers see service confirmed by the organization, not just listed.','3 SHARES · 3 ORGANIZATIONS'),
        ('WORK','Jobs and résumés','Show what you did, where and for how long, each line confirmed.','LEGAL AID · FOOD SECURITY')]
    ucs=''.join(f'<div class="uc rv d{i+1}"><span class="tag">{t}</span><h3>{h}</h3><p>{p}</p><span class="ln">↗ {l}</span></div>' for i,(t,h,p,l) in enumerate(uc))
    uses=f"""<!-- What it's for -->
<section style="background: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 36px">
<h2 class="rv" style="{H2J}">Use it where hours have to be proven.</h2>
<div class="usecards">{ucs}</div>
</div></section>"""
    stp=''.join(f'<div class="stp"><span class="n">{i+1}</span><h3>{h}</h3><p>{p}</p><div class="mini">{m}</div></div>' for i,(h,p,m) in enumerate(VOL_STEPS))
    steps=f"""<!-- How a Share happens -->
<section id="how" class="steps-sec" style="scroll-margin-top: var(--gn-h, 65px); background: #FBFCF7">
<div class="wrap">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap; margin-bottom: 44px"><h2 style="{H2J}">How you get a Share.</h2><p style="margin: 0; max-width: 380px; font-size: 17px; line-height: 1.5; color: {MUTE}">You do the first two steps. The organization and Ledger do the rest.</p></div>
<div class="track rv">{stp}</div>
</div></section>"""
    IC2=lambda d: f'<svg width="26" height="26" viewBox="0 0 48 48" fill="none" stroke="#D7DF23" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
    nodes=[(IC2('<path d="M10 38l4-12L32 8l8 8-18 18z"></path><path d="M28 12l8 8"></path>'),'You log 4 hours','Food drive at Riverside Food','2 MINUTES'),
           (IC2('<circle cx="24" cy="24" r="16"></circle><path d="M16 24l6 6 11-12"></path>'),'Riverside confirms','Your Share is issued','ABOUT 3 DAYS'),
           (IC2('<rect x="8" y="12" width="32" height="24" rx="4"></rect><path d="M8 20h32"></path>'),'A company funds it','Keystone Mutual, through a portfolio','PER SHARE'),
           ('<svg width="26" height="26" viewBox="0 0 48 48" fill="none" stroke="#1B3A1E" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 30l10 8h16l8-6"></path><path d="M24 26V8M17 15l7-7 7 7"></path></svg>','Riverside gets a grant','To spend as they need','GRANT')]
    fl=''.join(f'<div class="fn{" last" if i==3 else ""}"><span class="c">{ic}</span><span class="tg">{t}</span><b>{h}</b><span>{d}</span></div>' for i,(ic,h,d,t) in enumerate(nodes))
    band=f"""<!-- Your hours fund the nonprofit -->
<section class="band2">
<div class="wrap rv"><h2>Your hours can bring money <span>to the place you served.</span></h2><div class="flow2">{fl}</div></div>
</section>"""
    tiers=[(1,'Seedling','1+ Shares',['Partner discounts','Event invitations']),
           (2,'Sprout','5+ Shares',['Museum and cultural passes','Volunteer meetups']),
           (3,'Grower','15+ Shares',['Mentorship sessions with professionals','Workshops and site visits']),
           (4,'Steward','40+ Shares',['Internship interviews with partner companies','Gala and event seats']),
           (5,'Cultivator','100+ Shares',['Nominations to leadership programs','Featured on Spotlight'])]
    ti=''.join(f'<div class="ti{" top" if n==5 else ""}" style="--s: {n-1}"><span class="tn"><span>TIER {n}</span><span>{"★" * n}</span></span><h3>{name}</h3><span class="at">{at}</span><ul>{"".join(f"<li>{x}</li>" for x in perks)}</ul></div>' for n,name,at,perks in tiers)
    perks=f"""<!-- Tiers and perks -->
<section style="background: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 36px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap"><h2 style="{H2J}">More Shares, <span style="background: linear-gradient(transparent 62%, #D7DF23 62%, #D7DF23 92%, transparent 92%)">more doors open.</span></h2><p style="margin: 0; max-width: 400px; font-size: 17px; line-height: 1.5; color: {MUTE}">Partners sponsor perks for each tier. You never spend Shares to get them.</p></div>
<div class="tiers rv d1">{ti}</div>
<div class="tnote rv"><span>Tiers count your lifetime Shares and the last 12 months</span><span>Sample perks. Partners vary by city.</span><span>Students get experiences and access, never ads</span></div>
</div></section>"""
    return [gnav(link,'light','solutions'),hero,uses,steps,band,perks,jn_faq(VOL_FAQ),jn_cta(link,'Get your hours confirmed.','Free for every volunteer.','Join free'),footer(link)]

def npo(link):
    hero=jn_hero(link,'Nonprofits','No fees','Turn the volunteer hours you host <span>into grants.</span>',
        'Volunteers log their service. You confirm it in one step. Companies fund confirmed Shares, and each funded Share sends a grant to you, to spend as you need.','Join as a host',NPO_MOCK)
    rows=[('','TODAY','WITH GERMINATION'),
          ('Volunteer hours','In a spreadsheet only you see','Confirmed Shares that companies can fund'),
          ('Funding','Applications, one funder at a time','Grants per funded Share, for service you already host'),
          ('Paperwork','Chasing sign-ins and hour forms','Ledger matches uploads to your roster. You confirm.'),
          ('Reporting','Built by hand at year-end','Drafted from your confirmed Shares, any month')]
    bw=''.join(f'<div class="bw-r"><span class="k">{k}</span><span class="a">{a}</span><span class="b">{b}</span></div>' for k,a,b in rows)
    comp=f"""<!-- Today vs with Germination -->
<section style="background: #FFFFFF; padding: clamp(88px, 8vw, 140px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 36px">
<h2 class="rv" style="{H2J}">Same volunteers. <span style="background: linear-gradient(transparent 62%, #D7DF23 62%, #D7DF23 92%, transparent 92%)">More to show for them.</span></h2>
<div class="bw rv d1">{bw}</div>
</div></section>"""
    vs=''.join(f'<div class="vs rv"><span class="n">{i+1}</span><div><h3>{h}</h3><p>{p}</p></div><div class="mini">{m}</div></div>' for i,(h,p,m) in enumerate(NPO_STEPS))
    steps=f"""<!-- How hosting works -->
<section id="how" class="steps-sec" style="scroll-margin-top: var(--gn-h, 65px); background: #FBFCF7">
<div class="wrap np-how">
<div class="rv np-how-l"><h2 style="{H2J}">How hosting works.</h2><p style="margin: 0; font-size: 17px; line-height: 1.5; color: {MUTE}">You’re the confirmation. No Share is issued without you.</p></div>
<div class="vl">{vs}</div>
</div></section>"""
    return [gnav(link,'light','solutions'),hero,comp,steps,jn_faq(NPO_FAQ),jn_cta(link,'Host with Germination.','Free for every nonprofit.','Join as a host'),footer(link)]

LAW_SLIP='''<div class="slip in-3" aria-label="Sample confirmation from a legal aid partner">
<div class="slip-top"><span><span class="rpt-k">CONFIRMATION · SAMPLE</span><b>Northside Legal Aid confirms pro bono service by Harbor &amp; Pine LLP</b></span></div>
<div class="slip-f"><span>MATTER TYPE</span><span>Eviction defense · 3 hearings</span><span>LAWYERS</span><span>2 associates, 1 partner</span><span>HOURS</span><span>41.5, checked against the clinic’s records</span><span>CLOSED</span><span>Apr 22, 2027</span></div>
<div class="slip-sig"><span class="who2">Confirmed by<b>M. Alvarez, Pro Bono Coordinator</b></span><span class="seal">3.2<br>SHARES<br>ISSUED</span></div>
</div>'''
VOL_MOCK='''<div class="phone in-3" aria-label="Sample volunteer app"><div class="ph-s">
<div class="ph-top"><span>MY SHARES</span><span>SAMPLE</span></div>
<div class="ph-id"><span class="ph-av">7Q</span><span><b>V-7Q4K</b><span>Name hidden · your choice</span></span></div>
<div class="ph-tot"><div><b>31</b><span>HOURS CONFIRMED</span></div><div><b>3</b><span>ORGANIZATIONS</span></div></div>
<div class="ph-li">
<div class="ph-it"><span class="dot" style="background: #EEF5E1; color: #3F6F12">TC</span><span><b>Tenant clinic</b>Northside Legal Aid · 6.5 h</span><span class="sz">1.4</span></div>
<div class="ph-it"><span class="dot" style="background: #FFF6D6; color: #5B4313">FD</span><span><b>Food drive</b>Riverside Food · 4 h</span><span class="pend">CONFIRMING</span></div>
<div class="ph-it"><span class="dot" style="background: #EEF5E1; color: #3F6F12">RT</span><span><b>Reading tutoring</b>West Philly Tutors · 5 h</span><span class="sz">1.1</span></div>
</div>
<div class="ph-btn">Share my hours</div>
</div></div>'''
VOL_STEPS=[('Serve','With any nonprofit on Germination: a shift, a clinic, a cleanup.','<span class="ml">THIS WEEK</span><div class="card"><b>Food drive · Riverside Food</b>Sat · 10 am – 2 pm</div>'),
         ('Log it','Describe it in a sentence. Add a photo or point to the sign-in sheet.','<span class="bub">Sorted cans at the food drive, 10 to 2.</span><span class="att">PHOTO ATTACHED</span>'),
         ('It’s confirmed','The organization you served confirms you were there.','<span class="okk"><i>✓</i>Riverside Food confirmed</span><span>Usually within a few days</span>'),
         ('You get a Share','Sized by what the work took, with an ID anyone can check.','<div class="sh"><span>GS-2027-004831<br>FOOD SECURITY</span><b>0.9</b></div>')]
VOL_FAQ=[('Does it cost anything?','No. Volunteers never pay.'),
       ('Do I need a photo?','No. A photo or sign-in sheet helps, but the organization’s confirmation is what counts.'),
       ('What if my nonprofit isn’t on Germination yet?','Invite them. It’s free for nonprofits, and you can log your service once they join.'),
       ('Who sees my name?','Only people you choose. Publicly, you appear as an ID like V-7Q4K.')]
NPO_MOCK='''<div class="portal in-3" aria-label="Sample host portal"><div class="pt-bar"><i></i><i></i><i></i><span>HOST PORTAL · RIVERSIDE FOOD · SAMPLE</span></div><div class="pt-b">
<div class="pt-h"><b>This quarter</b><span>Q1 2027</span></div>
<div class="pt-k"><div><b>164</b><span>SHARES HOSTED</span></div><div><b>41</b><span>SHARES FUNDED</span></div><div><b>3</b><span>COMPANY FUNDERS</span></div></div>
<div class="pt-ev"><span><b>Mar 14 · Community food drive</b><span>38 uploads · 36 match your roster</span></span><span class="go">Confirm 36</span></div>
<div class="pt-ev"><span><b>Grant received · Keystone Mutual</b><span>For 12 funded Shares</span></span><span class="done">Received</span></div>
</div></div>'''
NPO_STEPS=[('Join and get vetted','We check your registration and programs once. Then you can host.','<span class="ml">STATUS</span><div class="card"><b>Riverside Food</b>Vetted · Food security · West Philly</div>'),
         ('Post your plans','List upcoming service so it can be included in portfolios companies fund.','<span class="ml">UPCOMING</span><div class="card"><b>Q2 food drives</b>4 dates · 40 volunteers each</div>'),
         ('Confirm in one step','Volunteers upload. Ledger matches each upload to your roster and asks volunteers about anything that doesn’t match.','<span class="ml">MAR 14 DRIVE</span><div class="card"><b>36 of 38 match your roster</b>2 sent back to volunteers</div><span class="btnm">Confirm 36</span>'),
         ('Receive grants','When companies fund Shares you hosted and confirmed, you receive a grant for each.','<div class="sh"><span>GRANT RECEIVED<br>KEYSTONE MUTUAL</span><b>12</b></div>')]
NPO_FAQ=[('Does it cost anything?','No. Nonprofits never pay to host or confirm.'),
       ('Do we have to change how we run volunteers?','No. Keep your sign-in sheets and roster tools. Upload them, and Ledger does the matching.'),
       ('How do grants work?','When a company funds a Share you hosted and confirmed, you receive a grant for it, to spend as you need.'),
       ('Can service we already hosted bring grants?','Sometimes. Companies can adopt a limited number of Shares confirmed this year or last, with volunteers’ consent. Each adopted Share sends you a grant.'),
       ('Who decides how big a Share is?','Ledger sizes each Share with a fixed method, and trained reviewers check a sample. Funders never influence it.')]


def corp(link):
    HOME=link('home'); EXC=link('exchange')
    causes=[('Legal access',48,100),('Food security',37,77),('Environment',23,48),('Education',21,44),('Health',17,35)]
    cz=''.join(f'<div class="db-c"><span>{n}</span><span class="db-b"><i style="--w: {w}%"></i></span><b>{v}</b></div>' for n,v,w in causes)
    dash=f'''<div class="db rv" aria-label="Sample company dashboard">
<div class="db-top"><span class="db-dots"><i></i><i></i><i></i></span><span class="db-url">app.germinationshares.com / your-company / overview</span><span class="db-s">SAMPLE</span></div>
<div class="db-body">
<div class="db-side"><b>Keystone Mutual</b><span class="on">Overview</span><span>Portfolios</span><span>Employees</span><span>Reports</span><span>Certificates</span><span class="db-sk">LEDGER</span><span>Insights</span></div>
<div class="db-main">
<div class="db-h"><span><span class="db-k">OVERVIEW · FY2027</span><b>Your company’s service, in one place</b></span><span class="db-btn">Export CSR report</span></div>
<div class="db-kpi"><div><span class="pin">1</span><b>146</b><span>SHARES FUNDED</span></div><div><b>38</b><span>SERVED BY EMPLOYEES</span></div><div><b>12</b><span>NONPROFITS</span></div><div><b>5</b><span>CAUSES</span></div></div>
<div class="db-grid">
<div class="db-card"><span class="pin">2</span><span class="db-k">BY CAUSE</span>{cz}</div>
<div class="db-card db-led"><span class="pin">3</span><span class="db-k">LEDGER INSIGHTS</span><p><b>Behind schedule.</b> Street Trees is 22% funded with six weeks left.</p><p><b>Report ready.</b> Q1 summary drafted in your approved wording.</p><p><b>Claim check.</b> “We fed 400 families” isn’t supported. Suggested wording ready.</p></div>
</div>
<div class="db-row"><span class="pin">4</span><span>Philadelphia office · 92 Shares · 7 nonprofits</span><span>New York office · 54 Shares · 5 nonprofits</span><span class="db-cert">Certificate GS-C-0142 · claimed</span></div>
</div></div></div>'''
    pins=[('1','Funded and served, kept apart','What your company funded and what your employees did, reported on separate lines.'),
          ('2','By cause, nonprofit and office','Filter the whole record any way your CSR report needs it.'),
          ('3','Ledger insights','Alerts, report drafts and claim checks, each citing the Shares behind it.'),
          ('4','Certificates and exports','Claim certificates and export every number with its confirmation.')]
    pl=''.join(f'<div class="pn4 rv d{i%3+1}"><span class="pin big">{n}</span><span><b>{h}</b>{p}</span></div>' for i,(n,h,p) in enumerate(pins))
    hero=f"""<!-- Hero -->
<div class="cg-hero">
<div class="wrap">
<div class="cg-copy">
<div class="in-1" style="font-size: 13px; color: {MUTE}"><a href="{HOME}" style="color: {MUTE}; text-decoration: none">Home</a> / Solutions / Corporate giving</div>
<span class="eyebrow in-1" style="color: #3F6F12">FOR CORPORATE GIVING AND CSR TEAMS</span>
<h1 class="serif in-2">Your company’s own <em>impact dashboard.</em></h1>
<p class="in-3">Every member company gets a dashboard built around its causes, offices and goals. It shows the service you funded and the service your employees gave, confirmed by the nonprofits involved.</p>
<div class="in-4" style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("demo")}" class="btn-dark">Book a demo</a><a href="{EXC}" class="btn-line">See The Exchange →</a></div>
</div>
{dash}
</div></div>"""
    pins_sec=f"""<!-- What's on it -->
<section style="background: #FFFFFF; padding: clamp(80px, 7vw, 120px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 32px">
<h2 class="serif h2 rv" style="color: {INK}; font-size: clamp(32px, 3.2vw, 50px)">What’s on <span style="font-style: italic; color: #3F6F12">your dashboard.</span></h2>
<div class="pins4">{pl}</div>
<p class="rv" style="margin: 0; font-size: 16px; line-height: 1.5; color: {MUTE}">Included in every Exchange membership. Keep the giving and volunteering tools you already use.</p>
<p class="rv" style="margin: 0; font-size: 13.5px; line-height: 1.5; color: #7D8776">New members can also adopt a limited number of Shares already confirmed, so the dashboard has data while funded service fills. Adoption is capped per partner and shown on its own line.</p>
</div></section>"""
    dayone=f"""<!-- Results on day one -->
<section style="background: #F4F8EA; padding: clamp(80px, 7vw, 120px) {PAD}">
<div class="wrap" style="display: flex; flex-direction: column; gap: 32px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap"><h2 class="serif h2" style="color: {INK}; font-size: clamp(32px, 3.2vw, 50px)">Results on <span style="font-style: italic; color: #3F6F12">day one.</span></h2><p style="margin: 0; max-width: 430px; font-size: 17px; line-height: 1.5; color: {MUTE}">New service takes months to happen. Adoption means your dashboard doesn’t start empty.</p></div>
<div class="d1t rv d1">
<div class="d1c d1-now"><span class="d1k">DAY ONE · ADOPT</span><h3>Recognize service that already happened.</h3><p>Adopt Shares confirmed this year or last. The nonprofit receives a grant, and your report has real numbers right away.</p><span class="d1q">“We recognized 40 Shares of completed service.”</span></div>
<span class="d1a" aria-hidden="true">→</span>
<div class="d1c"><span class="d1k">EACH QUARTER · FUND</span><h3>Fund the service that comes next.</h3><p>Portfolios of planned service fill as nonprofits confirm the work. This is where most of your giving goes.</p><span class="d1q">“We funded 146 Shares of new service.”</span></div>
</div>
<p class="rv" style="margin: 0; font-size: 14.5px; line-height: 1.5; color: {MUTE}">Adopted and funded Shares are reported on separate lines and never added together. Adoption is capped relative to funding, and volunteers choose whether their service can be adopted.</p>
</div></section>"""
    cta=f"""<!-- CTA -->
<section style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.3) 0%, rgba(215,223,35,0) 60%), #0F2311; color: #FFFFFF; text-align: center; padding: clamp(88px, 8vw, 130px) {PAD}">
<div class="rv" style="max-width: 860px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #D7DF23">FOR CORPORATE GIVING</span>
<h2 class="serif h2">See your company’s <span style="font-style: italic; color: #D7DF23">dashboard.</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("demo")}" class="btn-lime">Book a demo</a><a href="{EXC}" class="btn-line-dark">See The Exchange →</a></div>
</div></section>"""
    return [gnav(link,'light','solutions'),hero,pins_sec,cta,footer(link)]

PAGES=[('CorporateGiving.dc.html','corporate-giving.html','Corporate giving',corp,'ind'),('LawFirms.dc.html','law-firms.html','Law firms',law,'ind'),('HealthSystems.dc.html','health-systems.html','Health systems',health,'ind'),
       ('Nonprofits.dc.html','nonprofits.html','Nonprofits',npo,'jn'),('Volunteers.dc.html','volunteers.html','Volunteers',vol,'jn')]
CSS=NAV_CSS+open(HERE+'/sol.css').read()
JS=open(HERE+'/shares.js').read()+'\n'+NAV_JS
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;1,8..60,400&amp;family=Inter:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500;600;700&amp;display=swap" rel="stylesheet">'
web_logo=re.search(r'src="(data:image/svg\+xml;base64,[^"]+)"',open(HERE+'/logo_source.html',encoding='utf-8').read()).group(1)
BM={'LOGO':'/_blob/d143b2e1b188841cabae9f68adeb03a7','home':'Main.dc.html','exchange':'Exchange.dc.html','shares':'Shares.dc.html','ledger':'Ledger.dc.html','registry':'Registry.dc.html','law':'LawFirms.dc.html','health':'HealthSystems.dc.html','nonprofits':'Nonprofits.dc.html','volunteers':'Volunteers.dc.html','corp':'CorporateGiving.dc.html','spotlight':'Spotlight.dc.html','pricing':'Pricing.dc.html','about':'About.dc.html','faq':'FAQ.dc.html','demo':'Demo.dc.html','join':'Join.dc.html','top':'Main.dc.html'}
WM={'LOGO':web_logo,'home':'index.html','exchange':'exchange.html','shares':'shares.html','ledger':'ledger.html','registry':'registry.html','law':'law-firms.html','health':'health-systems.html','nonprofits':'nonprofits.html','volunteers':'volunteers.html','corp':'corporate-giving.html','spotlight':'spotlight.html','pricing':'pricing.html','about':'about.html','faq':'faq.html','demo':'demo.html','join':'join.html','top':'index.html'}
HS={'CorporateGiving.dc.html':int(sys.argv[5]) if len(sys.argv)>5 else 2600,'LawFirms.dc.html':int(sys.argv[1]) if len(sys.argv)>1 else 3600,'HealthSystems.dc.html':int(sys.argv[2]) if len(sys.argv)>2 else 3600,'Nonprofits.dc.html':int(sys.argv[3]) if len(sys.argv)>3 else 3800,'Volunteers.dc.html':int(sys.argv[4]) if len(sys.argv)>4 else 3800}
for bf,wf,title,fn,kind in PAGES:
    bg='#FBFCF7' if kind=='ind' else '#FFFFFF'
    def body(L): return f'<div class="sol-root" style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: {bg}; width: 100%; overflow-x: clip">\n'+'\n\n'.join(fn(L))+'\n</div>'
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
{body(lambda n: BM[n])}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{HS[bf]}}}}}'>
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
{body(lambda n: WM[n])}
<script>
{JS}
</script>
</body>
</html>
'''
    open(BOARD+'/'+bf,'w',encoding='utf-8').write(board)
    open(SITE+'/'+wf,'w',encoding='utf-8').write(web)
print('written 4')
