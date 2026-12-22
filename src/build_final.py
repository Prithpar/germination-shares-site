import sys,re; sys.path.insert(0,'src'); import build_site as B
B.SRC='/home/claude/draft/final'; B.OUT='/home/claude/draft/site'
B.PAGES['SignUp']=('create-account.html','Sign-up form for a Germination Shares account, for volunteers, students and professionals, with the three steps to earning Shares.')
B.PAGES['SignIn']=('sign-in.html','Sign-in page for Germination Shares, by email link, with an option to create an account.')
B.PAGES['HomeGeneral']=('index.html','')
for n in B.PAGES:
    if n in('Main','HomeGeneral'): continue
    B.build(n)
# forms on the sign-up page behave like the enrollment form
for q in('create-account','sign-in'):
    p=B.OUT+'/'+q+'.html'; s=open(p).read(); s=re.sub(r'<(input|select|textarea) name="(\w+)"',r'<\1 id="f-\2" name="\2"',s); i=s.rindex('</script>'); s=s[:i]+B.ENROLL_JS+'</script>\n'+B.HOT+s[i+9:]; open(p,'w').write(s)
h=open('old_index.html').read(); m=open('final/HomeGeneral.dc.html').read(); b=B.home_static(m[m.find('</helmet>')+9:m.find('</x-dc>')])
for k,v in B.BLOBS.items(): b=b.replace(k,v)
b=B.links(b); assert '.dc.html' not in b and '/_blob' not in b
i=h.index('<body>')+7; j=h.index('\n<script>\n',i); open(B.OUT+'/index.html','w').write(h[:i]+b.strip()+h[j:])
