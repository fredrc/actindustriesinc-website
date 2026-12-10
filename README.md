# actindustriesinc.com — static copy for GitHub Pages

Static copy of the ACT Industries Inc website, moved off Hostinger (PHP) to GitHub Pages.

- `docs/` — the published site (Pages serves `main` / `docs`).
- `tools/build_static.py` — rebuilds `docs/` from a Hostinger `public_html` backup plus the
  rendered pages of the live PHP site. Only needed while the PHP site is still live.

Edit the HTML in `docs/` directly from now on. See `AGENTS.md` for what changed in the move and what is still open.
