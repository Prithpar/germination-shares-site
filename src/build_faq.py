import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); SITE=_os.path.join(HERE,'..','site'); BOARD=_os.path.join(HERE,'..','design-board')
import sys
sys.path.insert(0,HERE)
from gnav import gnav
from pagekit import write, footer
PAD='clamp(24px, 4vw, 72px)'; INK='#152016'; MUTE='#55604E'
def sections(link):
    A=lambda k,t:f'<a href="{link(k)}">{t}</a>'
    return [
 ('basics','The basics',[
  ('What is Germination Shares?','A standard for civic service. Volunteers upload the service they do, the organization they served confirms it, and it is measured and issued as Shares on a public record. Companies fund new service and report on it with confidence.'),
  ('Who is it for?','Volunteers, the nonprofits that host them, and the companies that fund service, including '+A('corp','corporate giving teams')+', '+A('law','law firms')+' and '+A('health','health systems')+'.'),
  ('What does it cost?','Nothing for volunteers and nonprofits. Companies pay for membership and fund service. See '+A('pricing','Pricing')+'.'),
  ('Where do you operate?','We started in Philadelphia, where all current service is hosted. If you’re elsewhere, talk to us.'),
  ('How is this different from volunteer tracking tools?','Most tools record hours that people type in, approved by a company admin. Here the organization served confirms every act, Ledger checks the evidence, and the result is a Share on a permanent record. It works alongside the giving and volunteering tools you already use.'),
 ]),
 ('shares','Shares',[
  ('What is a Share?','A fixed amount of confirmed service, sized by what the work did. It means the same thing everywhere. See '+A('shares','Shares')+'.'),
  ('How is a Share sized?','From confirmed hours, the depth of the work and the strength of the evidence, scored for impact, scalability and complexity against a fixed baseline. The method is our own and is applied the same way to every act.'),
  ('Do more hours always mean more Shares?','Every hour counts, and depth counts too. Two people sorting at the same pantry can earn different amounts if one set up a shift the pantry now runs on its own. Shares never rank causes or people.'),
  ('What’s on a Share?','Its size, the service (what, which cause, which city), the confirmed hours, who confirmed it, and a serial number with its holder and year.'),
  ('Can Shares be bought, sold or spent?','No. A Share stays with the person who did the work. Companies fund new service. They never buy someone’s record, and a Share can be funded only once.'),
 ]),
 ('confirm','Confirmation and Ledger',[
  ('Who confirms the service?','Staff at the organization that was served, usually a nonprofit. Never the volunteer and never the company that funds or reports it.'),
  ('What counts as evidence?','A sign-in sheet, photos from the event or a contact at the host. Nothing is issued until the host confirms it.'),
  ('What does Ledger do?','Ledger is our AI agent. It helps volunteers log service, matches uploads to the host’s own records, and flags anything that doesn’t line up. It never confirms service on its own. See '+A('ledger','Ledger')+'.'),
  ('Do people check the work?','Yes. Trained reviewers audit a sample of every batch and everything Ledger flags.'),
  ('What happens if a Share turns out to be wrong?','It’s corrected or withdrawn, and the record shows the change. Anyone who cited it sees the update.'),
 ]),
 ('companies','For companies',[
  ('What does membership include?','The Partner Console, Impact Data with Ledger, Certificates and a Partner Profile, Workforce Service, the member edition of The Canopy Report, and invitations to the annual gala. Membership starts at $15,000 a year.'),
  ('How does funding work?','You commit any amount from $7,500 a year. Each confirmed Share sends $150 to the nonprofit that hosted it. Try the '+A('pricing','funding calculator')+'.'),
  ('Is this paying for volunteering?','No. Volunteers are never paid. Each funded Share is a grant to the nonprofit that hosted the work, to cover what it takes to run it.'),
  ('When are we billed?','Only as nonprofits confirm the service. A commitment sets a ceiling, not a prepayment.'),
  ('What if our commitment doesn’t fill in time?','Unfilled dollars are never spent. They roll over or are refunded, as your contract sets. We show an estimated fill time before you commit and update it monthly.'),
  ('Why do large commitments open by quarter?','So each quarter is matched to service nonprofits have actually planned, rather than rushing work to fill a number.'),
  ('Can we adopt Shares that are already confirmed?','Sometimes, in limited numbers, to keep a slow portfolio moving. Adoption is capped for each partner and reported separately. Funding new service always comes first.'),
  ('Can our employees take part?','Yes. Workforce Service is included in membership. Employee service is confirmed and measured the same way as anyone else’s.'),
  ('Does this replace our giving platform?','No. Keep the tools you use for giving and volunteering. Germination adds confirmation, a standard measure and reports that hold up.'),
  ('How do we report it?','Every number in your dashboard traces back to individual Shares on the Registry. Reports, certificates and your Partner Profile draw from the same record.'),
 ]),
 ('nonprofits','For nonprofits',[
  ('Does it cost anything?','No. Hosting and confirming service is always free.'),
  ('How do we receive grants?','When a company funds a Share you hosted and confirmed, a grant goes to your organization. See '+A('nonprofits','For nonprofits')+'.'),
  ('How much work is confirmation?','Uploads arrive matched to your own roster, so most confirmations take one step. Ledger follows up with volunteers when something doesn’t match.'),
  ('Can we use the record with our own funders?','Yes. Shares you hosted can go straight into board updates and grant reports, each with a serial number a funder can check.'),
 ]),
 ('volunteers','For volunteers',[
  ('Is it free?','Yes. Volunteers are never charged and never paid.'),
  ('How do I earn a Share?','Upload what you did with evidence, the organization you served confirms it, and it’s measured and issued to you. See '+A('volunteers','For volunteers')+'.'),
  ('Who can see my record?','You choose: private, a pseudonymous ID (the default) or your name.'),
  ('What can I do with my Shares?','Send a private link to a school or employer as proof of your service. As your record grows, it opens access to experiences and events. Shares are never spent.'),
  ('Can high school students take part?','Yes, through The Germination Project. Students are never named publicly, and recognition is by team.'),
 ]),
 ('registry','The Registry and privacy',[
  ('What is public?','Each Share’s serial number, size, type of service, host, date, who confirmed it, who funded it and a pseudonymous volunteer ID. See '+A('registry','The Registry')+'.'),
  ('What is never public?','Volunteer names (unless they choose), contact details, exact addresses, evidence files and sign-in sheets, and anything about the people served.'),
  ('Can I delete my account?','Yes. Deleting unlinks your identity from your Shares. The anonymous Shares stay so the public record stays complete.'),
 ]),
 ('spotlight','Spotlight and events',[
  ('What is The Canopy Report?','Our quarterly report on civic service: where it’s happening, what it’s doing and who is funding it. The public edition is free. Members get the full edition. See '+A('spotlight','Spotlight')+'.'),
  ('What is the annual gala?','An evening in Philadelphia that recognizes community changemakers. Members are invited, and tables and sponsorships are available separately.'),
  ('Can our company sponsor an event?','Yes. Event access, gala tables and sponsorships are add-ons, priced by event.'),
 ]),
    ]
