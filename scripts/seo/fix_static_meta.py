#!/usr/bin/env python3
"""Titles and Open Graph / Twitter tags for the static pages (about, contact, privacy, terms, 404). Idempotent."""
import os, re, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public'))
IMG = 'https://mxcalculator.com/assets/img/og-image.png'
TITLES = {'contact.html': 'Contact Mx Calculator | Questions, Corrections & Requests',
          'terms.html': 'Terms of Use | Mx Calculator Free Online Calculators'}
q = lambda s: html.escape(s, quote=True)

for name in ['about.html', 'contact.html', 'privacy.html', 'terms.html', '404.html']:
    f = f'{ROOT}/{name}'; h = open(f, encoding='utf8').read(); o = h
    if name in TITLES:
        h = re.sub(r'<title>.*?</title>', f'<title>{html.escape(TITLES[name], quote=False)}</title>', h, count=1)
    title = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)).strip()
    dm = re.search(r'<meta name="description" content="(.*?)">', h)
    desc = html.unescape(dm.group(1)) if dm else 'The page you are looking for does not exist. Browse all free calculators on Mx Calculator.'
    cm = re.search(r'<link rel="canonical" href="(.*?)">', h)
    if 'og:title' not in h:
        tags = ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="Mx Calculator">',
                f'<meta property="og:title" content="{q(title)}">', f'<meta property="og:description" content="{q(desc)}">']
        if cm: tags.append(f'<meta property="og:url" content="{cm.group(1)}">')
        tags += [f'<meta name="twitter:title" content="{q(title)}">', f'<meta name="twitter:description" content="{q(desc)}">']
        if name == '404.html':
            tags += [f'<meta property="og:image" content="{IMG}">', f'<meta name="twitter:image" content="{IMG}">', '<meta name="twitter:card" content="summary_large_image">']
        block = '\n  '.join(tags) if name != '404.html' else ''.join(tags)
        if name == '404.html':
            h = h.replace('<meta name="robots" content="noindex">', '<meta name="robots" content="noindex">' + block, 1)
        else:
            h = h.replace('<meta property="og:image" content', block.replace('\n  ', '\n  ') + '\n  <meta property="og:image" content', 1) if False else \
                re.sub(r'(\n\s*)(<meta property="og:image" content)', lambda m: m.group(1) + block.replace('\n  ', m.group(1)) + m.group(1) + m.group(2), h, count=1)
    if h != o: open(f, 'w', encoding='utf8').write(h); print('updated', name)
