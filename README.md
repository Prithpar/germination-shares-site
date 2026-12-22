# Germination Shares website

The live marketing site for Germination Shares, for anyone who serves, with the 2027 Civic Cup (Philadelphia law-firm pro bono) as the first program.

## What's here

- `site/` – the published website (plain HTML). Vercel serves this folder; every push to `main` goes live.
  Pages: Home (`index.html`), The Civic Cup, Shares, Ledger, The Registry, Spotlight, About, FAQ, Enroll, Create an account, Sign in.
- `design-board/` – the V2 design-board source pages (`*.dc.html`) the site is built from.
- `src/` – the build script that turns the design-board pages into `site/` (`build_final.py` runs it; the home page source is `HomeGeneral.dc.html`).
- `vercel.json` – publishes `site/` and redirects old V1 page addresses to their closest V2 page.

## Versions

- `main` – V2, the Civic Cup site (December 2026).
- `v1` branch – the earlier 16-page V1 site, kept as a draft. It is not published.

## Not yet live

- The enrollment, create-account and sign-in forms are not connected to anything yet; submissions are not saved.
- Share search on the Registry page is a visual only. Searching will need an account on the platform.
