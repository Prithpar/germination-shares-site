"""Shared menu and footer for the Civic Cup version of the site."""
import re, sys

CARET = '<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true" class="gn-caret"><path d="M1.5 3.5L5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"></path></svg>'

HOW_ITEMS = (
    '<a href="Shares.dc.html" class="gn-item"><span class="gn-t">Shares</span><span class="gn-d">The unit we score service in</span></a>'
    '<a href="Ledger.dc.html" class="gn-item"><span class="gn-t">Ledger by Germination</span><span class="gn-d">Our AI agent checks and scores every record</span></a>'
    '<a href="Registry.dc.html" class="gn-item"><span class="gn-t">The Registry</span><span class="gn-d">Look up any Share and the standings</span></a>'
)
ABOUT_ITEMS = (
    '<a href="About.dc.html" class="gn-item"><span class="gn-t">About</span><span class="gn-d">Why we started</span></a>'
    '<a href="FAQ.dc.html" class="gn-item"><span class="gn-t">FAQ</span><span class="gn-d">Common questions</span></a>'
)

NAV = (
    '<nav aria-label="Main" class="gn-desk">'
    '<a href="CivicCup.dc.html" class="gn-top">The Civic Cup</a>'
    '<div class="gn-dd"><button type="button" class="gn-top" aria-haspopup="true">How it works' + CARET + '</button>'
    '<div class="gn-panel"><div class="gn-card">' + HOW_ITEMS + '</div></div></div>'
    '<a href="Spotlight.dc.html" class="gn-top">Spotlight</a>'
    '<div class="gn-dd"><button type="button" class="gn-top" aria-haspopup="true">About' + CARET + '</button>'
    '<div class="gn-panel"><div class="gn-card">' + ABOUT_ITEMS + '</div></div></div>'
    '</nav>\n'
    '<div class="gn-cta"><a href="#top" class="gn-signin">Sign in</a><a href="Enroll.dc.html" class="gn-btn gn-btn-lime">Enroll your firm</a></div>\n'
    '<details class="gn-m"><summary aria-label="Open menu"><span class="gn-burger"><span></span><span></span><span></span></span>Menu</summary><div class="gn-mpanel">'
    '<a href="CivicCup.dc.html" class="gn-mlink">The Civic Cup</a>'
    '<details class="gn-mg"><summary>How it works</summary><div class="gn-ml">' + HOW_ITEMS + '</div></details>'
    '<a href="Spotlight.dc.html" class="gn-mlink">Spotlight</a>'
    '<details class="gn-mg"><summary>About</summary><div class="gn-ml">' + ABOUT_ITEMS + '</div></details>'
    '<div class="gn-mcta"><a href="Enroll.dc.html" class="gn-btn gn-btn-lime">Enroll your firm</a><a href="#top" class="gn-mlink" style="border: 0; text-align: center; font-weight: 500">Sign in</a></div>'
    '</div></details>\n'
    '</div></header>'
)

FL = 'style="color: #9FB397; text-decoration: none"'
COMPACT_LINKS = ''.join(
    f'<a href="{h}" {FL}>{t}</a>' for h, t in [
        ("Main.dc.html", "Home"), ("CivicCup.dc.html", "The Civic Cup"), ("Shares.dc.html", "Shares"),
        ("Ledger.dc.html", "Ledger"), ("Registry.dc.html", "The Registry"), ("Spotlight.dc.html", "Spotlight"),
        ("About.dc.html", "About"), ("FAQ.dc.html", "FAQ"), ("Enroll.dc.html", "Enroll your firm")])


def apply_nav(s):
    a = s.find('<nav aria-label="Main" class="gn-desk">')
    b = s.find('</header>') + len('</header>')
    assert a > 0 and b > a, 'nav not found'
    return s[:a] + NAV + s[b:]


def apply_compact_footer(s, note='© 2026 Germination Shares. Sample data shown.'):
    m = re.search(r'(<!-- Footer \(compact\) -->.*?<div class="wrap"[^>]*>)<span>.*?</span><span style="display: flex; gap: 18px; flex-wrap: wrap">.*?</span></div>', s, re.S)
    assert m, 'compact footer not found'
    new = m.group(1) + f'<span>{note}</span><span style="display: flex; gap: 18px; flex-wrap: wrap">{COMPACT_LINKS}</span></div>'
    return s[:m.start()] + new + s[m.end():]


if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f).read()
        s = apply_nav(s)
        if '<!-- Footer (compact) -->' in s:
            s = apply_compact_footer(s)
        open(f, 'w').write(s)
        print('ok', f)
