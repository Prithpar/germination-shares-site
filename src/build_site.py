"""Turn the V2 design board pages into a plain multi-page website."""
import re, os

SRC = '/home/claude/draft/design-board'
OUT = '/home/claude/draft/site'

PAGES = {
    'Main': ('index.html', 'Homepage of Germination Shares, which scores service in Shares. Shows sample team standings and a team dashboard, why service matters to Philadelphia, how a Share is recorded and reviewed, and the 2027 Civic Cup for pro bono as the first case study.'),
    'CivicCup': ('civic-cup.html', 'Overview of the Civic Cup: four awards, how the 2027 year runs, what each pro bono record includes, what firms receive and what is asked of them.'),
    'Shares': ('shares.html', 'Explains the Share, the unit Germination Shares uses to score service by impact, complexity and scalability, with a sample Share record and its history.'),
    'Ledger': ('ledger.html', 'Ledger by Germination, the AI agent that checks each service record, removes private details and suggests scores before staff review. Includes sample conversations for volunteers, team leads and reviewers.'),
    'Registry': ('registry.html', 'The public Registry of Shares, with a sample entry (searching takes an account), Shares by type of service, Civic Cup law firm standings and what is public versus private.'),
    'Spotlight': ('spotlight.html', 'Spotlight, a news-style page of sample stories about service across Philadelphia, the 2027 Service Report, and the Germination Shares Gala for the city’s pro bono lawyers.'),
    'About': ('about.html', 'About Germination Shares and The Germination Project: building civic leaders with Penn and other Philadelphia institutions, and how service is scored, told and celebrated like a championship.'),
    'FAQ': ('faq.html', 'Searchable questions and answers about Germination Shares: who can join, recording service, scoring, privacy, and the Civic Cup for law firms.'),
    'Enroll': ('enroll.html', 'Enrollment interest form for law firms joining the 2027 Civic Cup, with the three steps to take part.'),
}
BLOBS = {
    '/_blob/6eb7303d1b41ac09510aabd150f148de': 'images/logo.svg',
    '/_blob/258bdddc6057bd91576f380a30508e7b': 'images/gala-ballroom.jpg',
    '/_blob/78cd4a6be79ce38b57b733bcf8fe2411': 'images/gala-union-league.jpg',
}

COMMON_JS = r"""
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els = [].slice.call(document.querySelectorAll('.rv'));
  function fmt(n, dec, pre, suf) { var s = dec ? n.toFixed(dec) : Math.round(n).toLocaleString('en-US'); return (pre || '') + s + (suf || ''); }
  var cus = [].slice.call(document.querySelectorAll('.cu'));
  cus.forEach(function (c) { c._to = parseFloat(c.getAttribute('data-to')); c._dec = +(c.getAttribute('data-dec') || 0); c._pre = c.getAttribute('data-pre') || ''; c._suf = c.getAttribute('data-suf') || ''; });
  function count(c) {
    if (c._done || isNaN(c._to)) return; c._done = true;
    if (reduce) { c.textContent = fmt(c._to, c._dec, c._pre, c._suf); return; }
    var t0 = null, dur = 1400;
    function step(t) { if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur); p = 1 - Math.pow(1 - p, 3); c.textContent = fmt(c._to * p, c._dec, c._pre, c._suf); if (p < 1) requestAnimationFrame(step); else c.textContent = fmt(c._to, c._dec, c._pre, c._suf); }
    requestAnimationFrame(step);
  }
  function show(e) { e.classList.add('in'); [].forEach.call(e.querySelectorAll('.cu'), count); }
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(show); return; }
  var io = new IntersectionObserver(function (entries) { entries.forEach(function (en) { if (en.isIntersecting) { show(en.target); io.unobserve(en.target); } }); }, { rootMargin: '0px 0px -8% 0px', threshold: 0 });
  els.forEach(function (e) { io.observe(e); });
})();
(function(){var m=document.querySelector('.gn-m');if(!m)return;
[].forEach.call(document.querySelectorAll('.gn-m a'),function(a){a.addEventListener('click',function(){m.removeAttribute('open')})});
document.addEventListener('click',function(e){if(m.hasAttribute('open')&&!m.contains(e.target))m.removeAttribute('open')});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){m.removeAttribute('open');var a=document.activeElement;if(a&&a.closest&&a.closest('.gn-dd'))a.blur()}});
var g=document.querySelector('.gn');function setH(){if(g)document.documentElement.style.setProperty('--gn-h',g.offsetHeight+'px')}setH();window.addEventListener('resize',setH);})();
"""

