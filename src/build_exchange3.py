import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import re, sys
sys.path.insert(0,HERE)
from gnav import gnav, NAV_CSS, NAV_JS
G='#1B3A1E'; INK='#152016'; MUTE='#55604E'; LIME='#D7DF23'; PAD='clamp(24px, 4vw, 72px)'
MONO="font-family: 'IBM Plex Mono', ui-monospace, monospace"
P={
 'console':  dict(n='01',name='Partner Console',bg='#F4F8EA',bg2='#E4EFCB',fg='#1B3A1E',sub='#4F6347',acc='#8EB936',acct='#3F6F12',dark=False),
 'workforce':dict(n='04',name='Workforce Service',bg='#1B3A1E',bg2='#0F2311',fg='#FFFFFF',sub='#C9D8C2',acc='#D7DF23',acct='#D7DF23',dark=True),
 'data':     dict(n='02',name='Impact Data',bg='#0B1A0D',bg2='#1B3A1E',fg='#F2F7EA',sub='#A9BBA2',acc='#D7DF23',acct='#D7DF23',dark=True),
 'cert':     dict(n='03',name='Certificates &amp; Profile',bg='#0A0C09',bg2='#1A1A12',fg='#FFF8E6',sub='#CFC6AE',acc='#FFD978',acct='#FFD978',dark=True),
}
ORDER=['console','data','cert','workforce']
MENU_ORDER=['console','data','cert','workforce']
GLYPH={
 'console':'<svg viewBox="0 0 48 48" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="14" width="36" height="26" rx="5"></rect><path d="M17 14v-3a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v3"></path><path d="M6 25h36"></path><path d="M24 22v6"></path></svg>',
 'workforce':'<svg viewBox="0 0 48 48" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="17" cy="16" r="6"></circle><circle cx="33" cy="18" r="5"></circle><path d="M5 40c1-8 6-12 12-12s11 4 12 12"></path><path d="M30 31c1-.6 2.3-1 4-1 4 0 7 3 8 10"></path></svg>',
 'data':'<svg viewBox="0 0 48 48" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 41h36"></path><path d="M12 35V26M20 35V18M28 35V23M36 35V13"></path><path d="M38 5l1.4 3.6L43 10l-3.6 1.4L38 15l-1.4-3.6L33 10l3.6-1.4z"></path></svg>',
 'cert':'<svg viewBox="0 0 48 48" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="24" cy="19" r="11"></circle><circle cx="24" cy="19" r="6"></circle><path d="M17 28l-4 14 7-4 4 6 4-6 7 4-4-14"></path></svg>',
 'shares':'<svg viewBox="0 0 48 48" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round" aria-hidden="true"><path d="M24 4l17 10v20L24 44 7 34V14z"></path><path d="M24 14l8 5v10l-8 5-8-5V19z"></path></svg>',
 'ledger':'<svg viewBox="0 0 48 48" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 24c5-9 12-14 20-14s15 5 20 14c-5 9-12 14-20 14S9 33 4 24z"></path><circle cx="24" cy="24" r="6"></circle></svg>',
 'registry':'<svg viewBox="0 0 48 48" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 10h32M8 18h32M8 26h32M8 34h20"></path><path d="M34 32l3 3 6-7"></path></svg>',
 'check':'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg>',
}
def glyph(k,c,s=40): return GLYPH[k].format(c=c,s=s)
def chk(bg,fg,s=22): return f'<span style="width: {s}px; height: {s}px; border-radius: 50%; background: {bg}; display: inline-flex; align-items: center; justify-content: center; flex: none">{glyph("check",fg,int(s*.55))}</span>'

