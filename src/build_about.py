import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import sys
sys.path.insert(0,HERE)
from gnav import gnav
from pagekit import write, footer
PAD='clamp(24px, 4vw, 72px)'; INK='#152016'; MUTE='#55604E'
def build(link):
    HOME=link('home')
    hero=f'''<!-- Hero -->
<div class="ab-hero"><div class="wrap ab-g">
<div>
<div class="in-1" style="font-size: 13px; color: {MUTE}"><a href="{HOME}" style="color: {MUTE}; text-decoration: none">Home</a> / About</div>
<h1 class="serif in-2">Service should <i>count.</i></h1>
<p class="sub in-3">We built one standard for civic service, so the people who do it, host it and fund it can all rely on the same record.</p>
</div>
<div class="story in-4"><span class="k">THE STORY SO FAR</span>
<ol><li><b>Started with students</b><span>A pilot with The Germination Project and Philadelphia high school teams.</span></li>
<li><b>Built the standard</b><span>More than 100 acts of service measured across two studies.</span></li>
<li><b>Opened to everyone</b><span>Now for volunteers, nonprofits and the companies that fund them.</span></li></ol>
<div class="city"><span>PHILADELPHIA, PA</span><span>EST. 2026</span></div></div>
</div></div>'''
    why=f'''<!-- Why we started -->
<section class="why"><div class="wrap">
<span class="eyebrow rv" style="color: #D7DF23">WHY WE STARTED</span>
<q class="rv d1">Philadelphia knows how to celebrate a championship. <i>Service deserves the same.</i></q>
<div class="two rv d2"><p>Service happens every day across the city, yet most of it is never counted. Hours are typed in, approved by someone far from the work and forgotten.</p><p>We think service should be confirmed by the people it helped, kept by the people who did it, and funded by the companies that benefit from a stronger city.</p></div>
</div></section>'''
    pr=[('Confirmed at the source','The organization served confirms every act. Never the volunteer, never the company.'),
        ('Your record is yours','Volunteers keep their Shares for good and choose who sees their name.'),
        ('Grants, never wages','Funding goes to the nonprofits that host the work. Volunteers are never paid.'),
        ('Every hour counts','Depth counts too. Shares never rank causes or the people who serve.')]
    pp=''.join(f'<div class="pp rv{" d1" if i%2 else ""}"><span class="n">{i+1}</span><div><h3>{h}</h3><p>{p}</p></div></div>' for i,(h,p) in enumerate(pr))
    prin=f'''<!-- Principles -->
<section class="prin"><div class="wrap">
<h2 class="serif h2 rv" style="color: {INK}">What we <span style="font-style: italic; color: #3F6F12">hold to.</span></h2>
<div class="pg">{pp}</div>
</div></section>'''
    fd=[('PP','Prithvi Parthasarathy','Prithvi is a University of Pennsylvania graduate who studied neuroscience and health care management. At Penn he led an AI triage project for a rural hospital in Tamil Nadu, India, and did pancreatic cancer research at Penn Medicine. He also founded StoryJourney, a literacy program for Philadelphia elementary school students.'),
        ('AR','Ajay Raju','Ajay is a Philadelphia attorney, investor and philanthropist, and the former CEO and chairman of the law firm Dilworth Paxson. He co-founded The Philadelphia Citizen, a nonprofit civic news outlet, and founded The Germination Project, which gives Philadelphia students leadership training and mentorship.')]
    fc=''.join(f'<div class="fc rv{" d1" if i else ""}"><div class="top"><span class="mono" aria-hidden="true">{m}</span><div><h3>{n}</h3><div class="role">CO-FOUNDER</div></div></div><p>{b}</p></div>' for i,(m,n,b) in enumerate(fd))
    fnd=f'''<!-- Founders -->
<section class="fnd" id="founders" style="scroll-margin-top: var(--gn-h, 65px)"><div class="wrap">
<h2 class="serif h2 rv" style="color: {INK}">The <span style="font-style: italic; color: #3F6F12">founders.</span></h2>
<div class="fg">{fc}</div>
</div></section>'''
    cta=f'''<!-- CTA -->
<section style="background: #FFFFFF; text-align: center; padding: clamp(88px, 8vw, 130px) {PAD}">
<div class="rv" style="max-width: 820px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<span class="eyebrow" style="color: #3F6F12">GET IN TOUCH</span>
<h2 class="serif h2" style="color: {INK}">Build the standard <span style="font-style: italic; color: #3F6F12">with us.</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("demo")}" class="btn-lime">Book a demo</a><a href="{link('faq')}" class="btn-line">Read the FAQ →</a></div>
</div></section>'''
    return f'<div class="ab-root" style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #F7F9F3; width: 100%; overflow-x: clip">\n'+'\n\n'.join([gnav(link,'light','about'),hero,why,prin,fnd,cta,footer(link)])+'\n</div>'
H=int(sys.argv[1]) if len(sys.argv)>1 else 3800
write('About.dc.html','about.html','About',build,open(HERE+'/about.css').read(),'',H)
print('written')
