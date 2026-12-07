# Germination Shares — website

Marketing site for Germination Shares: 16 static pages, no server code.

## What's in here

| Folder | What it is |
|---|---|
| `site/` | **The live website.** Plain HTML plus `images/`. This is what gets deployed. |
| `src/` | Build scripts, styles and scripts that generate most pages in `site/`. |
| `design-board/` | The Claude Design board versions of each page (`.dc.html`). Kept for reference; images on these point to Claude's storage, so open the board in Claude to view them properly. |
| `vercel.json` | Tells Vercel to publish the `site/` folder as-is. |

Pages: index, exchange, shares, ledger, registry, spotlight, pricing, about, faq, demo, join, corporate-giving, law-firms, health-systems, nonprofits, volunteers.

## Put it live (GitHub + Vercel)

1. **Create a GitHub repository** (private is fine), e.g. `germination-shares-site`.
2. **Upload this folder's contents** to it — drag and drop on github.com works, or:
   ```sh
   git init && git add . && git commit -m "Initial site"
   git branch -M main
   git remote add origin https://github.com/YOUR-ACCOUNT/germination-shares-site.git
   git push -u origin main
   ```
3. **In Vercel**, choose *Add New → Project*, import the repository, leave the framework as *Other*, and deploy. `vercel.json` already points Vercel at `site/`.
4. **Add your domain** under *Project → Settings → Domains*, then set the DNS records Vercel shows you at your domain registrar. HTTPS is automatic.
5. To keep the site private while it's under review, turn on password or Vercel Authentication protection in the project's settings (availability depends on your Vercel plan).

After that, every push to `main` updates the live site within about a minute.

## Before launch

- **Forms don't send yet.** `demo.html` and `join.html` only show a thank-you message. Connect them to a form service (Tally, Formspree, HubSpot) or embed a scheduler (Calendly) for demos.
- **Footer links** for Privacy, Terms and Claim guidelines go nowhere yet. Add those pages (have counsel review the privacy page; the program serves minors).
- **"Sign in"** links to the homepage until the app exists.
- **Sample data** is shown throughout (names, numbers, the dashboard). Decide what stays labeled.
- Add a favicon, link-preview image (Open Graph tags) and analytics.

## Making edits

- **Small text change:** edit the page in `site/` directly, commit, push.
- **Change that touches many pages** (menu, footer, shared styles): edit the source in `src/`, then run
  ```sh
  sh src/build.sh
  ```
  which regenerates every page except the homepage. Requires Python 3; no extra packages.
  - The shared menu lives in `src/gnav.py`; the footer in `src/pagekit.py`.
  - **The homepage (`site/index.html`) is edited by hand.** If you change the menu in `gnav.py`, copy the new menu into the homepage too (it sits between `<!-- Nav: shared pinned menu` and `<!-- Hero -->`).
- Claude Code can do all of this for you: open the repository and describe the change.

## Standing content rules

Keep these when editing copy:
- Money to nonprofits is a **grant**; volunteers are never paid.
- The method is proprietary; never call it public.
- Adoption of already-confirmed Shares stays secondary to funding new service.
- No launch-offer commitments (founding pricing, seat counts).
- Palette: light green, dark green, lime/gold, occasional black. No blue or amber.
