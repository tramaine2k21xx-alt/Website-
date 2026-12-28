"""Optional: configure the website's SEO URLs after GitHub Pages supplies its URL."""
from pathlib import Path
from urllib.parse import urlsplit, urljoin
import re, sys, html

root = Path(__file__).resolve().parent
if len(sys.argv) != 2:
    print("Usage: python configure-seo.py https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/")
    raise SystemExit(1)
base = sys.argv[1].rstrip('/') + '/'
parsed = urlsplit(base)
if parsed.scheme != 'https' or not parsed.netloc or parsed.query or parsed.fragment or parsed.username:
    raise SystemExit('Please supply the full HTTPS website URL, with no query or fragment.')

for fname,rel,image in [('index.html','','assets/book-cover.webp'),('colouring.html','colouring.html','assets/jane-colouring-sheet.png')]:
    path = root/fname
    s = path.read_text(encoding='utf-8')
    s = re.sub(r'<!-- GITHUB SEO START -->.*?<!-- GITHUB SEO END -->\n?', '', s, flags=re.S)
    target = html.escape(urljoin(base, rel), quote=True)
    art = html.escape(urljoin(base,image), quote=True)
    tags = f'''<!-- GITHUB SEO START -->
<link rel="canonical" href="{target}">
<meta property="og:url" content="{target}">
<meta property="og:image" content="{art}">
<meta name="twitter:image" content="{art}">
<!-- GITHUB SEO END -->
'''
    s = s.replace('</head>',tags+'</head>')
    s = s.replace('name="twitter:card" content="summary"','name="twitter:card" content="summary_large_image"')
    path.write_text(s, encoding='utf-8')
# Generate sitemap with the new public website URL, not the original host.
sitemap = (root/'sitemap.xml.template').read_text(encoding='utf-8').replace('{{SITE_BASE_URL}}',html.escape(base.rstrip('/')))
(root/'sitemap.xml').write_text(sitemap,encoding='utf-8')
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n',encoding='utf-8')
print('Created sitemap.xml and configured SEO URLs. Upload the changed files to GitHub.')