HOME_JS = r"""
(function(){
  var sides=[].slice.call(document.querySelectorAll('.gt')); if(!sides.length) return;
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  // mostly lime and green, some pale, a little gold
  var colors=['#D7DF23','#D7DF23','#D7DF23','#8EB936','#8EB936','#8EB936','#EEF1EA','#EEF1EA','#A99A2F'];
  var hero=document.getElementById('top'), turn=0;
  function rowOf(i){return Math.floor(i/2);}
  function tick(){
    if(hero.getBoundingClientRect().bottom<0||document.hidden) return;      // only while the hero is on screen
    var side=sides[turn++%sides.length], cells=[].slice.call(side.children);
    var lit=cells.filter(function(c){return c.classList.contains('on');});
    if(!lit.length) return;
    // swap: one tile fades out, and a tile in the emptiest row fades in, so each side keeps four spread top to bottom
    var out=lit[Math.floor(Math.random()*lit.length)], outRow=rowOf(cells.indexOf(out));
    out.classList.remove('on');
    var isOn=function(i){return i>=0&&i<cells.length&&cells[i].classList.contains('on')&&cells[i]!==out;};
    var rowN=[0,0,0,0,0], colN=[0,0];
    cells.forEach(function(c,i){if(isOn(i)){rowN[rowOf(i)]++; colN[i%2]++;}});
    var best=[], low=1e9;
    cells.forEach(function(c,i){
      if(c.classList.contains('on')||c===out) return;
      var score=rowN[rowOf(i)]*4 + (isOn(i-2)?3:0) + (isOn(i+2)?3:0) + colN[i%2] + (rowOf(i)===outRow?2:0) + Math.random()*1.5;
      if(score<low-0.75){low=score;best=[c];} else if(score<=low+0.75){best.push(c);}
    });
    var pick=best[Math.floor(Math.random()*best.length)];
    if(!pick) return;
    setTimeout(function(){pick.style.background=colors[Math.floor(Math.random()*colors.length)]; pick.classList.add('on');},1200);
  }
  setInterval(tick,2600);
})();
(function(){
  var tl=document.querySelector('.cc-tl'); if(!tl) return;
  var fill=tl.querySelector('.cc-fill'), track=tl.querySelector('.cc-track'), ms=[].slice.call(tl.querySelectorAll('.cc-ms'));
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function fit(){var last=ms[ms.length-1]; track.style.bottom=Math.max(0,tl.clientHeight-(last.offsetTop+13))+'px';}
  if(reduce){fit(); fill.style.transform='none'; ms.forEach(function(m){m.classList.add('on');}); return;}
  var queued=false;
  function update(){
    queued=false;
    var r=tl.getBoundingClientRect(), h=track.offsetHeight||1;
    var tip=window.innerHeight*0.6-(r.top+12);            // the fill's tip follows a point 60% down the screen
    var p=Math.max(0,Math.min(1,tip/h));
    fill.style.transform='scaleY('+p+')';
    var reach=p*h+2;
    ms.forEach(function(m){m.classList.toggle('on', m.offsetTop<=reach);});
  }
  function req(){if(!queued){queued=true;requestAnimationFrame(update);}}
  fit(); update();
  window.addEventListener('scroll',req,{passive:true});
  window.addEventListener('resize',function(){fit();req();});
})();
(function(){
  var board=document.querySelector('.hx-board'); if(!board) return;
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var $=function(q){return document.querySelector(q);}, $$=function(q){return [].slice.call(document.querySelectorAll(q));};
  var rows={}; $$('.hx-row').forEach(function(r){rows[r.getAttribute('data-firm')]=r;});
  var card=$('.hx-matter'), status=$('.hx-status'), cks=$$('.hx-ck'), meters=$$('.hx-m'), mlabels=$$('.hx-ml');
  var gain=$('.hx-gain'), mt=$('.hx-mt'), ms=$('.hx-ms'), rank=$('.hx-rank'), count=$('.hx-count'), avs=$$('.hx-av');
  var bigTotal=document.querySelector('.hx-grid > div:last-child .hx-you-total');
  var S0={a:36.2,b:33.0,c:29.9,you:27.4,d:19.4,e:17.6,f:14.8}, vals={}, timers=[], inView=false, first=true;
  var M=[ // your team's four pieces of service
    {t:'Reading tutoring', s:'Education · weekly tutor · 38 hours', g:4.2, m:[80,60,60], l:['High','Medium','Medium'], av:0},
    {t:'Food pantry shifts', s:'Food access · intake and packing · 32 hours', g:3.6, m:[80,60,60], l:['High','Medium','Medium'], av:2},
    {t:'Health screening day', s:'Health · organizer · 46 hours', g:6.1, m:[80,80,80], l:['High','High','High'], av:1},
    {t:'Creek cleanup', s:'Environment · crew lead · 17 hours', g:1.9, m:[60,60,80], l:['Medium','Medium','High'], av:3}
  ];
  var PLAN=[{own:0},{other:'c',g:2.6,area:'Housing'},{own:1},{other:'b',g:2.8,area:'Immigration'},{own:2},{own:3}];
  function later(fn,ms){timers.push(setTimeout(fn,ms));}
  function stop(){timers.forEach(clearTimeout); timers=[];}
  function ord(n){return n+(n===1?'st':n===2?'nd':n===3?'rd':'th');}
  function order(){return Object.keys(vals).sort(function(x,y){return vals[y]-vals[x];});}
  function pos(){return order().indexOf('you')+1;}
  function setVal(k,v){vals[k]=v; rows[k].querySelector('.hx-val').textContent=v.toFixed(1); if(k==='you') bigTotal.textContent=v.toFixed(1);}
  function bars(){var mx=Math.max.apply(null,Object.keys(vals).map(function(k){return vals[k];})); Object.keys(rows).forEach(function(k){rows[k].querySelector('.hx-bar').style.width=Math.round(vals[k]/mx*100)+'%';});}
  function countTo(k,to,dur){var from=vals[k],t0=null;function st(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/dur);setVal(k,from+(to-from)*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(st);else setVal(k,to);}requestAnimationFrame(st);}
  function arrange(animate,lift){
    var keys=order(), before=[].slice.call(board.children).map(function(r){return [r,r.getBoundingClientRect().top];});
    keys.forEach(function(k){board.appendChild(rows[k]);});
    var num=function(){keys.forEach(function(k,i){rows[k].querySelector('.hx-rk').textContent=i+1;});};
    if(!animate){num(); return;}
    later(num,700);
    if(lift) lift.style.zIndex='2';
    before.forEach(function(p){var r=p[0],d=p[1]-r.getBoundingClientRect().top; if(d){r.style.transition='none'; r.style.transform='translateY('+d+'px)';}});
    void board.offsetWidth;
    before.forEach(function(p){var r=p[0]; if(r.style.transform){r.style.transition='transform .9s cubic-bezier(.2,.8,.2,1)'; r.style.transform='';}});
    if(lift) later(function(){lift.style.zIndex='';},1000);
  }
  function rankPill(was,now){
    var p=ord(now);
    if(now<was){rank.textContent='▲ '+p; rank.style.background='#D7DF23'; rank.style.color='#1B3A1E';}
    else if(now>was){rank.textContent='▼ '+p; rank.style.background='#E4E8DF'; rank.style.color='#3D4A38';}
    else rank.textContent=p;
    later(function(){rank.textContent=p; rank.style.background='#EEF1EA'; rank.style.color='#3D4A38';},3600);
  }
  function chip(txt,bg,fg){status.textContent=txt; status.style.background=bg; status.style.color=fg;}
  function float(k,txt){var f=rows[k].querySelector('.hx-float'); f.textContent=txt; f.style.opacity='1'; later(function(){f.style.opacity='0';},2400);}
  function loadMatter(m){
    mt.textContent=m.t; ms.textContent=m.s; gain.textContent='+'+m.g.toFixed(1); gain.style.opacity='.25';
    chip('Submitted','#F2F4EE','#55604E');
    cks.forEach(function(c){c.style.opacity='.25';});
    meters.forEach(function(x){x.style.transition='none'; x.style.width='0%';}); mlabels.forEach(function(x,i){x.textContent=m.l[i]; x.style.opacity='0';});
    void card.offsetWidth; meters.forEach(function(x){x.style.transition='';});
    avs.forEach(function(a,i){a.style.boxShadow=i===m.av?'0 0 0 3px #D7DF23':'none';});
  }
  function ownScene(i,at,swap){ // ~9 s
    var m=M[i];
    if(swap){later(function(){card.style.opacity='0';},at); later(function(){loadMatter(m); card.style.opacity='1';},at+400); at+=900;}
    later(function(){chip('Ledger checking','#EEF5E1','#3E6614');},at);
    cks.forEach(function(c,j){later(function(){c.style.opacity='1';},at+450+j*450);});
    meters.forEach(function(x,j){later(function(){x.style.width=m.m[j]+'%'; mlabels[j].style.opacity='1';},at+2000+j*220);});
    later(function(){chip('Reviewed · counted','#1B3A1E','#D7DF23'); gain.style.opacity='1'; avs.forEach(function(a){a.style.boxShadow='none';});},at+3200);
    later(function(){var was=pos(); countTo('you',+(vals.you+m.g).toFixed(1),900); float('you','+'+m.g.toFixed(1)); count.textContent=+count.textContent+1;
      setTimeout(bars,0);
      later(function(){arrange(true,rows.you); rankPill(was,pos());},1100);},at+3700);
    return at+3700+1100+3600;
  }
  function otherScene(k,g,area,at){ // ~6 s
    later(function(){var r=rows[k], was=pos(); r.style.background='#F2F4EE'; countTo(k,+(vals[k]+g).toFixed(1),900); float(k,'+'+g.toFixed(1)); setTimeout(bars,0);
      later(function(){arrange(true,r); rankPill(was,pos());},1100);
      later(function(){r.style.background='';},3000);},at);
    return at+1100+4600;
  }
  function setS0(){
    Object.keys(S0).forEach(function(k){setVal(k,S0[k]); rows[k].style.background=k==='you'?'#F4F8E3':''; rows[k].style.transform=''; rows[k].querySelector('.hx-float').style.opacity='0';});
    bars(); arrange(false); rank.textContent=ord(pos()); rank.style.background='#EEF1EA'; rank.style.color='#3D4A38';
    count.textContent='7';
    loadMatter(M[0]);
  }
  function cycle(){
    stop(); var t=1000;
    if(first){first=false; Object.keys(rows).forEach(function(k,i){var b=rows[k].querySelector('.hx-bar'),w=b.style.width; b.style.transition='none'; b.style.width='0%'; void b.offsetWidth; b.style.transition=''; later(function(){b.style.width=w;},150+i*90);});}
    PLAN.forEach(function(p,i){t=p.own!==undefined?ownScene(p.own,t,i>0):otherScene(p.other,p.g,p.area,t);});
    // smooth re-sort back to the start: no fade, same motion as every other change
    later(function(){
      card.style.opacity='0';
      later(function(){loadMatter(M[0]); card.style.opacity='1';},400);
      Object.keys(S0).forEach(function(k){countTo(k,S0[k],1200);});
      later(function(){count.textContent='7';},500);
      later(function(){bars(); arrange(true,rows.you); rank.textContent=ord(pos());},700);
      later(function(){setS0();},2600);
    },t+800);
    later(function(){if(inView) cycle();},t+4300);
  }
  setS0();
  var app=$('.hx-app');
  if(!('IntersectionObserver' in window)||!app){inView=true;cycle();return;}
  var io=new IntersectionObserver(function(es){var v=es[0].isIntersecting;
    if(v&&!inView){inView=true; setS0(); cycle();}
    else if(!v&&inView){inView=false; stop();}},{threshold:0.4});
  io.observe(app);
})();
(function(){
  var DG='#1B3A1E', base='font-family: Inter, system-ui, sans-serif; cursor: pointer; ';
  var lines=['You record your service and sign it.','Our AI-enabled software scores it. Our staff approve it.','Its Shares are added to your record.'];
  var btns=[].slice.call(document.querySelectorAll('[data-step]')), panels=[].slice.call(document.querySelectorAll('[data-panel]')), cap=document.getElementById('st-caption');
  function set(k){
    btns.forEach(function(b,i){var on=i===k;
      b.setAttribute('aria-selected',on?'true':'false');
      b.style.cssText=base+'display: flex; gap: 16px; align-items: center; padding: 16px 18px; border-radius: 14px; text-align: left; color: #152016; border: 1px solid '+(on?'#C9D6BB':'#EEF1EA')+'; background: '+(on?'#FFFFFF':'#FAFBF8')+'; box-shadow: '+(on?'0 10px 30px rgba(21,32,22,.08)':'none')+'; transition: all .2s;';
      b.querySelector('.num').style.cssText='font-size: 18px; width: 38px; height: 38px; flex: none; border-radius: 50%; display: flex; align-items: center; justify-content: center; background: '+(on?'#D7DF23':'#EEF1EA')+'; color: '+(on?DG:'#55604E')+';';
      b.querySelector('.st-arrow').style.cssText='font-size: 18px; color: '+(on?DG:'#B6C0AE')+'; flex: none;';
    });
    panels.forEach(function(p,i){p.style.display=i===k?'contents':'none';});
    if(cap) cap.textContent=lines[k];
  }
  btns.forEach(function(b,i){b.addEventListener('click',function(){set(i);});});
  set(0);
})();
"""