def build(link):
    HOME=link('home'); S=sections(link); total=sum(len(q) for _,_,q in S)
    chips=''.join(f'<a href="#{i}">{t}</a>' for i,t,_ in S)
    hero=f'''<!-- Hero -->
<div class="fq-hero"><div class="wrap">
<div class="in-1" style="font-size: 13px; color: #9FB397"><a href="{HOME}" style="color: #9FB397; text-decoration: none">Home</a> / FAQ</div>
<h1 class="serif in-2">Questions, <i>answered.</i></h1>
<label class="fq-search in-3"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="fq-q" type="search" placeholder="Search questions" aria-label="Search questions"><span class="ct" id="fq-ct">{total} QUESTIONS</span></label>
<nav class="chips in-4" aria-label="FAQ sections">{chips}</nav>
</div></div>'''
    side=''.join(f'<a href="#{i}">{t}<span>{len(q)}</span></a>' for i,t,q in S)
    body=''
    for k,(i,t,qs) in enumerate(S):
        items=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in qs)
        body+=f'<section class="fq-sec rv" id="{i}"><div class="hd"><span class="n">{k+1:02d}</span><h2>{t}</h2><small>{len(qs)} questions</small></div>{items}</section>'
    main=f'''<!-- Questions -->
<div class="fq-body"><div class="wrap fq-g">
<nav class="fq-side" aria-label="Sections">{side}</nav>
<div>{body}<div class="fq-none">No questions match that. Try another word, or <a href="{link("demo")}" style="color: #3F6F12">book a call with us</a>.</div></div>
</div></div>'''
    cta=f'''<!-- CTA -->
<section style="overflow: clip; background: radial-gradient(60% 90% at 50% 120%, rgba(215,223,35,.3) 0%, rgba(215,223,35,0) 60%), #0F2311; color: #FFFFFF; text-align: center; padding: clamp(80px, 7vw, 120px) {PAD}">
<div class="rv" style="max-width: 820px; margin: 0 auto; display: flex; flex-direction: column; align-items: center; gap: 22px">
<h2 class="serif h2">Still have a <span style="font-style: italic; color: #D7DF23">question?</span></h2>
<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center"><a href="{link("demo")}" class="btn-lime">Book a demo</a><a href="{link('about')}" class="btn-line-dark">About us →</a></div>
</div></section>'''
    return f'<div class="fq-root" style="font-family: Inter, system-ui, sans-serif; color: {INK}; background: #FFFFFF; width: 100%; overflow-x: clip">\n'+'\n\n'.join([gnav(link,'light','faq'),hero,main,cta,footer(link)])+'\n</div>'
H=int(sys.argv[1]) if len(sys.argv)>1 else 4000
write('FAQ.dc.html','faq.html','FAQ',build,open(HERE+'/faq.css').read(),open(HERE+'/faq_extra.js').read(),H)
print('written')
