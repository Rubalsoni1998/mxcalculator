#!/usr/bin/env python3
"""Add depth content (extra sections, FAQs, sources) and a health information notice to calculator pages. Idempotent.

Content lives in depth_a.py / depth_b.py / depth_c.py. Run after apply_step3.py and before finalize.py.
Set MEDICAL_REVIEWER below only when a real, credentialed person has actually reviewed the health pages; it then adds a
visible "Medically reviewed by" line. Leave it as None otherwise (the notice below makes no review claim).
"""
import re, os, json, html
from depth_a import DEPTH_A
from depth_b import DEPTH_B
from depth_c import DEPTH_C

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', 'public'))
UPDATED_ISO, UPDATED_HUMAN = '2026-12-04', 'December 4, 2026'
MEDICAL_REVIEWER = None   # e.g. ('Dr. Jane Doe, MD', '2026-12-10', 'December 10, 2026')
DEPTH_MARK, HEALTH_MARK = '<!--seo:depth-->', '<!--seo:healthnote-->'

DEPTH = {}
for d in (DEPTH_A, DEPTH_B, DEPTH_C): DEPTH.update(d)

# slug -> sentence tailored to the topic (added to the general notice)
HEALTH = {
 'army-body-fat': 'Tape-measure body fat estimates can be several percentage points off.',
 'baby-growth-percentile': 'Percentiles describe how a child compares with a reference group. A healthy child can sit at any percentile, so only a pediatrician can judge growth.',
 'bac': 'Never use an estimate to decide whether it is safe to drive. Impairment starts below the legal limit, and the only safe amount to drink before driving is none.',
 'bmi': 'BMI is a screening measure and does not diagnose any condition.',
 'bmr': 'Calorie estimates are averages. Do not use them to follow a very low-calorie diet without medical supervision.',
 'body-fat': 'Formula-based body fat estimates can be several percentage points off.',
 'body-surface-area': 'Never use this result to choose or change a medicine dose. Dosing must be set by the treating clinician and pharmacist.',
 'body-type': 'Body shape measures are screening tools and do not diagnose any condition.',
 'calorie': 'Calorie targets are estimates. Do not follow a very low-calorie plan without medical supervision.',
 'calories-burned': 'Calories burned are estimates and vary widely between people and devices.',
 'carbohydrate': 'If you have diabetes or take glucose-lowering medicine, talk to your care team before changing how much carbohydrate you eat.',
 'conception': 'Date estimates cannot confirm a pregnancy or be used for contraception.',
 'due-date': 'A due date is an estimate. Your provider may adjust it after an ultrasound.',
 'fat-intake': 'If you have a heart condition, high cholesterol or a digestive disorder, ask your care team before changing your fat intake.',
 'gfr': 'An eGFR result alone cannot diagnose kidney disease. Diagnosis and staging need repeated tests and a clinician.',
 'healthy-weight': 'A weight range is a screening guide and does not apply in the same way to children, pregnancy, older adults or very muscular people.',
 'ideal-weight': 'Ideal weight formulas are historical estimates and are not health targets for any individual.',
 'keto': 'A ketogenic diet is not suitable for everyone. Ask a clinician first if you have diabetes, kidney, liver or pancreas disease, take medicine, or are pregnant or breastfeeding.',
 'lean-body-mass': 'Formula-based lean mass estimates can be several kilograms off.',
 'macro': 'Macro targets are estimates. If you have a medical condition or take medicine, ask your care team before changing your diet.',
 'one-rep-max': 'Heavy lifting carries injury risk. Warm up, use a spotter or safety bars, and ask a qualified coach if you are unsure.',
 'overweight': 'Do not start a very low-calorie plan without medical supervision.',
 'ovulation': 'Cycle-based predictions cannot be used for contraception and can be wrong when cycles vary.',
 'period': 'Predictions cannot be used for contraception. See a clinician for missed periods, very heavy bleeding or severe pain.',
 'pregnancy': 'Follow your own provider\'s schedule and advice. Contact your provider urgently if you have bleeding, severe pain or reduced movement.',
 'pregnancy-conception': 'Date estimates cannot confirm a pregnancy or be used for contraception.',
 'pregnancy-weight-gain': 'Recommended gain varies with your health and any complications, so follow your provider\'s advice.',
 'protein': 'People with kidney disease, liver disease or on certain medicines should ask a clinician before raising protein intake.',
 'target-heart-rate': 'Stop exercising and get medical help for chest pain, severe breathlessness, fainting or an irregular heartbeat. Some medicines change heart rate.',
 'tdee': 'Energy estimates are averages. Do not follow a very low-calorie plan without medical supervision.',
 'water-intake': 'Needs vary with climate, activity, health and medicines. Follow your clinician\'s advice if you have a heart, kidney or other condition that affects fluids.',
 'weight-loss': 'Do not start a very low-calorie plan without medical supervision. Ask a clinician first if you are pregnant, are under 18 or have a medical condition.',
}

