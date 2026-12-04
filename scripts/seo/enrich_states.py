#!/usr/bin/env python3
"""Adds a data-driven "What this means in <State>" section to every state sales-tax and property-tax page.

Every figure is computed from the same tables gen_states.py uses (Tax Foundation rates, property-tax data in the calculator JS),
so the text differs per state in substance (numbers, rank, neighbour comparison), not just in the state name.
Idempotent: pages that already contain the marker are rewritten, not duplicated. Run:  python3 scripts/seo/enrich_states.py
"""
import os, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'gen_states.py'), encoding='utf8').read()
exec(src[:src.index('def slug(n)')])           # data tables only (SALES, PROP, ADJ, ABBR, NATIONAL_AVG, ROOT)
def slug(n): return n.lower().replace(' ', '-')
def neighbors(n, table, key):
    if n in ADJ: return [ABBR[a] for a in ADJ[n].split()][:6]
    others = sorted((k for k in table if k != n), key=lambda k: abs(table[k][key] - table[n][key]))
    return others[:4]
esc = html.escape
pct = lambda x, d=2: f'{x:.{d}f}%'
usd = lambda x: f'${x:,.0f}'
usd2 = lambda x: f'${x:,.2f}'
START, END = '<!--mx-compare-->', '<!--/mx-compare-->'
def pick(n, variants, salt=0):
    return variants[(sum(ord(c) for c in n) * 7 + salt) % len(variants)].format(n=esc(n))

def names(lst):
    lst = list(lst)
    return lst[0] if len(lst) == 1 else ', '.join(lst[:-1]) + ' and ' + lst[-1]

def sales_section(n):
    d = SALES[n]; s, l, c, rk = d['state'], d['local'], d['combined'], d['rank']
    nb = neighbors(n, SALES, 'combined'); nbc = [SALES[x]['combined'] for x in nb]
    nb_avg = sum(nbc) / len(nbc)
    hi = max(nb, key=lambda x: SALES[x]['combined']); lo = min(nb, key=lambda x: SALES[x]['combined'])
    where = 'among the highest-taxed states' if rk <= 10 else 'on the higher side' if rk <= 20 else 'near the middle' if rk <= 30 else 'on the lower side' if rk <= 40 else 'among the lowest-taxed states'
    out = [f'<h2>{pick(n, ["What the numbers mean in {n}", "Putting the {n} numbers in context", "What this means for a {n} household", "Reading the {n} figures"], 6)}</h2>']
    if c == 0:
        out.append(f'<p>{esc(n)} has no general sales tax at the state or local level, so a $1,000 purchase costs $1,000 at the register. '
                   f'Among its comparison states the combined average rate is {pct(nb_avg)}, so on $30,000 of yearly taxable spending a typical neighbour would pay about {usd(30000*nb_avg/100)} in sales tax. '
                   f'Check item-specific taxes (lodging, vehicles, alcohol, fuel) because a missing general tax does not mean every purchase is untaxed.</p>')
    else:
        e30, e50 = 30000 * c / 100, 50000 * c / 100
        nat30 = 30000 * NATIONAL_AVG / 100
        diff30 = e30 - nat30
        cmp_nat = f'about {usd(abs(diff30))} {"more" if diff30 > 0 else "less"} than the same spending would cost at the {NATIONAL_AVG}% national average' if abs(diff30) >= 1 else 'about the same as at the national average'
        out.append(f'<p>With an average combined rate of {pct(c)}, {esc(n)} ranks {rk} of 50 (1 is highest), which puts it {where}. '
                   f'A household that spends $30,000 a year on taxable goods would pay roughly {usd(e30)} in sales tax at that average, {cmp_nat}. '
                   f'At $50,000 of taxable spending the figure is about {usd(e50)}.</p>')
        if s > 0 and l > 0:
            share = l / c * 100
            out.append(f'<p>Local taxes make up about {share:.0f}% of the combined average, so where you shop matters: the {pct(s)} state rate is the floor, and the typical local add-on is {pct(l)}. '
                       f'Use the custom-rate option in the calculator with the exact rate for your city or county.</p>')
        elif s == 0:
            out.append(f'<p>All of the tax in {esc(n)} comes from local governments (average {pct(l)}), so two stores in different towns can charge different rates. Enter your local rate in the calculator for an exact figure.</p>')
        elif l == 0:
            with_local = [x for x in nb if SALES[x]['local'] > 0]
            out.append(f'<p>The {pct(s)} state rate applies statewide with no general local add-on, so the amount at checkout is the same in every city. '
                       f'{len(with_local)} of the {len(nb)} comparison states ({esc(names(nb))}) add local tax on top of their state rate, which makes budgeting in {esc(n)} simpler than there.</p>')
    gap_hi, gap_lo = abs(SALES[hi]['combined'] - c), abs(SALES[lo]['combined'] - c)
    if c == 0 and SALES[hi]['combined'] > 0:
        out.append(f'<p>Compared with neighbouring {esc(names(nb))}, the highest combined average is {esc(hi)} at {pct(SALES[hi]["combined"])}, which would add {usd2(1000*SALES[hi]["combined"]/100)} of tax to a $1,000 purchase.</p>')
    elif c != 0:
        rel = 'above' if c > nb_avg + 0.005 else 'below' if c < nb_avg - 0.005 else 'in line with'
        extra = '' if rel == 'in line with' else f' by {abs(c - nb_avg):.2f} points'
        out.append(f'<p>Among {"neighbouring states" if n in ADJ else "the states with the closest rates"} ({esc(names(nb))}), the average combined rate is {pct(nb_avg)}, so {esc(n)} sits {rel} its neighbours{extra}. '
                   f'The spread is widest against {esc(hi if gap_hi >= gap_lo else lo)} ({pct(SALES[hi if gap_hi >= gap_lo else lo]["combined"])}): on a $1,000 purchase that is a difference of {usd2(1000*max(gap_hi, gap_lo)/100)} in tax. '
                   f'Online orders are generally taxed by the state they are delivered to, so the rate that applies is usually where the item ships, not where the seller is.</p>')
    return '\n      '.join(out)

