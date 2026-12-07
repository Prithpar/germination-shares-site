import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import sys
sys.path.insert(0,HERE)
from gnav import gnav
from pagekit import write, footer
INK='#152016'
CHECK='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def demo(link):
    ag=[('0–5 MIN','Your goals','Where your giving, pro bono or community benefit program stands today.'),
        ('5–20 MIN','A live walkthrough','Your dashboard, how service is confirmed and how funding reaches nonprofits.'),
        ('20–30 MIN','Pricing and next steps','What membership and funding would look like for your organization.')]
    agl=''.join(f'<li><span class="t">{t}</span><div><b>{b}</b><span>{p}</span></div></li>' for t,b,p in ag)
    left=f'''<div class="dm-l">
<div class="in-1" style="font-size: 13px; color: #9FB397"><a href="{link('home')}" style="color: #9FB397; text-decoration: none">Home</a> / Book a demo</div>
<h1 class="serif in-2">Book a <i>demo.</i></h1>
<p class="sub in-2">Thirty minutes with our team. We’ll show you the platform with sample data built around your causes.</p>
<ul class="agenda in-3">{agl}</ul>
<div class="in-3" style="display: flex; flex-direction: column; gap: 12px"><span class="eyebrow" style="color: #9FB397">SEE HOW IT WORKS FOR</span><div class="who"><a href="{link('corp')}">Corporate giving</a><a href="{link('law')}">Law firms</a><a href="{link('health')}">Health systems</a></div></div>
</div>'''
    form=f'''<div class="dm-r"><div class="card in-2">
<h2>Tell us about you</h2><p class="lead">We’ll email you to pick a time.</p>
<form class="fm" action="#">
<label>First name<input name="first" autocomplete="given-name" required></label>
<label>Last name<input name="last" autocomplete="family-name" required></label>
<label class="full">Work email<input name="email" type="email" autocomplete="email" required></label>
<label>Organization<input name="org" autocomplete="organization" required></label>
<label>Organization type<select name="type"><option>Company</option><option>Law firm</option><option>Health system</option><option>Foundation</option><option>Other</option></select></label>
<label class="full">Size<select name="size"><option>Under 250 people</option><option>250–1,000</option><option>1,000–5,000</option><option>5,000+</option></select></label>
<label class="full">What would you like to cover? (optional)<textarea name="notes"></textarea></label>
<button type="submit">Request a demo</button>
<p class="fine">We’ll only use this to schedule your demo.</p>
</form>
<div class="thanks" role="status"><span class="ok">{CHECK}</span><b>Thanks. We’ll be in touch.</b><span>Look for an email from our team to pick a time. In the meantime, see <a href="{link('pricing')}" style="color: #3F6F12">pricing</a>.</span></div>
<div class="alt">Volunteer or nonprofit? <a href="{link('join')}">Join free →</a></div>
</div></div>'''
    return f'<div style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #F7F9F3; width: 100%; overflow-x: clip">\n'+'\n\n'.join([gnav(link,'light','demo'),'<!-- Demo -->\n<div class="dm">'+left+form+'</div>',footer(link)])+'\n</div>'
def join(link):
    body=f'''<!-- Join -->
<div class="jn"><div class="wrap">
<div class="in-1" style="font-size: 13px; color: #55604E"><a href="{link('home')}" style="color: #55604E; text-decoration: none">Home</a> / Join free</div>
<h1 class="serif in-2">Join <i>free.</i></h1>
<p class="sub in-2">For volunteers and the nonprofits that host them. Never a fee, never a catch.</p>
<input type="radio" name="as" id="as-vol" class="role" checked><input type="radio" name="as" id="as-npo" class="role">
<div class="card in-3">
<div class="seg" role="radiogroup" aria-label="I am joining as"><label for="as-vol"><b>Volunteer</b><span>Get your service confirmed</span></label><label for="as-npo"><b>Nonprofit</b><span>Host, confirm and get grants</span></label></div>
<form class="fm" action="#">
<label>First name<input name="first" autocomplete="given-name" required></label>
<label>Last name<input name="last" autocomplete="family-name" required></label>
<label class="full">Email<input name="email" type="email" autocomplete="email" required></label>
<label class="full npo-only">Organization name<input name="org" autocomplete="organization"></label>
<label class="npo-only">Your role<input name="role" placeholder="e.g. Volunteer coordinator"></label>
<label class="npo-only">Website<input name="site" type="url" placeholder="https://"></label>
<label class="full">City<input name="city" autocomplete="address-level2" placeholder="Philadelphia"></label>
<button type="submit">Get started</button>
<p class="fine">We’re opening in stages. We’ll email you when your account is ready.</p>
</form>
<div class="thanks" role="status"><span class="ok">{CHECK}</span><b>You’re on the list.</b><span>We’ll email you when your account is ready. Until then, see <a href="{link('shares')}" style="color: #3F6F12">how Shares work</a>.</span></div>
<div class="alt">Joining for a company? <a href="{link('demo')}">Book a demo →</a></div>
</div>
<div class="perks in-3"><span>Free, always</span><span>Your record stays yours</span><span>You choose who sees your name</span></div>
</div></div>'''
    return f'<div style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #F7F9F3; width: 100%; overflow-x: clip">\n'+'\n\n'.join([gnav(link,'light','join'),body,footer(link)])+'\n</div>'
CSS=open(HERE+'/forms.css').read(); JS=open(HERE+'/forms_extra.js').read()
write('Demo.dc.html','demo.html','Book a demo',demo,CSS,JS,1300)
write('Join.dc.html','join.html','Join free',join,CSS,JS,1300)
print('written')