HEALTH = {k + '-calculator': v for k, v in HEALTH.items()}

def health_note(slug):
    rev = ''
    if MEDICAL_REVIEWER:
        who, iso, human = MEDICAL_REVIEWER
        rev = f' Medically reviewed by {html.escape(who)} on <time datetime="{iso}">{human}</time>.'
    return (f'{HEALTH_MARK}<div class="example health-notice"><p><strong>Health information notice.</strong> '
            'This page explains how the calculation works using published guidance (see Sources where listed). It is educational information, '
            'not medical advice, and it cannot diagnose or treat any condition. '
            f'{html.escape(HEALTH[slug])} '
            'If a result worries you, or you are pregnant, managing a medical condition or taking medicine, speak with a doctor or other qualified clinician. '
            f'In an emergency, contact your local emergency services.{rev}</p></div>')

def bump_dates(h):
    h = re.sub(r'(<time datetime=")[^"]*(">)[^<]*(</time>)', rf'\g<1>{UPDATED_ISO}\g<2>{UPDATED_HUMAN}\g<3>', h, count=1)
    h = re.sub(r'"dateModified":"[^"]*"', f'"dateModified":"{UPDATED_ISO}"', h)
    return h

def add_faqs_jsonld(h, faqs):
    def patch(m):
        try: obj = json.loads(m.group(1))
        except Exception: return m.group(0)
        nodes = obj['@graph'] if isinstance(obj, dict) and '@graph' in obj else [obj]
        hit = False
        for n in nodes:
            if isinstance(n, dict) and n.get('@type') == 'FAQPage':
                n['mainEntity'] += [{"@type": "Question", "name": q['q'], "acceptedAnswer": {"@type": "Answer", "text": q['a']}} for q in faqs]
                hit = True
        if not hit: return m.group(0)
        return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', patch, h, flags=re.S)

def process(slug):
    f = f'{ROOT}/calculators/{slug}.html'
    h = open(f, encoding='utf8').read(); orig = h
    d = DEPTH.get(slug)
    if d and DEPTH_MARK not in h:
        anchor = '<h2>Frequently Asked Questions</h2>'
        assert anchor in h, slug
        h = h.replace(anchor, f'{DEPTH_MARK}\n      {d["sections"]}\n      {anchor}', 1)
        faq_html = ''.join(f'<details class="faq-item"><summary>{html.escape(q["q"])}</summary><p>{html.escape(q["a"])}</p></details>' for q in d['faqs'])
        start = h.find(anchor); seg = h[start:]
        m = re.search(r'<div class="faq">(.*?)</div>', seg, re.S); assert m, slug
        h = h[:start] + seg[:m.end(1)] + faq_html + seg[m.end(1):]
        h = add_faqs_jsonld(h, d['faqs'])
        if d.get('sources'):
            items = ''.join(f'<li><a href="{html.escape(s["url"])}" rel="noopener" target="_blank">{html.escape(s["title"])}</a></li>' for s in d['sources'])
            if 'class="sources"' in h:
                h = re.sub(r'(<ul class="sources">.*?)(</ul>)', lambda m: m.group(1) + items + m.group(2), h, count=1, flags=re.S)
            else:
                h = h.replace('<h2>Related Calculators</h2>', f'<h2>Sources</h2>\n      <ul class="sources">{items}</ul>\n      <h2>Related Calculators</h2>', 1)
    if slug in HEALTH and HEALTH_MARK not in h:
        m = re.search(r'<p class="byline">.*?</p>', h, re.S)
        assert m, slug
        h = h[:m.end()] + '\n      ' + health_note(slug) + h[m.end():]
    if h != orig:
        h = bump_dates(h)
        open(f, 'w', encoding='utf8').write(h)
        return True
    return False

changed = [s for s in sorted(set(DEPTH) | set(HEALTH)) if process(s)]
print('updated', len(changed), 'pages')