def prop_section(n):
    d = PROP[n]; r, v, rk = d['rate'], d['value'], d['rank']
    rates = [p['rate'] for p in PROP.values()]; vals = [p['value'] for p in PROP.values()]
    avg_rate = sum(rates) / len(rates); avg_val = sum(vals) / len(vals)
    med = v * r / 100
    nb = neighbors(n, PROP, 'rate'); nb_rate = sum(PROP[x]['rate'] for x in nb) / len(nb)
    nb_tax = sum(PROP[x]['value'] * PROP[x]['rate'] / 100 for x in nb) / len(nb)
    hi = max(nb, key=lambda x: PROP[x]['rate']); lo = min(nb, key=lambda x: PROP[x]['rate'])
    tier = 'among the highest-taxed states' if rk <= 10 else 'above the middle of the ranking' if rk <= 22 else 'below the middle of the ranking' if rk <= 38 else 'among the lowest-taxed states'
    val_cmp = 'above' if v > avg_val * 1.05 else 'below' if v < avg_val * 0.95 else 'close to'
    rate_cmp = 'above' if r > avg_rate + 0.005 else 'below' if r < avg_rate - 0.005 else 'close to'
    out = [f'<h2>{pick(n, ["What the numbers mean in {n}", "Putting the {n} numbers in context", "What this means for a {n} homeowner", "Reading the {n} figures"], 8)}</h2>']
    out.append(f'<p>The average effective rate in {esc(n)} is {pct(r)}, which is {rate_cmp} the {pct(avg_rate)} average across all states and ranks {rk} of 50 (1 is highest), {tier}. '
               f'The typical home value used here is {usd(v)}, {val_cmp} the {usd(avg_val)} state average, so the typical annual bill works out to about {usd(med)}, or {usd(med/12)} a month.</p>')
    out.append(f'<p>If you are budgeting a mortgage, add roughly {usd(med/12)} a month to the payment when taxes are paid through escrow. Over 10 years that is about {usd(med*10)}, and over 30 years about {usd(med*30)}, assuming the home value and rate stay exactly as shown. In practice both change, and reassessments after a sale can move the bill sharply.</p>')
    gap = med - nb_tax
    cmp_n = 'less than' if gap < -1 else 'more than' if gap > 1 else 'about the same as'
    amt = f' (about {usd(abs(gap))} a year {"less" if gap < 0 else "more"})' if abs(gap) > 1 else ''
    out.append(f'<p>Compared with {"neighbouring states" if n in ADJ else "the states with the closest rates"} ({esc(names(nb))}), the average rate is {pct(nb_rate)}. '
               f'A typical {esc(n)} homeowner pays {cmp_n} the typical homeowner in those states{amt}. '
               f'The highest rate nearby is {esc(hi)} at {pct(PROP[hi]["rate"])} and the lowest is {esc(lo)} at {pct(PROP[lo]["rate"])}.</p>')
    out.append(f'<p>These are statewide averages. Your own bill depends on your county or city, school district, assessed value and any exemptions, so treat the calculator result as a planning estimate and confirm it against your latest tax bill.</p>')
    return '\n      '.join(out)

done = 0
for f in sorted(os.listdir(f'{ROOT}/states')):
    m = re.match(r'(.+)-(sales|property)-tax-calculator\.html$', f)
    if not m: continue
    n = next((k for k in SALES if slug(k) == m.group(1)), None)
    if not n: continue
    sec = sales_section(n) if m.group(2) == 'sales' else prop_section(n)
    block = f'{START}\n      {sec}\n      {END}\n'
    p = f'{ROOT}/states/{f}'; h = open(p, encoding='utf8').read()
    h = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', h, flags=re.S)
    marker = '      <h2>Frequently Asked Questions</h2>'
    assert marker in h, f
    h = h.replace(marker, '      ' + block + marker, 1)
    open(p, 'w', encoding='utf8').write(h); done += 1
print('enriched', done, 'pages')
