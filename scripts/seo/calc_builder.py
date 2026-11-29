#!/usr/bin/env python3
"""Builds ONE new calculator page from a spec in scripts/seo/calcs/<slug>.py and registers it everywhere.
Usage: python3 scripts/seo/calc_builder.py <slug>      (idempotent; safe to re-run)
Spec module must define SPEC (dict) and JS (str). See calcs/w4-withholding-calculator.py."""
import sys, os, re, json, html, importlib.util, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PUB = f'{ROOT}/public'; SRC = f'{ROOT}/assets-src'
BASE = 'child-tax-credit-calculator'          # skeleton page (head, header, footer, css)
TODAY_ISO, TODAY_HUMAN = '2026-11-27', 'November 27, 2026'
TIP = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" width="16" height="16"><circle cx="12" cy="12" r="10"></circle><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path><path d="M12 17h.01"></path></svg>'
e = lambda s: html.escape(s, quote=True)

# ---------- form helpers ----------
def _label(id, label, tip):
    t = f'<span class="help-icon tooltip" data-tooltip="{e(tip)}">{TIP}</span>' if tip else ''
    return f'<label class="form-label" for="{id}">{e(label)}{t}</label>'
def money(id, label, val, tip='', step=100):
    return (f'<div class="form-group">{_label(id,label,tip)}<div class="input-wrapper input-icon-wrapper"><span class="input-icon">$</span>'
            f'<input type="number" id="{id}" class="has-icon" value="{val}" min="0" step="{step}" inputmode="decimal"></div></div>')
def num(id, label, val, tip='', mn=0, mx=100, step=1):
    return f'<div class="form-group">{_label(id,label,tip)}<input type="number" id="{id}" value="{val}" min="{mn}" max="{mx}" step="{step}" inputmode="decimal"></div>'
def select(id, label, opts, tip=''):
    o = ''.join(f'<option value="{v}"{" selected" if s else ""}>{e(t)}</option>' for v, t, s in opts)
    return f'<div class="form-group">{_label(id,label,tip)}<select id="{id}">{o}</select></div>'
def text(id, label, val, tip='', ph=''):
    return f'<div class="form-group">{_label(id,label,tip)}<input type="text" id="{id}" value="{e(val)}" placeholder="{e(ph)}" autocomplete="off" autocapitalize="off" spellcheck="false"></div>'
def pair(a, b): return f'<div class="form-grid-2">{a}{b}</div>'

def load(slug):
    p = f'{HERE}/calcs/{slug}.py'
    spec = importlib.util.spec_from_file_location('c', p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    js = m.JS
    if '/*MATHLIB*/' in js: js = js.replace('/*MATHLIB*/', open(f'{HERE}/calcs/mathlib.js', encoding='utf8').read())
    return m.SPEC, js

def faq_html(f): return '<div class="faq">' + ''.join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in f) + '</div>'
def plain(s): return html.unescape(re.sub(r'<[^>]+>', '', s))