FAQ_JS = r"""
(function(){
  var inp=document.getElementById('fq-q'); if(!inp) return;
  var secs=[].slice.call(document.querySelectorAll('.fq-sec')), all=[].slice.call(document.querySelectorAll('.fq-sec details')), none=document.querySelector('.fq-none'), ct=document.getElementById('fq-ct');
  all.forEach(function(d){d._q=d.querySelector('summary').textContent;});
  function esc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}
  function run(){
    var q=inp.value.trim().toLowerCase(), n=0;
    all.forEach(function(d){
      var s=d.querySelector('summary'), p=d.querySelector('p');
      var hit=!q||(d._q+' '+p.textContent).toLowerCase().indexOf(q)>-1;
      d.classList.toggle('hide',!hit); if(hit) n++;
      if(q&&hit){var re=new RegExp('('+esc(q)+')','ig'); s.innerHTML=d._q.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(re,'<mark>$1</mark>'); d.open=true;}
      else {s.textContent=d._q; if(!q) d.open=false;}
    });
    secs.forEach(function(sc){sc.classList.toggle('hide',!sc.querySelector('details:not(.hide)'));});
    if(none) none.classList.toggle('on',n===0);
    if(ct) ct.textContent=q?(n+(n===1?' MATCH':' MATCHES')):all.length+' QUESTIONS';
  }
  inp.addEventListener('input',run);
  var links=[].slice.call(document.querySelectorAll('.fq-side a'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id);});}});},{rootMargin:'-30% 0px -60% 0px'});
    secs.forEach(function(s){io.observe(s);});
  }
})();
"""

