# AGENTS.md — actindustriesinc.com website

**Owns:** the ACT Industries Inc public website, hosted on GitHub Pages from `docs/` on `main`.

## How this site was made (2026-12-09)

The original was a PHP theme site ("Qodify" template) on Hostinger. Every page was a top-level
`*.php` file that included `inc/header.php`, `inc/navbar.php` and `inc/footer.php`. GitHub Pages
cannot run PHP, so `tools/build_static.py` took the static assets (css, js, images, fonts, rev)
from the Hostinger backup and saved each page *as rendered by the live server* as `<name>.html`,
rewriting `.php` links to `.html`.

The source backup is **not** in this repo: it lives at `../hostinger-backups/actindustriesinc.com.zip`
(local only). It contains a Gmail SMTP app password in `send-mail.php` and must never be committed.

## Traps

- **Do not crawl the old site.** Its `.htaccess` (WordPress-style) answers every unknown path with
  `index.php` and status 200, so a crawler follows broken relative links forever.
- **Shared header/nav/footer are now copied into all ~70 pages.** A nav or footer change means
  editing every `docs/*.html` (search-and-replace), not one include.
- **No server-side mail.** `subscribe.html` posts to `send-mail.php` and `contact-us.html` has an
  AJAX call to it; neither works on Pages. A form service (e.g. Formspree) is needed if a form
  is wanted.

## Known broken links carried over from the live site

These were already broken on Hostinger (the server silently showed the homepage instead):
`ai-services.php`, `ilogodesign.php`, `team.php`, `2-column-blog.php`, `bpo.php`, and some images
under `images/service-single/` and `rev/assets/index-{2,3,4,5}/`. On Pages they 404.
