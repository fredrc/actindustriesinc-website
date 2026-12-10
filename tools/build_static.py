#!/usr/bin/env python3
"""Build the static GitHub Pages copy of actindustriesinc.com.

The live site is PHP on Hostinger: each page is a top-level `*.php` file that
includes inc/header.php, inc/navbar.php and inc/footer.php. GitHub Pages cannot
run PHP, so this script:

  1. copies static assets (css, js, images, fonts, rev, plain .html) from an
     extracted Hostinger backup of public_html,
  2. fetches each top-level page *rendered* from the live site and saves it as
     `<name>.html`, rewriting `<name>.php` links to `<name>.html`.

Skipped: PHP mail handlers (send-mail*.php, test-mail.php), PHPMailer/vendor,
backup/, *.bak, .htaccess, macOS metadata. Do not crawl the site instead: its
.htaccess sends every unknown path to index.php with a 200, so a crawler loops.

Usage: python3 -I tools/build_static.py <extracted public_html> [OUT_DIR=docs]
"""
import os, re, shutil, sys, urllib.request

# HISTORICAL. docs/ has been hand-edited since 2026-12-09 and the domain now serves this repo,
# not the PHP site, so a re-run would overwrite every fix with a copy of itself. See AGENTS.md.
if "--i-understand-this-overwrites-docs" not in sys.argv:
    sys.exit("build_static.py is historical; do not run it. docs/ is the source now (see AGENTS.md).")
sys.argv = [a for a in sys.argv if a != "--i-understand-this-overwrites-docs"]

SRC = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "docs"
LIVE = "https://actindustriesinc.com/"
ASSET_DIRS = ["css", "js", "images", "fonts", "rev"]
# Qodify template demo pages, never linked from the real site; removed 2026-12-09
TEMPLATE_DEMOS = {"1-column-blog.php", "2-column-slider.php", "2-column.php", "3-column-blog.php", "3-column-slider-wide.php", "3-column-slider.php", "3-column-wide.php", "3-column.php", "4-column-slider-wide.php", "4-column-slider.php", "4-column-wide.php", "4-column.php", "default.php", "faq.php", "home-modern.php", "index-2.php", "index-3.php", "index-4.php", "index-5.php", "it-agency.php", "left-sidebar.php", "masonry-wide.php", "masonry.php", "product-design.php", "product-inovation.php", "qa-testing.php", "right-sidebar.php", "software-solution.php", "standard-wide.php", "standard.php", "team-signal.php", "tech-solutions.php"}
SKIP_PAGES = TEMPLATE_DEMOS | {"pricing-plan.php", "web-development.php", "app-development.php", "mobile-development.php", "team-single.php", "yourself-everyone-else-is-already-marketing-taken.php",
              "send-mail.php", "send-mail_smtp.php", "test-mail.php",
              "subscribe.php", "unsubscribe.php"}  # mail handlers, and orphan pages removed 2026-12-09

os.makedirs(OUT, exist_ok=True)
for d in ASSET_DIRS:
    src = os.path.join(SRC, d)
    if os.path.isdir(src):
        shutil.copytree(src, os.path.join(OUT, d), dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(".DS_Store", "__MACOSX", "*.bak", "*.php"))

pages = sorted(f for f in os.listdir(SRC) if f.endswith(".php") and f not in SKIP_PAGES)
for f in os.listdir(SRC):
    if f.endswith((".html", ".png", ".ico", ".txt", ".xml")) and os.path.isfile(os.path.join(SRC, f)):
        shutil.copy2(os.path.join(SRC, f), OUT)

# links the live site had to pages that never existed (Hostinger silently showed the homepage)
DEAD = {"ai-services": "artificial-intelligence", "ilogodesign": "logo-design", "bpo": "bpo-services", "2-column-blog": "3-column-blog", "team": "our-team"}
names = {p[:-4] for p in pages} | {f[:-5] for f in os.listdir(OUT) if f.endswith(".html")}
link_re = re.compile(r'''((?:href|action)\s*=\s*["'])(?:https?://(?:www\.)?actindustriesinc\.com/)?([\w.-]+)\.php''', re.I)
ajax_re = re.compile(r'''(url\s*:\s*["'])([\w.-]+)\.php''')

def fix(m):
    if m.group(2) in DEAD:
        return m.group(1) + DEAD[m.group(2)] + ".html"
    return m.group(1) + (m.group(2) + ".html" if m.group(2) in names else m.group(2) + ".php")

failed = []
for p in pages:
    try:
        req = urllib.request.Request(LIVE + p, headers={"User-Agent": "Mozilla/5.0 (static-build)"})
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode("utf-8", "replace")
    except Exception as e:
        failed.append((p, e)); continue
    html = link_re.sub(fix, html)
    html = ajax_re.sub(fix, html)
    # contact-us: drop the dead mail script (no form on the page; its PHP handler cannot run on Pages)
    html = re.sub(r'\n?\s*<script src="https://code\.jquery\.com/jquery-3\.6\.0\.min\.js"></script>\s*<!-- Toastr JS -->\s*<script src="[^"]*toastr\.min\.js"></script>\s*<script>\s*function save_category\(\).*?</script>', "", html, flags=re.S)
    html = re.sub(r'<link rel="stylesheet" href="[^"]*toastr\.min\.css">\n?', "", html)
    # drop a leftover GoDaddy analytics script with a broken relative path (404s everywhere)
    html = re.sub(r'<script[^>]*wsimg[^>]*>\s*</script>\s*', "", html)
    with open(os.path.join(OUT, p[:-4] + ".html"), "w", encoding="utf-8") as fh:
        fh.write(html)
    print("page", p[:-4] + ".html")

# 404.html was hand-rebuilt 2026-12-09 from about-us.html (template 404 had the demo menu).
# Rebuilding from the live site would bring the template version back; restore docs/404.html from git instead.
# 404.html: redirect old *.php addresses to the .html pages
snip = open(os.path.join(os.path.dirname(__file__), "php_redirect_snippet.html")).read()
p404 = os.path.join(OUT, "404.html")
s = open(p404, encoding="utf-8").read()
i = s.lower().index("<head>") + len("<head>")
open(p404, "w", encoding="utf-8").write(s[:i] + "\n" + snip + s[i:])

open(os.path.join(OUT, ".nojekyll"), "w").close()
print(f"\n{len(pages) - len(failed)} pages built, {len(failed)} failed")
for p, e in failed:
    print("FAILED", p, e)
