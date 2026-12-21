# Germination Shares website

The live marketing site for Germination Shares, built around the 2027 Civic Cup (Philadelphia law-firm pro bono).

## What's here

- `site/` – the published website (plain HTML). Vercel serves this folder; every push to `main` goes live.
  Pages: Home (`index.html`), The Civic Cup, Shares, Ledger, The Registry, Spotlight, About, FAQ, Enroll.
- `design-board/` – the V2 design-board source pages (`*.dc.html`) the site is built from.
- `src/` – the build script that turns the design-board pages into `site/`.
- `vercel.json` – publishes `site/` and redirects old V1 page addresses to their closest V2 page.

## Versions

- `main` – V2, the Civic Cup site (December 2026).
- `v1` branch – the earlier 16-page V1 site, kept as a draft. It is not published.

## Not yet live

- The enrollment form is not connected to anything yet.
