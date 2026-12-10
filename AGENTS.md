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
- **No forms, no server-side mail.** The old `subscribe`/`unsubscribe` pages (linked from nowhere) and
  the dead `send-mail.php` script on `contact-us` were removed 2026-12-09. A new form would need a
  form service (e.g. Formspree); Pages cannot send mail.

## Old links and .php addresses

- The live site linked to pages that never existed (Hostinger silently showed the homepage). Those
  links now point at real pages: `ai-services`→`artificial-intelligence`, `ilogodesign`→`logo-design`,
  `bpo`→`bpo-services`, `2-column-blog`→`3-column-blog` (`DEAD` in `tools/build_static.py`).
- Old `*.php` addresses (bookmarks, Google) hit GitHub's 404 page, which runs
  `tools/php_redirect_snippet.html` and redirects to the `.html` page. Keep that script in `docs/404.html`.
- Still missing, also missing on Hostinger: some images under `images/service-single/` and
  `rev/assets/index-{2,3,4,5}/`.

## Domain and DNS (switched 2026-12-09)

- Domain registered at **GoDaddy**; DNS is GoDaddy's (`ns13/ns14.domaincontrol.com`). Hostinger only hosted the files.
- `@` → GitHub Pages `A` 185.199.108–111.153; `www` → `CNAME fredrc.github.io`; `docs/CNAME` holds the domain.
- **Email is Google Workspace** (the `aspmx.l.google.com` MX records). Never touch MX/TXT when changing web records.
- `uk` → `A 185.132.36.178` is a Fasthosts (UK) cloud server that served nothing over HTTP on 2026-12-09.
  Possibly something a friend set up on Fred's IONOS VPS; left in place on purpose — ask before removing.

## Cleanup done 2026-12-09 (one commit each — see `git log`)

Removed 38 template pages and 137 unused images; rebuilt `our-services.html` (real overview of the
15 services) and `404.html` (real header/footer, `<base href="/">`); unique `<title>` + meta
description per page; fixed typos, 12 broken service images, the privacy-policy website link; the
"Our Services" menu heading now links to the overview.

## Open content questions (need Fred — facts, not code)

Resolved: the phone number is **+1 (425) 835-2197** (Fred, 2026-12-09). The old `tel:` target
(425) 245-7070 and the policy placeholder were replaced. Address is **30 N Gould St** (was
shown as "0 N Gould St"; fixed same day). Suite "STE N" unverified.
- **Addresses:** the site shows Sheridan, WY and Las Vegas, NV (the Las Vegas one matches the
  2025 W-9). **Never use the Seattle address** from the 2023 EIN notice in the parent folder (Fred).


- Instagram/Twitter/LinkedIn icons link to `#` on 8 pages — need real profile URLs or removal.
- Eight ACT pages are linked from nowhere: achievements, career, employees, infra, management
  (duplicate of mission), mission, our-process, our-team. They make business claims (BBB
  authorization, staff counts, support processes) and `our-team`/`employees` list template names
  ("Leia Organa… Fashion designer"). Decide: link, update, or delete.

## Hostinger

Subscription cancelled 2026-12-09; the plan stays active until **2027-05-20**, then ends. Nothing
depends on it (DNS points to GitHub). The only copy of the old files after that date is the
local backup in `../hostinger-backups/` (not in git).

## Collaborators

- **JCRockDev** (write access, invited 2026-12-09) — Fred's friend, a developer Fred fully trusts.
  Adds pages for his Google Play app verifications. Pushes straight to `main` by design; don't add
  branch protection or PR requirements unless Fred asks. How-to for new pages: `README.md`.
