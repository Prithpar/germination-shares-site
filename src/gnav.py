import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
"""Shared top menu for every page: compact vertical dropdowns, pinned to the top while scrolling.
theme='dark' (subpages on dark heroes) or 'light' (homepage). Pure HTML/CSS so it works on the board too."""
PRODUCTS=[('console','Partner Console','#8EB936'),('data','Impact Data','#D7DF23'),('cert','Certificates &amp; Profile','#FFD978'),('workforce','Workforce Service','#B9D36A')]

def gnav(link, theme='dark', current=None):
    HOME=link('home'); EXC=link('exchange'); LOGO=link('LOGO'); TOP=link('top')
    def item(t,d,h): return f'<a href="{h}" class="gn-item"><span class="gn-t">{t}</span><span class="gn-d">{d}</span></a>'
    plat_left=item('The Exchange','The membership for companies',EXC)+''.join(f'<a href="{EXC}#{k}" class="gn-sub"><span class="gn-dot" style="background: {c}"></span>{n}</a>' for k,n,c in PRODUCTS)
    try: SH=link('shares')
    except KeyError: SH=HOME+'#how'
    try: RG=link('registry')
    except KeyError: RG=HOME+'#trust'
    try: LG=link('ledger')
    except KeyError: LG=HOME+'#how'
    plat_right=item('Shares','The standard unit of verified service',SH)+item('Ledger by Germination','Our AI agent measures every act and flags anything odd',LG)+item('The Registry','Look up any Share on the public record',RG)
    def L(k,fb):
        try: return link(k)
        except KeyError: return fb
    sol=('<div class="gn-cols"><div><div class="gn-h">FOR COMPANIES</div>'+item('Corporate giving','Your own impact dashboard',L('corp',HOME+'#solutions'))+item('Law firms','Staffed pro bono, confirmed by legal aid',L('law',HOME+'#solutions'))+item('Health systems','Evidence for your next CHNA',L('health',HOME+'#solutions'))
         +'</div><div><div class="gn-h">JOIN FREE</div>'+item('Nonprofits','Turn hosted hours into grants',L('nonprofits',HOME+'#solutions'))+item('Volunteers','Confirmed hours, no signature chase',L('volunteers',HOME+'#solutions'))+'</div></div>')
    about=item('About &amp; founders','Who we are',L("about",HOME+'#founders'))+item('FAQ','Common questions',L("faq",HOME+'#faq'))
    caret='<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true" class="gn-caret"><path d="M1.5 3.5L5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"></path></svg>'
    def dd(label,inner,key,wide=False):
        cur=' cur' if current==key else ''
        return f'<div class="gn-dd"><button type="button" class="gn-top{cur}" aria-haspopup="true">{label}{caret}</button><div class="gn-panel{" wide" if wide else ""}"><div class="gn-card">{inner}</div></div></div>'
    plat_inner=f'<div class="gn-cols"><div><div class="gn-h">FOR COMPANIES</div>{plat_left}</div><div><div class="gn-h">OPEN TO EVERYONE</div>{plat_right}</div></div>'
    desk=(dd('Platform',plat_inner,'platform',True)+dd('Solutions',sol,'solutions',True)+
          f'<a href="{L("spotlight",HOME+"#spotlight")}" class="gn-top{" cur" if current=="spotlight" else ""}">Spotlight</a><a href="{L("pricing",HOME+"#partners")}" class="gn-top{" cur" if current=="pricing" else ""}">Pricing</a>'+dd('About',about,'about'))
    def mg(t,inner): return f'<details class="gn-mg"><summary>{t}</summary><div class="gn-ml">{inner}</div></details>'
    mobile=(f'<details class="gn-m"><summary aria-label="Open menu"><span class="gn-burger"><span></span><span></span><span></span></span>Menu</summary><div class="gn-mpanel">'
            +mg('Platform','<div class="gn-h">FOR COMPANIES</div>'+plat_left+'<div class="gn-h" style="margin-top: 10px">OPEN TO EVERYONE</div>'+plat_right)
            +mg('Solutions',sol)+f'<a href="{L("spotlight",HOME+"#spotlight")}" class="gn-mlink">Spotlight</a><a href="{L("pricing",HOME+"#partners")}" class="gn-mlink">Pricing</a>'+mg('About',about)
            +f'<div class="gn-mcta"><a href="{L("demo",HOME+"#cta")}" class="gn-btn gn-btn-lime">Book a demo</a><a href="{L("join",HOME+"#cta")}" class="gn-btn gn-btn-line">Join free</a><a href="{TOP}" class="gn-mlink" style="border: 0; text-align: center; font-weight: 500">Sign in</a></div></div></details>')
    logo_tile=('<span class="gn-logo-tile"><img src="%s" alt="Germination Shares home" style="height: 32px; width: auto"></span>' % LOGO) if theme=='dark' else ('<img src="%s" alt="Germination Shares home" style="height: 40px; width: auto">' % LOGO)
    return f'''<header class="gn gn-{theme}">
<div class="gn-in">
<a href="{TOP}" class="gn-brand">{logo_tile}<span style="display: flex; flex-direction: column; line-height: 1.05"><span class="serif" style="font-size: 20px">Germination</span><span class="gn-shares">SHARES</span></span></a>
<nav aria-label="Main" class="gn-desk">{desk}</nav>
<div class="gn-cta"><a href="{TOP}" class="gn-signin">Sign in</a><a href="{L("join",HOME+"#cta")}" class="gn-btn gn-btn-line">Join free</a><a href="{L("demo",HOME+"#cta")}" class="gn-btn gn-btn-lime">Book a demo</a></div>
{mobile}
</div></header>'''