def build(link):
    HOME=link('home'); EXC=link('exchange'); LOGO=link('LOGO')
    header=gnav(link,'dark','platform')

    # ---------- HERO ----------
    rows=[('CONFIRMED','#D7DF23','#1B3A1E','Northside Legal Aid','Legal Access · tenant clinic','4 Shares'),
          ('FUNDED','#8EB936','#1B3A1E','You funded','Street Trees portfolio','20 Shares'),
          ('SUPPORTED','#E6EEE1','#1B3A1E','Your attorneys','Pro bono, confirmed','6 Shares'),
          ('CLAIMED','#E9DDB8','#152016','Certificate issued','CR-2026-0412','146 Shares'),
          ('FEATURED','#FFD978','#0A0C09','Your Partner Profile','Tenant clinic story','Story'),
          ('CONFIRMED','#D7DF23','#1B3A1E','Riverside Food','Team day · 18 people','9 Shares')]
    rowhtml=''.join(f'<div class="bd-row" style="display: grid; grid-template-columns: 112px minmax(0, 1.2fr) minmax(0, 1.2fr) 92px; gap: 14px; align-items: center; padding: 13px 18px; border-top: 1px solid rgba(255,255,255,.07); {MONO}; font-size: 13.5px; color: #E6EEE1"><span style="justify-self: start; font-size: 11px; font-weight: 500; letter-spacing: 0.08em; background: {bg}; color: {fg}; border-radius: 6px; padding: 4px 8px">{st}</span><span class="ell">{a}</span><span class="ell bd-c3" style="color: #9FB397">{b}</span><span style="text-align: right; color: {LIME}">{c}</span></div>' for st,bg,fg,a,b,c in rows)
    legend=''.join(f'<div style="padding: 12px 14px; border-left: 1px solid rgba(255,255,255,.06); {MONO}; font-size: 11px; letter-spacing: .06em; color: #9FB397"><span class="num" style="display: block; color: {c}; font-size: 20px">{v}</span>{l}</div>' for v,l,c in [('146','SHARES FUNDED','#D7DF23'),('38','SHARES SUPPORTED','#B9D36A'),('12','NONPROFITS','#FFFFFF'),('3','STORIES FEATURED','#FFD978')])
    hero=f'''<!-- Hero -->
<div class="ex-hero" style="position: relative; overflow: clip; padding: clamp(56px, 6vw, 112px) {PAD} clamp(64px, 7vw, 120px); background: radial-gradient(70% 60% at 85% 10%, rgba(215,223,35,.18) 0%, rgba(215,223,35,0) 60%), radial-gradient(60% 70% at 0% 100%, rgba(142,185,54,.16) 0%, rgba(142,185,54,0) 60%), #0B1A0D; color: #FFFFFF">
<div class="ex-grid-bg" aria-hidden="true"></div>
<div style="position: relative; max-width: 1480px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: clamp(40px, 5vw, 88px); align-items: center">
<div style="flex: 1 1 520px; min-width: 0; display: flex; flex-direction: column; gap: 24px">
<div class="in-1" style="font-size: 13px; color: #9FB397"><a href="{HOME}" style="color: #9FB397; text-decoration: none">Home</a> / Platform / The Exchange</div>
<h1 class="serif in-2" style="margin: 0; font-size: clamp(64px, 9vw, 152px); line-height: .9; font-weight: 400; letter-spacing: -0.04em">The <span style="font-style: italic; color: {LIME}">Exchange</span></h1>
<p class="serif in-3" style="margin: 0; font-size: clamp(26px, 2.4vw, 36px); line-height: 1.15; color: #FFFFFF">The membership for companies that serve.</p>
<p class="in-3" style="margin: 0; font-size: 18px; line-height: 1.55; color: #B9CBB1; max-width: 560px">Fund verified service at vetted nonprofits, report every number and be recognized for it, on one public record.</p>
<div class="in-4" style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 4px"><a href="#suite" class="btn-lime" style="font-size: 16px; padding: 15px 22px">Explore the products ↓</a><a href="#pricing" class="btn-line-dark" style="font-size: 16px; padding: 14px 21px">See pricing →</a></div>
</div>
<div class="in-3" style="flex: 1 1 560px; min-width: 0">
<div class="ex-board" style="background: linear-gradient(180deg, #14251A, #0E1B11); border: 1px solid rgba(255,255,255,.12); border-radius: 22px; box-shadow: 0 40px 90px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.06); overflow: hidden">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 14px 18px; {MONO}; font-size: 12px; letter-spacing: 0.12em; color: #9FB397"><span style="display: inline-flex; align-items: center; gap: 8px"><span class="ex-live" style="width: 8px; height: 8px; border-radius: 50%; background: {LIME}"></span>KEYSTONE MUTUAL · YOUR ACTIVITY</span><span>SAMPLE MEMBER VIEW</span></div>
<div class="bd-win" style="height: 340px; overflow: hidden; position: relative"><div class="ex-roll">{rowhtml}{rowhtml}</div></div>
<div class="ex-legend" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border-top: 1px solid rgba(255,255,255,.08)">{legend}</div>
</div></div>
</div></div>'''

    # ---------- ACCESS BAND ----------
    hosts=['Northside Legal Aid','Riverside Food','Greenway Tree Corps','Eastside Branch Library','Eastside Legal Center','Riverside Health Collective','Northeast Pantry Network','Mill Creek Reading Corps','Southwark Tenant Union','Fairmount Youth Sports']
    pills=''.join(f'<span style="display: inline-flex; align-items: center; gap: 8px; padding: 9px 14px; border: 1px solid #E5EADF; border-radius: 999px; background: #FFFFFF; font-size: 14px; color: {INK}; white-space: nowrap"><span style="width: 7px; height: 7px; border-radius: 50%; background: #8EB936"></span>{h}</span>' for h in hosts)
    stats=''.join(f'<div class="rv" style="display: flex; flex-direction: column; gap: 6px; padding: 22px 0; border-top: 2px solid {c}"><span class="num" style="font-size: clamp(44px, 4.6vw, 72px); line-height: 1; color: {INK}">{v}</span><span style="font-size: 16px; line-height: 1.4; color: {MUTE}">{l}</span></div>' for v,l,c in [('31','vetted nonprofits hosting service','#8EB936'),('1,284','Shares confirmed this year','#D7DF23'),('$118K','granted to nonprofits this year','#C9A44C'),('12,000','people reached through events and the Impact Feed','#FFD978')])
    access=f'''<!-- What membership opens up -->
<div style="padding: clamp(72px, 7vw, 120px) {PAD} clamp(56px, 6vw, 96px); background: #F7F9F3; overflow: clip">
<div style="max-width: 1480px; margin: 0 auto; display: flex; flex-direction: column; gap: 36px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap"><h2 class="serif" style="margin: 0; font-size: clamp(40px, 4.4vw, 72px); line-height: 1; font-weight: 400; letter-spacing: -.03em; color: {INK}">What membership <span style="font-style: italic; color: #3F6F12">opens up.</span></h2><p style="margin: 0; font-size: 19px; line-height: 1.5; color: {MUTE}; max-width: 460px">Nonprofits and volunteers join free. That's why the network is real.</p></div>
<div class="ex-stats" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 24px">{stats}</div>
<div style="display: flex; justify-content: space-between; {MONO}; font-size: 12px; letter-spacing: .12em; color: {MUTE}"><span>HOSTING ON THE EXCHANGE</span><span>SAMPLE</span></div>
</div>
<div class="ex-hosts" aria-hidden="true" style="margin-top: 14px; overflow: hidden"><div class="ex-hosts-run" style="display: flex; gap: 10px; width: max-content">{pills}{pills}</div></div>
</div>'''

    # ---------- SUITE CARDS with mini previews ----------
    def mini(k):
        p=P[k]
        if k=='console':
            r=lambda t,s,w,lab: f'<div style="background: #FFFFFF; border: 1px solid #DCE8C6; border-radius: 12px; padding: 10px 12px; display: flex; flex-direction: column; gap: 7px"><div style="display: flex; justify-content: space-between; font-size: 13px; color: #1B3A1E"><strong style="font-weight: 600">{t}</strong><span style="color: #4F6347">{s}</span></div><div style="height: 6px; border-radius: 999px; background: #E9F1DA; overflow: hidden"><span class="ex-bar" style="display: block; height: 100%; width: {w}%; background: #8EB936; border-radius: 999px"></span></div><span style="{MONO}; font-size: 10.5px; color: #3F6F12">{lab}</span></div>'
            return r('Legal Access','3 hosts',64,'64% FUNDED · FILLS IN ~6 WKS')+r('Food Security','4 hosts',100,'FULLY FUNDED · WAITLIST')
        if k=='workforce':
            rr=lambda a,b,ok: f'<div style="display: flex; align-items: center; gap: 10px; padding: 9px 12px; border-radius: 10px; background: rgba(255,255,255,.06); font-size: 13px; color: #E6EEE1"><span class="ell" style="flex: 1; min-width: 0">{a}</span><span style="{MONO}; font-size: 11px; color: #9FB397">{b}</span>{chk(LIME,G,18) if ok else "<span class=\"ex-spin\"></span>"}</div>'
            return rr('Tenant clinic','6.5 HRS',1)+rr('BP screening · 9 clinicians','4 HRS',1)+rr('Team day · 18 people','PENDING',0)
        if k=='data':
            bars=''.join(f'<span style="display: flex; gap: 3px; align-items: flex-end; height: 100%"><span class="ex-barv" style="width: 10px; height: {a}%; background: #D7DF23; border-radius: 3px 3px 0 0"></span><span class="ex-barv" style="width: 10px; height: {b}%; background: rgba(242,247,234,.45); border-radius: 3px 3px 0 0"></span></span>' for a,b in [(40,20),(62,28),(55,35),(88,42)])
            return f'<div style="display: flex; align-items: flex-end; justify-content: space-between; height: 70px; padding: 0 6px; border-bottom: 1px solid rgba(255,255,255,.12)">{bars}</div><div style="display: flex; gap: 8px; align-items: flex-start; background: rgba(215,223,35,.10); border: 1px solid rgba(215,223,35,.3); border-radius: 12px; padding: 9px 11px; font-size: 12.5px; line-height: 1.4; color: #F2F7EA"><span style="{MONO}; font-size: 10px; color: #D7DF23; padding-top: 2px">LEDGER</span><span>Legal Access fills fastest. Two of your attorneys match its clinics.</span></div>'
        if k=='cert':
            return f'<div style="display: flex; align-items: center; gap: 12px; background: #FFF8E6; color: #1A1A12; border-radius: 12px; padding: 10px 12px"><span style="width: 36px; height: 36px; border-radius: 10px; background: #1A1A12; color: #FFD978; font-weight: 700; font-size: 13px; display: inline-flex; align-items: center; justify-content: center; flex: none">KM</span><span style="display: flex; flex-direction: column; min-width: 0; flex: 1"><strong style="font-size: 13px; font-weight: 600">Keystone Mutual</strong><span style="font-size: 11.5px; color: #6E6650">146 Shares funded · 12 nonprofits</span></span></div><div style="display: flex; align-items: center; gap: 12px"><span class="ct-seal" style="width: 42px; height: 42px; border-radius: 50%; flex: none; background: conic-gradient(from 0deg, #B8913A, #F3DE9C, #B8913A, #8E6B20, #E8CB7A, #B8913A)"></span><span style="{MONO}; font-size: 10.5px; letter-spacing: .08em; color: #CFC6AE; line-height: 1.5">CERTIFICATE CR-2026-0412<br>CLAIMED ONCE · ON THE REGISTRY</span></div>'
    promise={'console':'Fund portfolios of upcoming service.','workforce':"Your people's service, confirmed by the community.",'data':'Every number traced. Ledger built in.','cert':'Proof for your reporting. Recognition on ours.'}
    def card(k):
        p=P[k]
        return f'''<div class="rv ex-cell"><a href="#{k}" class="ex-card" style="position: relative; overflow: hidden; display: flex; flex-direction: column; gap: 22px; min-height: 420px; padding: clamp(22px, 2.4vw, 32px); border-radius: 28px; text-decoration: none; color: {p["fg"]}; background: radial-gradient(90% 90% at 100% 0%, {p["acc"]}33 0%, {p["acc"]}00 60%), linear-gradient(160deg, {p["bg"]}, {p["bg2"]}); border: 1px solid {p["acc"]}55">
<div style="display: flex; justify-content: space-between; align-items: flex-start"><span style="{MONO}; font-size: 14px; letter-spacing: .12em; color: {p["sub"]}">{p["n"]}</span><span class="ex-glyph" style="width: 60px; height: 60px; border-radius: 18px; display: inline-flex; align-items: center; justify-content: center; background: {p["acc"]}22; border: 1px solid {p["acc"]}66">{glyph(k,p["acct"],32)}</span></div>
<div class="ex-mini" aria-hidden="true" style="display: flex; flex-direction: column; gap: 8px; flex: 1; justify-content: center">{mini(k)}</div>
<div style="display: flex; flex-direction: column; gap: 8px"><span class="serif" style="font-size: clamp(32px, 2.8vw, 46px); line-height: 1; letter-spacing: -.02em">{p["name"]}</span><span style="display: flex; justify-content: space-between; align-items: center; gap: 12px; font-size: 17px; line-height: 1.4; color: {p["sub"]}"><span>{promise[k]}</span><span class="ex-arrow" style="font-size: 20px; color: {p["acct"]}; flex: none">↓</span></span></div>
</a></div>'''
    stops=[('ON COMMITMENT','console','Fund portfolios.','See each portfolio’s nonprofits, dates and capacity before you commit. You can also adopt a limited number of Shares already confirmed.'),
           ('CONTINUOUSLY','console','Service is confirmed and granted.','Nonprofits confirm who served. Each Share lands in your account.'),
           ('EACH QUARTER','data','Report from the record.','Export for the board or ESG filings. Ledger flags what’s behind.'),
           ('AT PERIOD CLOSE','cert','Claim and certify.','A certificate on the Registry. Recognition on your Partner Profile.')]
    def stop(i,t,k,h,d):
        p=P[k]
        return f'''<div class="sn-stop rv" style="--acc: {p["acc"]}">
<span class="sn-pin" aria-hidden="true"><span></span></span>
<span class="sn-when">{t}</span>
<span class="serif sn-h">{h}</span>
<span class="sn-d">{d}</span>
<a href="#{k}" class="sn-chip"><span class="sn-dot"></span>{p["name"]}</a>
</div>'''
    suite=f'''<!-- What happens on The Exchange (member's view, one cycle) -->
<div id="suite" style="padding: clamp(80px, 8vw, 140px) {PAD} clamp(72px, 7vw, 120px); background: #FFFFFF">
<div style="max-width: 1480px; margin: 0 auto; display: flex; flex-direction: column; gap: 52px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap"><h2 class="serif" style="margin: 0; font-size: clamp(44px, 5vw, 84px); line-height: .95; font-weight: 400; letter-spacing: -.03em; color: {INK}">What happens<br><span style="font-style: italic; color: #3F6F12">on The Exchange.</span></h2><p style="margin: 0; font-size: 19px; line-height: 1.5; color: {MUTE}; max-width: 440px">One cycle, from commitment to certificate. Every step is recorded.</p></div>
<div class="sn rv"><div class="sn-rail" aria-hidden="true"><span class="sn-fill"></span></div><div class="sn-stops">{"".join(stop(i,*x) for i,x in enumerate(stops))}</div></div>
</div></div>'''
    # ---------- STICKY PRODUCT BAR ----------
    pbar=f'''<nav class="ex-pbar" aria-label="Products on this page"><div class="ex-pbar-in">{"".join(f'<a href="#{k}" class="pb-item" data-k="{k}" style="--acc: {P[k]["acc"]}"><span class="pb-dot"></span><span class="pb-n">{P[k]["n"]}</span><span class="pb-name">{P[k]["name"]}</span></a>' for k in ORDER)}<a href="#pricing" class="pb-cta">Pricing →</a></div></nav>'''

    # ---------- DEEP DIVES ----------
    def caps(k,items):
        p=P[k]
        return '<div style="display: flex; flex-direction: column">'+''.join(f'<div class="cap-row" style="display: grid; grid-template-columns: 160px minmax(0, 1fr); gap: 16px; padding: 14px 0; border-top: 1px solid {p["acc"]}40; align-items: baseline"><span style="{MONO}; font-size: 12px; letter-spacing: .1em; color: {p["acct"]}">{a}</span><span style="font-size: 17px; line-height: 1.45; color: {p["fg"]}">{b}</span></div>' for a,b in items)+'</div>'
    def dive(k,h2,items,art,chip,extra=''):
        p=P[k]
        return f'''<!-- {p["n"]} {p["name"]} -->
<section id="{k}" class="ex-dive" style="position: relative; overflow: clip; padding: clamp(96px, 8vw, 150px) {PAD} clamp(80px, 8vw, 140px); background: radial-gradient(70% 80% at 100% 50%, {p["acc"]}26 0%, {p["acc"]}00 60%), linear-gradient(180deg, {p["bg"]}, {p["bg2"]}); color: {p["fg"]}">
<div class="ex-bignum" aria-hidden="true" style="color: {p["acc"]}">{p["n"]}</div>
<div style="position: relative; max-width: 1480px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: clamp(40px, 6vw, 112px); align-items: center">
<div class="rv" style="flex: 1 1 440px; min-width: 0; max-width: 580px; display: flex; flex-direction: column; gap: 22px">
<div style="display: flex; align-items: center; gap: 14px"><span style="width: 56px; height: 56px; border-radius: 16px; display: inline-flex; align-items: center; justify-content: center; background: {p["acc"]}22; border: 1px solid {p["acc"]}66">{glyph(k,p["acct"],30)}</span><span style="{MONO}; font-size: 13px; letter-spacing: .14em; color: {p["sub"]}">{p["n"]} · {p["name"].upper()}</span></div>
<h2 class="serif" style="margin: 0; font-size: clamp(40px, 4.4vw, 72px); line-height: 1; font-weight: 400; letter-spacing: -.03em">{h2}</h2>
{caps(k,items)}
<div style="display: flex; gap: 14px 20px; align-items: center; flex-wrap: wrap"><span style="font-size: 14px; color: {p["sub"]}; border: 1px solid {p["acc"]}66; border-radius: 999px; padding: 8px 14px">{chip}</span>{extra}</div>
</div>
<div class="rv rv-art" style="flex: 1 1 520px; min-width: 0; display: flex; justify-content: center">{art}</div>
</div></section>'''

    # 01 console: portfolio browser
    def pf(name,hosts,shares,w,status,primary,cause):
        btn=(f'<span style="background: #1B3A1E; color: #F4F8EA; font-size: 13px; font-weight: 600; padding: 8px 14px; border-radius: 8px; white-space: nowrap">Fund</span>' if primary else
             f'<span style="border: 1px solid #C7D9A8; color: #4F6347; font-size: 13px; font-weight: 500; padding: 7px 12px; border-radius: 8px; white-space: nowrap">{"Join waitlist" if w>=100 else "View"}</span>')
        return f'''<div style="background: #FFFFFF; border: 1px solid {"#8EB936" if primary else "#DCE8C6"}; border-radius: 16px; padding: 16px 18px; display: flex; flex-direction: column; gap: 10px; {"box-shadow: 0 14px 30px rgba(63,111,18,.16);" if primary else ""}">
<div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 12px"><div style="display: flex; flex-direction: column; gap: 3px; min-width: 0"><span style="{MONO}; font-size: 10.5px; letter-spacing: .12em; color: #3F6F12">{cause}</span><span class="serif" style="font-size: 22px; line-height: 1.1; color: #1B3A1E">{name}</span><span style="font-size: 13px; color: #4F6347">{hosts} · about {shares} Shares · Q2 2027</span></div>{btn}</div>
<div style="height: 8px; border-radius: 999px; background: #E9F1DA; overflow: hidden"><span class="ex-bar" style="display: block; height: 100%; width: {w}%; background: linear-gradient(90deg, #8EB936, #3F6F12); border-radius: 999px"></span></div>
<span style="{MONO}; font-size: 11px; letter-spacing: .06em; color: #4F6347">{status}</span>
</div>'''
    console_art=f'''<div class="ex-float" style="position: relative; width: 100%; max-width: 620px">
<div style="background: #FBFDF6; border: 1px solid #DCE8C6; border-radius: 22px; overflow: hidden; box-shadow: 0 50px 100px rgba(27,58,30,.22)">
<div style="display: flex; align-items: center; gap: 8px; padding: 12px 16px; border-bottom: 1px solid #DCE8C6; {MONO}; font-size: 12px; color: #6B7F62"><span style="width: 9px; height: 9px; border-radius: 50%; background: #DCE8C6"></span><span style="width: 9px; height: 9px; border-radius: 50%; background: #DCE8C6"></span><span style="width: 9px; height: 9px; border-radius: 50%; background: #DCE8C6"></span><span style="margin-left: 8px">console / portfolios</span></div>
<div style="padding: 18px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; gap: 8px; flex-wrap: wrap">{"".join(f'<span style="font-size: 12.5px; padding: 6px 11px; border-radius: 999px; {s}">{t}</span>' for t,s in [('All causes','background: #1B3A1E; color: #F4F8EA'),('Legal aid','border: 1px solid #C7D9A8; color: #4F6347'),('Food security','border: 1px solid #C7D9A8; color: #4F6347'),('Neighborhood ▾','border: 1px solid #C7D9A8; color: #4F6347')])}</div>
{pf('Legal Access','Northside Legal Aid + 2 hosts',120,64,'64% FUNDED · FILLS IN ABOUT 6 WEEKS',True,'LEGAL AID')}
{pf('Food Security, Northeast','4 hosts',200,100,'FULLY FUNDED · WAITLIST OPEN',False,'FOOD SECURITY')}
{pf('Street Trees','Greenway Tree Corps',60,22,'22% FUNDED · FILLS IN ABOUT 10 WEEKS',False,'ENVIRONMENT')}
</div></div>
<div class="ex-toast" style="position: absolute; right: -14px; bottom: -24px; display: flex; gap: 10px; align-items: center; background: #1B3A1E; color: #F4F8EA; border-radius: 14px; padding: 12px 14px; box-shadow: 0 20px 40px rgba(15,35,17,.35); max-width: 290px">{chk("#8EB936","#1B3A1E",28)}<span style="font-size: 13px; line-height: 1.35"><strong style="font-weight: 600">12 Shares confirmed</strong><br><span style="color: #C7D9A8">Legal Access · Northside Legal Aid</span></span></div>
</div>'''

    # 02 workforce: roster
    def wr(init,act,meta,by,ok=True):
        st=(f'<span style="display: inline-flex; align-items: center; gap: 8px; font-size: 12.5px; color: #C9D8C2">{chk(LIME,G,20)}<span class="wr-by">Confirmed by {by}</span></span>' if ok else
            f'<span style="display: inline-flex; align-items: center; gap: 8px; font-size: 12.5px; color: #9FB397"><span class="ex-spin"></span><span class="wr-by">Awaiting {by}</span></span>')
        return f'<div class="wr-row" style="display: grid; grid-template-columns: 40px minmax(0, 1fr) auto; gap: 12px; align-items: center; padding: 13px 16px; border-top: 1px solid rgba(255,255,255,.08)"><span style="width: 40px; height: 40px; border-radius: 12px; background: rgba(215,223,35,.14); color: {LIME}; font-weight: 600; font-size: 13px; display: inline-flex; align-items: center; justify-content: center">{init}</span><span style="display: flex; flex-direction: column; min-width: 0"><span class="ell" style="font-size: 15px; color: #FFFFFF">{act}</span><span style="{MONO}; font-size: 11px; color: #9FB397">{meta}</span></span>{st}</div>'
    workforce_art=f'''<div class="ex-float" style="position: relative; width: 100%; max-width: 620px">
<div style="background: #0B1A0D; border: 1px solid rgba(255,255,255,.12); border-radius: 22px; overflow: hidden; box-shadow: 0 50px 100px rgba(0,0,0,.45)">
<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 16px; border-bottom: 1px solid rgba(255,255,255,.08)"><span style="display: flex; flex-direction: column"><span class="serif" style="font-size: 22px; color: #FFFFFF">Harbor &amp; Pine LLP</span><span style="font-size: 12.5px; color: #9FB397">Pro bono, health outreach and team days · 2027</span></span><span style="{MONO}; font-size: 11px; color: #9FB397">SAMPLE</span></div>
{wr('JM','Tenant clinic','PRO BONO · 6.5 HRS','Northside Legal Aid')}
{wr('RS','Record-clearing day','PRO BONO · 4 HRS','Eastside Legal Center')}
{wr('9','Blood pressure screening','HEALTH OUTREACH · 9 CLINICIANS','Riverside Health Collective')}
{wr('18','Pantry shift, Legal Access portfolio','TEAM DAY · 18 PEOPLE','Riverside Food',False)}
<div style="display: flex; justify-content: space-between; align-items: center; padding: 14px 16px; background: rgba(215,223,35,.08); border-top: 1px solid rgba(255,255,255,.08); {MONO}; font-size: 12px; letter-spacing: .06em; color: #C9D8C2"><span>SUPPORTED THIS YEAR</span><span class="num" style="font-size: 22px; color: {LIME}; font-family: Inter, system-ui, sans-serif">38 Shares</span></div>
</div>
<div class="ex-toast2" style="position: absolute; left: -16px; bottom: -22px; display: flex; gap: 10px; align-items: center; background: #FFFFFF; color: {INK}; border-radius: 14px; padding: 11px 14px; box-shadow: 0 20px 40px rgba(0,0,0,.35)"><span style="{MONO}; font-size: 11px; background: #EEF5E1; color: #3F6F12; padding: 4px 7px; border-radius: 6px">CSV</span><span style="font-size: 13px">Hours imported from firm records</span></div>
</div>'''

    # 03 data: dashboard + Ledger
    qs=[('Q1',30,14),('Q2',52,22),('Q3',46,30),('Q4',78,38)]
    chart=''.join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 8px; flex: 1"><div style="display: flex; gap: 5px; align-items: flex-end; height: 150px"><span class="ex-barv" style="width: 18px; height: {a}%; background: linear-gradient(180deg, #D7DF23, #8EB936); border-radius: 4px 4px 0 0"></span><span class="ex-barv" style="width: 18px; height: {b}%; background: rgba(242,247,234,.5); border-radius: 4px 4px 0 0"></span></div><span style="{MONO}; font-size: 11px; color: #A9BBA2">{q}</span></div>' for q,a,b in qs)
    data_art=f'''<div class="ex-float dt-wrap" style="position: relative; width: 100%; max-width: 640px; padding-bottom: 200px">
<div style="background: #0F2311; border: 1px solid rgba(215,223,35,.22); border-radius: 22px; overflow: hidden; box-shadow: 0 50px 100px rgba(0,0,0,.5)">
<div style="display: flex; align-items: center; gap: 8px; padding: 12px 16px; border-bottom: 1px solid rgba(255,255,255,.08); {MONO}; font-size: 12px; color: #A9BBA2"><span style="width: 9px; height: 9px; border-radius: 50%; background: #2E4A31"></span><span style="width: 9px; height: 9px; border-radius: 50%; background: #2E4A31"></span><span style="width: 9px; height: 9px; border-radius: 50%; background: #2E4A31"></span><span style="margin-left: 8px">impact-data / keystone-mutual / 2026</span></div>
<div style="padding: 18px; display: flex; flex-direction: column; gap: 16px">
<div class="dt-kpis" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">{"".join(f'<div style="border: 1px solid rgba(255,255,255,.1); border-radius: 12px; padding: 11px 13px"><div style="{MONO}; font-size: 10.5px; letter-spacing: .08em; color: {c}">{l}</div><div class="num" style="font-size: 26px; color: #FFFFFF">{v}</div></div>' for l,v,c in [('FUNDED','146 Shares','#D7DF23'),('SUPPORTED','38 Shares','#E6EEE1'),('NONPROFITS','12','#A9BBA2')])}</div>
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 12.5px; color: #A9BBA2"><span style="display: inline-flex; gap: 14px"><span><span style="display: inline-block; width: 9px; height: 9px; border-radius: 2px; background: #D7DF23; margin-right: 6px"></span>Funded</span><span><span style="display: inline-block; width: 9px; height: 9px; border-radius: 2px; background: rgba(242,247,234,.5); margin-right: 6px"></span>Supported</span></span><span style="{MONO}; font-size: 10.5px">REPORTED SEPARATELY</span></div>
<div style="display: flex; gap: 8px; padding: 0 8px; border-bottom: 1px solid rgba(255,255,255,.12)">{chart}</div>
<div style="display: flex; gap: 10px; flex-wrap: wrap">{"".join(f'<span style="{MONO}; font-size: 11px; color: #A9BBA2; border: 1px solid rgba(255,255,255,.12); border-radius: 8px; padding: 6px 9px">{t}</span>' for t in ['EXPORT · ANNUAL REPORT','EXPORT · CSV','AUDIT TRAIL'])}</div>
</div></div>
<div class="ld-panel" style="position: absolute; right: -18px; bottom: 0; width: min(400px, 86%); background: #F7F9F3; color: #0B1A0D; border-radius: 18px; box-shadow: 0 30px 60px rgba(0,0,0,.45); overflow: hidden">
<div style="display: flex; align-items: center; gap: 10px; padding: 11px 14px; background: #0B1A0D; color: #F2F7EA"><span style="width: 26px; height: 26px; border-radius: 8px; background: rgba(215,223,35,.18); display: inline-flex; align-items: center; justify-content: center">{glyph("ledger","#D7DF23",16)}</span><span style="font-size: 13px; font-weight: 600">Ledger</span><span style="{MONO}; font-size: 10px; color: #D7DF23; margin-left: auto"><span class="ex-live" style="display: inline-block; width: 6px; height: 6px; border-radius: 50%; background: #D7DF23; margin-right: 6px; vertical-align: middle"></span>GROUNDED IN YOUR RECORDS</span></div>
<div style="padding: 14px; display: flex; flex-direction: column; gap: 10px">
<span style="align-self: flex-end; background: #0B1A0D; color: #F2F7EA; font-size: 13px; padding: 8px 12px; border-radius: 12px 12px 2px 12px">Where should our next $50K go?</span>
<span style="font-size: 13.5px; line-height: 1.45">Legal Access fills fastest: 3 hosts, about 6 weeks. Two of your attorneys match its clinics.<span class="ld-caret"></span></span>
<span style="display: flex; gap: 6px; flex-wrap: wrap">{"".join(f'<span style="{MONO}; font-size: 10.5px; background: #EEF5E1; color: #3F6F12; padding: 4px 7px; border-radius: 6px">{t}</span>' for t in ['GS-2604-0812','PORTFOLIO LA-27','+11 RECORDS'])}</span>
<span style="display: flex; gap: 8px"><span style="background: #0B1A0D; color: #FFFFFF; font-size: 12.5px; font-weight: 600; padding: 7px 12px; border-radius: 8px">Review</span><span style="border: 1px solid #D5DFC9; font-size: 12.5px; padding: 6px 11px; border-radius: 8px">Draft a memo</span></span>
</div></div>
</div>'''

    # 04 cert & profile: stage
    cert_art=f'''<div class="sp-stage" style="position: relative; width: 100%; max-width: 640px; height: 560px">
<div class="sp-cone" aria-hidden="true"></div>
<div class="ct-card" style="position: absolute; left: 0; top: 30px; width: 62%; background: #FFFDF7; border-radius: 8px; padding: 10px; box-shadow: 0 40px 80px rgba(0,0,0,.55); transform: rotate(-4deg)">
<div style="border: 2px solid #152016; border-radius: 5px; padding: 5px; background: repeating-linear-gradient(45deg, rgba(184,145,58,.18) 0 2px, transparent 2px 7px), repeating-linear-gradient(-45deg, rgba(21,32,22,.10) 0 1px, transparent 1px 6px)">
<div style="background: #FFFDF7; border: 1px solid #C9B98A; border-radius: 3px; padding: 20px 18px; display: flex; flex-direction: column; gap: 10px; align-items: center; text-align: center; color: #152016">
<span style="{MONO}; font-size: 10px; letter-spacing: .2em; color: #8A6A1F">CERTIFICATE OF RETIREMENT</span>
<span class="serif" style="font-size: 24px; line-height: 1.1">Keystone Mutual</span>
<span class="serif" style="font-size: 14px; line-height: 1.45; font-style: italic; color: #2E3A2A">funded 146 Shares of new service with 12 nonprofits in 2026.</span>
<span class="ct-seal" style="width: 64px; height: 64px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; background: conic-gradient(from 0deg, #B8913A, #F3DE9C, #B8913A, #8E6B20, #E8CB7A, #B8913A); box-shadow: 0 6px 14px rgba(142,107,32,.4)"><span style="width: 46px; height: 46px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #F6E7B6, #C9A44C 70%); display: inline-flex; align-items: center; justify-content: center">{glyph("shares","#5B4313",22)}</span></span>
<span style="{MONO}; font-size: 9.5px; letter-spacing: .08em; color: #55604E">CR-2026-0412 · CLAIMED ONCE · THE REGISTRY</span>
</div></div></div>
<div class="pf-card" style="position: absolute; right: 0; bottom: 10px; width: 60%; background: #FFF8E6; color: #1A1A12; border-radius: 18px; overflow: hidden; box-shadow: 0 40px 80px rgba(0,0,0,.6); transform: rotate(2deg)">
<img src="{link('IMG1')}" alt="Partners and nonprofits at a Germination Project gala" style="display: block; width: 100%; height: 110px; object-fit: cover">
<div style="padding: 0 16px 16px; display: flex; flex-direction: column; gap: 10px">
<div style="display: flex; align-items: flex-end; gap: 12px; margin-top: -26px"><span style="width: 54px; height: 54px; border-radius: 14px; background: #1A1A12; color: #FFD978; font-weight: 700; display: inline-flex; align-items: center; justify-content: center; border: 3px solid #FFF8E6; flex: none">KM</span><span style="{MONO}; font-size: 10px; letter-spacing: .12em; background: #1A1A12; color: #FFD978; padding: 4px 8px; border-radius: 6px; margin-bottom: 4px">FOUNDING PARTNER</span></div>
<span style="display: flex; flex-direction: column"><span class="serif" style="font-size: 22px">Keystone Mutual</span><span style="font-size: 12px; color: #6E6650">Partner Profile on Spotlight</span></span>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; padding: 10px 0; border-top: 1px solid #E8DDBF; border-bottom: 1px solid #E8DDBF">{"".join(f'<span style="display: flex; flex-direction: column"><span class="num" style="font-size: 20px">{v}</span><span style="font-size: 10.5px; color: #6E6650; line-height: 1.25">{l}</span></span>' for v,l in [('146','Shares funded'),('38','Shares served'),('12','nonprofits')])}</div>
<span style="font-size: 13px; line-height: 1.4"><span style="{MONO}; font-size: 9.5px; letter-spacing: .12em; color: #9A7A2B; display: block; margin-bottom: 3px">FEATURED · OPT-IN</span>A Saturday tenant clinic, staffed by its legal team.</span>
</div></div>
</div>'''

    workforce_band=f'''<!-- Add-on: Workforce Service -->
<section id="workforce" class="ex-dive wf-band" style="position: relative; overflow: clip; padding: clamp(72px, 7vw, 120px) {PAD}; background: linear-gradient(180deg, #1B3A1E, #0F2311); color: #FFFFFF">
<div style="position: relative; max-width: 1480px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: clamp(40px, 6vw, 112px); align-items: center">
<div class="rv" style="flex: 1 1 420px; min-width: 0; max-width: 560px; display: flex; flex-direction: column; gap: 18px">
<span style="{MONO}; font-size: 13px; letter-spacing: .14em; color: #D7DF23">ALSO IN MEMBERSHIP · WORKFORCE SERVICE</span>
<h2 class="serif" style="margin: 0; font-size: clamp(34px, 3.4vw, 54px); line-height: 1.02; font-weight: 400; letter-spacing: -.02em">Employees can serve too.</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.55; color: #C9D8C2">Sign-ups, pro bono and outreach hours, and team days, confirmed by the organization served.</p>
<span style="align-self: flex-start; font-size: 14px; color: #C9D8C2; border: 1px solid rgba(215,223,35,.4); border-radius: 999px; padding: 8px 14px">Your claim · <strong style="font-weight: 600; color: #FFFFFF">“Our employees served 38 Shares.”</strong></span>
</div>
<div class="rv rv-art" style="flex: 1 1 460px; min-width: 0; display: flex; justify-content: center"><div style="width: 100%; max-width: 560px">{workforce_art}</div></div>
</div></section>'''
    LINKC=lambda c,u: f'font-size: 16px; font-weight: 600; color: {c}; text-decoration: none; border-bottom: 2px solid {u}; padding-bottom: 2px; white-space: nowrap'
    dives=f'<div class="ex-dives">{pbar}\n'+'\n'.join(x for x in [
      dive('console','Fund new service where it happens.',[('PORTFOLIOS','Planned service by cause and region.'),('PAY PER SHARE','Billed as nonprofits confirm the work.'),('REAL CAPACITY','Each portfolio sells only what its hosts can run.')],console_art,'Your claim · <strong style="font-weight: 600">“We funded 146 Shares of new service.”</strong>'),
      # moved below as an add-on band
      dive('data','Know every number. <span style="font-style: italic; color: #D7DF23">Ask Ledger the rest.</span>',[('DASHBOARDS','Funded and supported, by team, office and period.'),('AUDIT TRAIL','Every number traces to a Share and who confirmed it.'),('LEDGER','Recommendations and insights, grounded in your records.')],data_art,'Ledger by Germination, built in'),
      dive('cert','Proof you can publish. <span style="font-style: italic; color: #FFD978">Recognition you earn.</span>',[('CERTIFICATES','Claimed once, with approved wording, on the public Registry.'),('PROFILE',"Your company's page on Spotlight."),('TIER','Earned by what you fund. Never bought.')],cert_art,'Proof for your reporting. Recognition on ours.',f'<a href="{link("spotlight")}" style="{LINKC("#FFF8E6","#FFD978")}">See the Spotlight →</a>'),
      dive('workforce','Employees can serve <span style="font-style: italic; color: #D7DF23">too.</span>',[('PRO BONO','Hours from your own records, confirmed by the organization served.'),('HEALTH OUTREACH','Screenings and clinics, confirmed on site.'),('TEAM DAYS','Send teams to the portfolios you fund.')],workforce_art,'Your claim · <strong style="font-weight: 600">“Our employees served 38 Shares.”</strong>'),
    ] if x)+'\n</div>'

    # ---------- OPEN TO EVERYONE ----------
    layers=[('registry','The Registry','Look up any Share, who confirmed it and who funded it.','#2E5A33','#D7DF23',link('registry')),
            ('ledger','Ledger by Germination','Our AI agent measures every act and flags anything odd for a person.','#24492A','#B9D36A',link('ledger')),
            ('shares','Shares','The standard unit of civic service.','#1B3A1E','#8EB936',link('shares'))]
    plates=''.join(f'<div class="fd-plate fd-p{i}" style="background: linear-gradient(135deg, {c1}, #0F2311); border: 1px solid {c2}88; box-shadow: 0 30px 60px rgba(0,0,0,.35)"><span class="fd-glyph">{glyph(k,c2,64)}</span></div>' for i,(k,n,d,c1,c2,h) in enumerate(layers))
    labels=''.join(f'<div class="rv" style="display: grid; grid-template-columns: 54px minmax(0, 1fr); gap: 16px; padding: 22px 0; border-top: 1px solid rgba(255,255,255,.12)"><span style="width: 54px; height: 54px; border-radius: 14px; display: inline-flex; align-items: center; justify-content: center; background: rgba(255,255,255,.06); border: 1px solid {c2}66">{glyph(k,c2,28)}</span><div style="display: flex; flex-direction: column; gap: 6px"><span class="serif" style="font-size: 28px; color: #FFFFFF">{n}</span><span style="font-size: 16px; line-height: 1.5; color: #C9D8C2">{d}</span><a href="{h}" style="{LINKC("#FFFFFF","#D7DF23")}; align-self: flex-start; margin-top: 4px">Learn more →</a></div></div>' for (k,n,d,c1,c2,h) in layers)
    openall=f'''<!-- Open to everyone -->
<div style="position: relative; overflow: clip; padding: clamp(80px, 8vw, 140px) {PAD}; background: radial-gradient(60% 70% at 25% 55%, rgba(142,185,54,.22) 0%, rgba(142,185,54,0) 60%), #0B1A0D; color: #FFFFFF">
<div class="ex-grid-bg" aria-hidden="true"></div>
<div style="position: relative; max-width: 1480px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: clamp(40px, 6vw, 112px); align-items: center">
<div class="fd-stack" aria-hidden="true">{plates}</div>
<div style="flex: 1 1 460px; min-width: 0; max-width: 620px; display: flex; flex-direction: column; gap: 10px">
<span class="rv" style="{MONO}; font-size: 13px; letter-spacing: .16em; color: {LIME}">UNDERNEATH THE EXCHANGE</span>
<h2 class="serif rv" style="margin: 0 0 14px; font-size: clamp(40px, 4.4vw, 72px); line-height: 1; font-weight: 400; letter-spacing: -.03em">Open to <span style="font-style: italic; color: {LIME}">everyone.</span></h2>
{labels}
<p class="rv" style="margin: 8px 0 0; padding-top: 18px; border-top: 1px solid rgba(255,255,255,.12); font-size: 16px; line-height: 1.5; color: #C9D8C2">Spotlight is open too. <a href="{link("spotlight")}" style="color: #FFFFFF; font-weight: 600">See the Spotlight →</a></p>
</div>
</div></div>'''

    # ---------- PRICING ----------
    def ticket(k,label,price,lines,bg,fg,acc):
        return f'''<div class="rv tk-cell"><div class="tk" style="position: relative; display: flex; flex-direction: column; background: {bg}; color: {fg}; border-radius: 20px; overflow: hidden; box-shadow: 0 24px 50px rgba(21,32,22,.12)">
<div style="padding: 26px 26px 20px; display: flex; flex-direction: column; gap: 12px"><span style="display: flex; justify-content: space-between; align-items: center"><span style="{MONO}; font-size: 12px; letter-spacing: .14em; color: {acc}">{label}</span>{glyph(k,acc,26)}</span><span class="serif" style="font-size: 34px; line-height: 1.05">{price}</span></div>
<div style="position: relative; flex: 1; padding: 20px 26px 26px; border-top: 2px dashed {acc}66; display: flex; flex-direction: column; gap: 9px; font-size: 15px; line-height: 1.45">{"".join(f"<span>{x}</span>" for x in lines)}<span aria-hidden="true" style="position: absolute; left: -12px; top: -12px; width: 22px; height: 22px; border-radius: 50%; background: #F7F9F3"></span><span aria-hidden="true" style="position: absolute; right: -12px; top: -12px; width: 22px; height: 22px; border-radius: 50%; background: #F7F9F3"></span></div>
</div></div>'''
    pricing=f'''<!-- What membership costs -->
<div id="pricing" style="padding: clamp(80px, 8vw, 140px) {PAD}; background: #F7F9F3">
<div style="max-width: 1480px; margin: 0 auto; display: flex; flex-direction: column; gap: 40px">
<div class="rv" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; flex-wrap: wrap"><div style="display: flex; flex-direction: column; gap: 14px; max-width: 760px"><h2 class="serif" style="margin: 0; font-size: clamp(40px, 4.4vw, 72px); line-height: 1; font-weight: 400; letter-spacing: -.03em; color: {INK}">What membership costs.</h2><p class="serif" style="margin: 0; font-size: clamp(20px, 1.7vw, 25px); line-height: 1.35; font-style: italic; color: #3F6F12">Volunteers are recognized for the service they give. Nonprofits for the service they host. Companies for the service they fund.</p><p style="margin: 0; font-size: 17px; color: {MUTE}">Nonprofits and volunteers never pay.</p></div><a href="{link("pricing")}" class="btn-lime" style="font-size: 16px; padding: 15px 22px">See full pricing →</a></div>
<div class="ex-pay" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px">
{ticket('workforce','MEMBERSHIP','From $15,000<span class="tk-per"> / year</span>',['Partner Console','Impact Data, with Ledger','Certificates &amp; Partner Profile','Workforce Service','Invitations to the annual gala'],'#0F2311','#FFFFFF',LIME)}
{ticket('console','FUNDING','$150<span class="tk-per"> / Share</span>',['Any amount from $7,500 a year','Granted to the host nonprofit for each confirmed Share','Billed only as nonprofits confirm the work'],'#F4F8EA','#1B3A1E','#3F6F12')}
{ticket('cert','ADD-ONS','Priced by event',['Access to select events','Gala tables and sponsorship','A hosted service day for your employees'],'#0A0C09','#FFF8E6','#FFD978')}
</div>
<p class="rv" style="margin: 0; font-size: 13.5px; line-height: 1.5; color: {MUTE}; max-width: 980px">Members can also adopt Shares already confirmed this year or last, so reports aren’t empty while new service fills. Adoption is capped for each partner relative to the Shares it funds, priced below funding, and reported on its own line.</p>
</div></div>'''

    cta=f'''<!-- CTA -->
<div style="position: relative; overflow: clip; padding: clamp(80px, 8vw, 140px) {PAD}; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.35) 0%, rgba(215,223,35,0) 60%), {G}; color: #FFFFFF; text-align: center">
<div class="rv" style="max-width: 900px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span style="{MONO}; font-size: 13px; letter-spacing: .16em; color: {LIME}">2027 FOUNDING PARTNERS</span>
<h2 class="serif" style="margin: 0; font-size: clamp(40px, 5vw, 84px); line-height: .98; font-weight: 400; letter-spacing: -.03em">Bring your company onto <span style="font-style: italic; color: {LIME}">The Exchange.</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("demo")}" class="btn-lime" style="font-size: 16px; padding: 15px 22px">Book a demo</a><a href="{link("pricing")}" class="btn-line-dark" style="font-size: 16px; padding: 14px 21px">See pricing</a></div>
</div></div>'''
    footer=f'''<!-- Footer (compact) -->
<div style="padding: 32px {PAD}; background: #0B1A0D; font-size: 14px; color: #9FB397">
<div style="max-width: 1480px; margin: 0 auto; display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap"><span>© 2026 Germination Shares. Shares are provisional during the pilot. Sample data shown.</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{"".join(f'<a href="{h}" style="color: #9FB397; text-decoration: none">{t}</a>' for t,h in [('Home',HOME),('The Exchange',EXC),('Shares',link('shares')),('Spotlight',HOME+'#spotlight'),('Pricing',HOME+'#partners'),('FAQ',link('faq'))])}</span></div>
</div>'''
    return f'<div class="ex-root" style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #FFFFFF; width: 100%; overflow-x: clip">\n'+'\n\n'.join([header,hero,access,suite,dives,openall,pricing,cta,footer])+'\n</div>'

CSS=NAV_CSS+open(HERE+'/exchange3.css').read()
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;1,8..60,400&amp;family=Inter:wght@400;500;600&amp;family=IBM+Plex+Mono:wght@400;500&amp;display=swap" rel="stylesheet">'
web_logo=re.search(r'src="(data:image/svg\+xml;base64,[^"]+)"',open(SITE+'/index.html',encoding='utf-8').read()).group(1)
board_link=lambda n:{'LOGO':'/_blob/d143b2e1b188841cabae9f68adeb03a7','IMG1':'/_blob/01ac791f3f870e6c60ca5e5dd6305fab','home':'Main.dc.html','exchange':'Exchange.dc.html','shares':'Shares.dc.html','ledger':'Ledger.dc.html','registry':'Registry.dc.html','law':'LawFirms.dc.html','health':'HealthSystems.dc.html','nonprofits':'Nonprofits.dc.html','volunteers':'Volunteers.dc.html','corp':'CorporateGiving.dc.html','spotlight':'Spotlight.dc.html','pricing':'Pricing.dc.html','about':'About.dc.html','faq':'FAQ.dc.html','demo':'Demo.dc.html','join':'Join.dc.html','top':'Main.dc.html'}[n]
web_link=lambda n:{'LOGO':web_logo,'IMG1':'images/gala-ballroom.jpg','home':'index.html','exchange':'exchange.html','shares':'shares.html','ledger':'ledger.html','registry':'registry.html','law':'law-firms.html','health':'health-systems.html','nonprofits':'nonprofits.html','volunteers':'volunteers.html','corp':'corporate-giving.html','spotlight':'spotlight.html','pricing':'pricing.html','about':'about.html','faq':'faq.html','demo':'demo.html','join':'join.html','top':'index.html'}[n]
JS=open(HERE+'/exchange3.js').read()+'\n'+NAV_JS
H=int(sys.argv[1]) if len(sys.argv)>1 else 7600
board=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The Exchange — Germination Shares</title>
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
<title>The Exchange — Germination Shares</title>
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
open(BOARD+'/Exchange.dc.html','w',encoding='utf-8').write(board)
open(SITE+'/exchange.html','w',encoding='utf-8').write(web)
print('written',len(board),len(web))