REG_JS = r"""
(function(){
  var f=document.getElementById('rg-form'); if(!f) return;
  var rec=document.getElementById('rg-rec'), inp=document.getElementById('rg-id');
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var v=(inp.value||'').trim().toUpperCase().replace(/\s+/g,'');
    rec.classList.toggle('miss', v!=='GS-2027-000152');
    rec.classList.remove('flash'); void rec.offsetWidth; rec.classList.add('flash');
  });
})();
"""

ENROLL_JS = r"""
(function(){
  document.querySelectorAll('form.fm').forEach(function(f){
    f.addEventListener('submit',function(e){e.preventDefault(); var c=f.closest('.card'); c.classList.add('sent'); f.reset(); var t=c.querySelector('.thanks'); if(t){t.setAttribute('tabindex','-1'); t.focus();}});
  });
})();
"""

HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""


def links(s):
    for stem, (fn, _) in PAGES.items():
        s = s.replace(f'href="{stem}.dc.html', f'href="{fn}')
    return s


def home_static(body):
    steps = [('Record', 'You record your service and sign it.'), ('Review', 'Our AI-enabled software scores it. Our staff approve it.'), ('Count', 'Its Shares are added to your record.')]
    btns = ''.join(
        f'<button type="button" role="tab" data-step="{i}" aria-selected="{"true" if i == 0 else "false"}"><span class="num">{i+1}</span>'
        f'<span style="display: flex; flex-direction: column; gap: 3px; text-align: left; flex: 1"><span style="font-size: 18px; font-weight: 600">{t}</span>'
        f'<span class="st-line" style="font-size: 15px; color: #55604E">{l}</span></span><span class="st-arrow">→</span></button>'
        for i, (t, l) in enumerate(steps))
    body = re.sub(r'<sc-for list="\{\{ steps \}\}".*?</sc-for>', btns, body, count=1, flags=re.S)
    body = body.replace('<p class="st-caption" style="display: none;', '<p class="st-caption" id="st-caption" style="display: none;')
    body = body.replace('{{ stageLine }}', steps[0][1])
    for k in range(3):
        body = re.sub(r'<sc-if value="\{\{ p%d \}\}"[^>]*>' % k, f'<div data-panel="{k}" style="display: {"contents" if k == 0 else "none"}">', body, count=1)
    body = body.replace('</sc-if>', '</div>')
    assert '{{' not in body and '<sc-' not in body
    return body