def build_page(S, slug):
    h = open(f'{PUB}/calculators/{BASE}.html', encoding='utf8').read()
    url = f'https://mxcalculator.com/calculators/{slug}.html'
    title = S['meta_title'] if len(S['meta_title']) + 16 > 62 else S['meta_title'] + ' | Mx Calculator'
    desc = S['desc']
    # head: title, description, canonical, og/twitter
    head_end = h.index('<script type="application/ld+json">')
    head = h[:head_end]
    head = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', head, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + e(desc), head)
    head = head.replace(f'/calculators/{BASE}.html', f'/calculators/{slug}.html')
    head = re.sub(r'(<meta (?:property|name)="(?:og|twitter):title" content=")[^"]*', lambda m: m.group(1) + e(title), head)
    head = re.sub(r'(<meta (?:property|name)="(?:og|twitter):description" content=")[^"]*', lambda m: m.group(1) + e(desc), head)
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "dateModified": TODAY_ISO, "publisher": {"@type": "Organization", "name": "Mx Calculator", "url": "https://mxcalculator.com/"},
         "name": S['h1'], "description": desc, "url": url, "inLanguage": "en-US", "isPartOf": {"@type": "WebSite", "name": "Mx Calculator", "url": "https://mxcalculator.com/"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Mx Calculator", "item": "https://mxcalculator.com/"}, {"@type": "ListItem", "position": 2, "name": S['h1'], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in S['faqs']]}]}
    ld = '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False, separators=(',', ':')) + '</script>'
    rest = h[h.index('</script>', head_end) + 9:]
    rest = rest.replace(f'pages/{BASE}.', f'pages/{slug}.')
    # header
    rest = re.sub(r'<h1>.*?</h1>\s*<p>.*?</p>', f'<h1>{e(S["h1"])}</h1>\n          <p>{e(S["sub"])}</p>', rest, count=1, flags=re.S)
    rest = re.sub(r'(<div class="info-banner">.*?<p>).*?(</p>)', lambda m: m.group(1) + e(S['banner']) + m.group(2), rest, count=1, flags=re.S)
    rest = rest.replace('Family &amp; Income', e(S['card_title'])).replace('Family & Income', e(S['card_title']))
    # form
    a = rest.index('<div class="card-content">'); b = rest.index('<div class="btn-group">')
    rest = rest[:a] + '<div class="card-content">\n          ' + S['form'] + '\n          <div class="note">' + S['note'] + '</div>\n\n          ' + rest[b:]
    rest = rest.replace('<h3>Enter family details</h3>', f'<h3>{e(S["placeholder"])}</h3>')
    rest = rest.replace('How Your Credit Is Used', e(S['chart_title']))
    if S.get('btn'): rest = rest.replace('              Calculate\n            </button>', f'              {e(S["btn"])}\n            </button>', 1)
    if S.get('clear'): rest = rest.replace('onclick="clearForm()">Clear</button>', f'onclick="clearForm()">{e(S["clear"])}</button>', 1)
    # description + footer
    d0 = rest.index('<div class="calc-description">'); d1 = rest.index('</main>')
    byline = f'<p class="byline"><!--seo:byline-->Maintained by the Mx Calculator editorial team · Last updated <time datetime="{TODAY_ISO}">{TODAY_HUMAN}</time></p>'
    rel = ''.join(f'<li><a href="{s}.html">{e(t)}</a></li>' for s, t in S['related'])
    src = ''.join(f'<a href="{u}" target="_blank" rel="noopener">{e(t)}</a>, ' for t, u in S['sources']).rstrip(', ')
    desc_html = (f'<div class="calc-description">\n      {byline}\n      {S["body"]}\n\n      <p>Sources: {src}.</p>\n\n'
                 f'      <h2>Frequently Asked Questions</h2>\n      {faq_html(S["faqs"])}\n      <h2>Related Calculators</h2>\n      <ul class="related-list">{rel}</ul>\n'
                 f'      <p class="disclaimer">{S["disclaimer"]}</p>\n    </div>\n  ')
    rest = rest[:d0] + desc_html + rest[d1:]
    rest = re.sub(r'<p>Child Tax Credit Calculator \| Tax Tool</p>', f'<p>{e(S["h1"])} | {e(S["footer_tag"])}</p>', rest)
    open(f'{PUB}/calculators/{slug}.html', 'w', encoding='utf8').write(head + ld + rest)

def write_assets(slug, js):
    css = open(f'{SRC}/css/pages/{BASE}.css', encoding='utf8').read()
    for base in (SRC, f'{PUB}/assets'):
        os.makedirs(f'{base}/css/pages', exist_ok=True); os.makedirs(f'{base}/js/pages', exist_ok=True)
        open(f'{base}/css/pages/{slug}.css', 'w', encoding='utf8').write(css)
        open(f'{base}/js/pages/{slug}.js', 'w', encoding='utf8').write(js)   # unminified copy; `npm run build` re-minifies from assets-src

def patch_py(path, anchor_re, insert_line):
    s = open(path, encoding='utf8').read()
    if insert_line.strip() in s: return
    m = re.search(anchor_re, s, re.M)
    assert m, f'anchor not found in {path}'
    s = s[:m.end()] + insert_line + s[m.end():]
    open(path, 'w', encoding='utf8').write(s)

def register(S, slug):
    # meta.py
    patch_py(f'{HERE}/meta.py', r"^META\s*=\s*\{\n", f" '{slug}': ({json.dumps(S['meta_title'])}, {json.dumps(S['desc'])}),\n")
    # related.py
    patch_py(f'{HERE}/related.py', r"^RELATED\s*=\s*\{\n", f" '{slug}': {json.dumps([s for s,_ in S['related']])},\n")
    # home page: card list + modal list
    p = f'{PUB}/index.html'; ix = open(p, encoding='utf8').read()
    label = S['home_label']
    if f'calculators/{slug}.html"' not in ix:
        anchor = f'calculators/{S["home_after"]}.html">'
        i = ix.index(anchor); j = ix.index('</li>', i) + 5
        ix = ix[:j] + f'\n                        <li data-kw="{e(S["kw"])}"><a href="calculators/{slug}.html">{e(label)}</a></li>' + ix[j:]
        m = ix.index('id="modalList"'); i = ix.index(anchor, m); j = ix.index('</li>', i) + 5
        ix = ix[:j] + f'<li><a href="calculators/{slug}.html">{e(label)}</a></li>' + ix[j:]
        open(p, 'w', encoding='utf8').write(ix)
    # topic hub (gen_states TOPICS)
    gs = f'{HERE}/gen_states.py'; s = open(gs, encoding='utf8').read()
    if f"'{slug}'" not in s:
        a = f"'{S['hub_after']}'"; i = s.index(a, s.index(f"'{S['hub']}': dict(")); s = s[:i + len(a)] + f", '{slug}'" + s[i + len(a):]
        open(gs, 'w', encoding='utf8').write(s)

def main(slug):
    S, JS = load(slug)
    build_page(S, slug); write_assets(slug, JS); register(S, slug)
    for sc in ('gen_states.py', 'finalize.py', 'gen_llms.py'):
        r = subprocess.run(['python3', f'{HERE}/{sc}'], capture_output=True, text=True, cwd=ROOT)
        print(sc, '->', (r.stdout.strip().splitlines() or [''])[-1], r.stderr.strip()[-300:])
    subprocess.run(['node', f'{ROOT}/scripts/build.js'], cwd=ROOT)
if __name__ == '__main__': main(sys.argv[1])
