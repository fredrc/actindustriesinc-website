# actindustriesinc.com — static copy for GitHub Pages

Static copy of the ACT Industries Inc website, moved off Hostinger (PHP) to GitHub Pages.

- `docs/` — the published site (Pages serves `main` / `docs`).
- `tools/build_static.py` — **historical, do not run.** It made the first copy of `docs/` from the
  old PHP site; the domain now points here, and re-running it would overwrite every later fix.

Edit the HTML in `docs/` directly from now on. See `AGENTS.md` for what changed in the move and what is still open.

## Adding a page

Anything pushed to `main` is **live within a minute or two** — there is no staging step.

1. Copy an existing simple page in `docs/` (e.g. `policy.html`) to `docs/<new-name>.html`.
   Every page carries its own copy of the header, menu and footer — there are no includes.
2. Replace the content between the `<!-- Breadcrumb -->` block and `<footer id="pq-footer">`,
   and update the breadcrumb `<h1>`.
3. Set a unique `<title>Page Name | Act Industries</title>` and a `<meta name="description">`.
4. Use relative links (`href="other-page.html"`), never `.php` — GitHub Pages serves static files only.
5. Preview locally: `cd docs && python3 -m http.server 8000`, then open http://localhost:8000/<new-name>.html

### Pages for Google Play verification

Typical needs, one page each, linked from the app's Play Console listing:

- **Privacy policy for the app** — e.g. `docs/apps/<app-name>/privacy.html`. Play requires a public URL.
  Pages in a subfolder need `../` in front of every asset and page link (`../css/style.css`).
- **Account / data deletion** — required if the app lets users create an account.
- **`app-ads.txt`** — only if the app shows ads (AdMob); it must sit at the site root: `docs/app-ads.txt`.

`docs/policy.html` is the company's own privacy policy, not an app's — keep app policies separate.