def build(stem):
    fn, desc = PAGES[stem]
    s = open(f'{SRC}/{stem}.dc.html').read()
    title = re.search(r'<title>(.*?)</title>', s).group(1)
    helmet = s[s.find('<helmet>') + 8:s.find('</helmet>')]
    body = s[s.find('</helmet>') + 9:s.find('</x-dc>')]
    if stem == 'Main':
        body = home_static(body)
    js = COMMON_JS + {'Main': HOME_JS, 'FAQ': FAQ_JS, 'Registry': REG_JS, 'Enroll': ENROLL_JS}.get(stem, '')
    html = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title}</title>\n<meta name="claude:search" content="{desc}">\n'
            '<link rel="icon" href="images/logo.svg" type="image/svg+xml">\n'
            + ("<script>document.documentElement.classList.add('js')</script>\n" if stem == 'Main' else '')
            + helmet.strip() + '\n</head>\n<body>\n' + body.strip() + '\n<script>\n' + js + '</script>\n'
            + (HOT + '\n' if stem == 'Enroll' else '') + '</body>\n</html>\n')
    for k, v in BLOBS.items():
        html = html.replace(k, v)
    html = links(html)
    # anchors that point at the page itself
    if stem == 'Enroll':
        html = re.sub(r'<(input|select|textarea) name="(\w+)"', r'<\1 id="f-\2" name="\2"', html)
    assert '/_blob/' not in html and '.dc.html' not in html, (stem, re.findall(r'[\w/]*\.dc\.html|/_blob/\w+', html)[:5])
    open(f'{OUT}/{fn}', 'w').write(html)
    return fn, len(html)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for stem in PAGES:
        print(build(stem))