NAV_CSS=r'''/* ---------- shared top menu (gn) ---------- */
.gn{position:sticky;top:0;z-index:60;padding:0 clamp(24px,4vw,72px);font-family:Inter,system-ui,sans-serif}
.gn-dark{background:rgba(11,26,13,.94);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.08);color:#FFFFFF}
.gn-light{background:rgba(255,255,255,.94);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom:1px solid #EEF1EA;color:#152016}
.gn-in{max-width:1600px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:12px 0;position:relative}
.gn-brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:inherit}
.gn-logo-tile{background:#FFFFFF;border-radius:10px;padding:4px 6px;display:inline-flex}
.gn-shares{font-size:11px;font-weight:600;letter-spacing:.24em}
.gn-dark .gn-shares{color:#D7DF23}.gn-light .gn-shares{color:#5E8F1E}
.gn-desk{display:flex;gap:2px;align-items:center}
.gn-top{display:inline-flex;align-items:center;gap:6px;background:transparent;border:0;cursor:pointer;font:500 14px Inter,system-ui,sans-serif;text-decoration:none;padding:9px 11px;border-radius:8px;transition:color .15s,background .15s}
.gn-dark .gn-top{color:#C9D8C2}.gn-light .gn-top{color:#2E3A2A}
.gn-dark .gn-top:hover,.gn-dark .gn-dd:hover>.gn-top,.gn-dark .gn-dd:focus-within>.gn-top{color:#FFFFFF;background:rgba(255,255,255,.08)}
.gn-light .gn-top:hover,.gn-light .gn-dd:hover>.gn-top,.gn-light .gn-dd:focus-within>.gn-top{color:#152016;background:#F2F6EC}
.gn-dark .gn-top.cur{color:#FFFFFF;font-weight:600}.gn-light .gn-top.cur{color:#152016;font-weight:600}
.gn-dd{position:relative}
.gn-caret{transition:transform .2s}
.gn-dd:hover .gn-caret,.gn-dd:focus-within .gn-caret{transform:rotate(180deg)}
.gn-panel{position:absolute;top:100%;left:-8px;padding-top:12px;opacity:0;visibility:hidden;transform:translateY(6px);transition:opacity .18s ease,transform .18s ease,visibility 0s linear .18s;z-index:70}
.gn-dd:hover>.gn-panel,.gn-dd:focus-within>.gn-panel{opacity:1;visibility:visible;transform:none;transition:opacity .18s ease,transform .18s ease,visibility 0s}
.gn-card{background:#FFFFFF;border:1px solid #E5EADF;border-radius:16px;box-shadow:0 24px 60px rgba(11,26,13,.22);padding:10px;min-width:300px}
.gn-panel.wide .gn-card{min-width:620px;padding:16px}
.gn-cols{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.gn-ml .gn-cols{grid-template-columns:1fr;gap:4px}
.gn-h{font:500 11px 'IBM Plex Mono',ui-monospace,monospace;letter-spacing:.14em;color:#55604E;padding:6px 10px 4px}
.gn-item{display:flex;flex-direction:column;gap:2px;padding:10px;border-radius:10px;text-decoration:none;color:#152016;transition:background .15s}
.gn-item:hover,.gn-item:focus-visible{background:#F2F6EC;color:#152016}
.gn-t{font-weight:600;font-size:15px}
.gn-d{font-size:13px;color:#55604E;line-height:1.35}
.gn-sub{display:flex;align-items:center;gap:9px;padding:7px 10px 7px 20px;font-size:14px;color:#2E3A2A;text-decoration:none;border-radius:8px}
.gn-sub:hover{background:#F2F6EC;color:#152016}
.gn-dot{width:8px;height:8px;border-radius:50%;flex:none}
.gn-cta{display:flex;gap:10px;align-items:center}
.gn-signin{font-size:14px;text-decoration:none;padding:8px 6px}
.gn-dark .gn-signin{color:#C9D8C2}.gn-light .gn-signin{color:#2E3A2A}
.gn-btn{display:inline-block;font-size:14px;text-decoration:none;border-radius:8px;white-space:nowrap;transition:transform .2s,background .2s,box-shadow .2s}
.gn-btn-lime{background:#D7DF23;color:#1B3A1E;font-weight:600;padding:10px 16px}
.gn-btn-lime:hover{transform:translateY(-1px);box-shadow:0 8px 20px rgba(215,223,35,.35);color:#1B3A1E}
.gn-btn-line{font-weight:500;padding:9px 14px}
.gn-dark .gn-btn-line{color:#FFFFFF;border:1px solid rgba(255,255,255,.28)}.gn-dark .gn-btn-line:hover{background:rgba(255,255,255,.08)}
.gn-light .gn-btn-line{color:#1B3A1E;border:1px solid #CFD8C6}.gn-light .gn-btn-line:hover{background:#F2F6EC}
.gn-m{display:none}
.gn-m>summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:10px;font:500 15px Inter,system-ui,sans-serif;padding:9px 12px;border-radius:10px}
.gn-m>summary::-webkit-details-marker{display:none}
.gn-dark .gn-m>summary{color:#FFFFFF;border:1px solid rgba(255,255,255,.25)}.gn-light .gn-m>summary{color:#152016;border:1px solid #CFD8C6}
.gn-burger{display:inline-flex;flex-direction:column;gap:4px}.gn-burger span{display:block;width:16px;height:2px;border-radius:2px}
.gn-dark .gn-burger span{background:#FFFFFF}.gn-light .gn-burger span{background:#1B3A1E}
.gn-mpanel{position:absolute;left:0;right:0;top:calc(100% + 6px);background:#FFFFFF;border:1px solid #E5EADF;border-radius:16px;box-shadow:0 24px 60px rgba(0,0,0,.3);padding:8px 18px 18px;max-height:78vh;overflow-y:auto;z-index:80;color:#152016}
.gn-mg{border-bottom:1px solid #EEF1EA}
.gn-mg>summary{list-style:none;cursor:pointer;padding:15px 0;font-size:17px;font-weight:600;display:flex;justify-content:space-between;align-items:center}
.gn-mg>summary::-webkit-details-marker{display:none}
.gn-mg>summary::after{content:'+';font-weight:400;font-size:22px;color:#55604E}
.gn-mg[open]>summary::after{content:'–'}
.gn-ml{padding:0 0 12px}
.gn-mlink{display:block;padding:15px 0;font-size:17px;font-weight:600;color:#152016;text-decoration:none;border-bottom:1px solid #EEF1EA}
.gn-mcta{display:flex;flex-direction:column;gap:10px;padding-top:16px}
.gn-mcta .gn-btn{text-align:center;font-size:16px;padding:13px 18px}
.gn-mcta .gn-btn-line{color:#1B3A1E;border:1px solid #CFD8C6}
@media (max-width:1280px){.gn-signin{display:none}}
@media (max-width:1080px){.gn-desk,.gn-cta{display:none !important}.gn-m{display:block}}

/* scroll progress, back to top, scrollbar */
.gs-progress{position:fixed;left:0;right:0;top:0;height:3px;z-index:80;pointer-events:none}
.gs-progress span{display:block;height:100%;background:linear-gradient(90deg,#8EB936,#D7DF23);transform:scaleX(0);transform-origin:left;transition:transform .1s linear}
.gs-top{position:fixed;right:clamp(16px,2.4vw,32px);bottom:clamp(16px,2.4vw,32px);z-index:70;width:48px;height:48px;border-radius:50%;border:1px solid rgba(215,223,35,.5);background:#1B3A1E;color:#D7DF23;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 12px 30px rgba(15,35,17,.3);opacity:0;transform:translateY(12px) scale(.9);pointer-events:none;transition:opacity .3s,transform .3s,background .2s}
.gs-top.on{opacity:1;transform:none;pointer-events:auto}
.gs-top:hover{background:#24492A}
.gs-top:focus-visible{outline:3px solid #D7DF23;outline-offset:3px}
html{scrollbar-color:#8EB936 #EEF2E8;scrollbar-width:thin}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-track{background:#EEF2E8}
::-webkit-scrollbar-thumb{background:#8EB936;border-radius:999px;border:2px solid #EEF2E8}
::-webkit-scrollbar-thumb:hover{background:#3F6F12}
@media (prefers-reduced-motion:reduce){.gs-top,.gs-progress span{transition:none}}
'''
NAV_JS=r'''(function(){var m=document.querySelector('.gn-m');if(!m)return;
[].forEach.call(document.querySelectorAll('.gn-m a'),function(a){a.addEventListener('click',function(){m.removeAttribute('open')})});
document.addEventListener('click',function(e){if(m.hasAttribute('open')&&!m.contains(e.target))m.removeAttribute('open')});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){m.removeAttribute('open');var a=document.activeElement;if(a&&a.closest&&a.closest('.gn-dd'))a.blur()}});
var g=document.querySelector('.gn');function setH(){if(g)document.documentElement.style.setProperty('--gn-h',g.offsetHeight+'px')}setH();window.addEventListener('resize',setH);})();
(function(){if(window.__gsScrollUI)return;window.__gsScrollUI=1;
var bar=document.createElement('div');bar.className='gs-progress';bar.setAttribute('aria-hidden','true');bar.innerHTML='<span></span>';document.body.appendChild(bar);
var fill=bar.firstChild;
var btn=document.createElement('button');btn.type='button';btn.className='gs-top';btn.setAttribute('aria-label','Back to top');
btn.innerHTML='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
document.body.appendChild(btn);
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
btn.addEventListener('click',function(){window.scrollTo({top:0,behavior:reduce?'auto':'smooth'});var t=document.querySelector('.gn a, a, button');});
var tick=false;function upd(){tick=false;var h=document.documentElement.scrollHeight-window.innerHeight;var y=window.scrollY||window.pageYOffset;var p=h>0?Math.min(1,y/h):0;fill.style.transform='scaleX('+p+')';btn.classList.toggle('on',y>window.innerHeight*0.8);}
window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd);}},{passive:true});window.addEventListener('resize',upd);upd();})();
'''
