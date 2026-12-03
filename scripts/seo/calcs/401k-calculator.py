from calc_builder import money, num, select, pair
SLUG = '401k-calculator'
FORM = (
 pair(num('age', 'Current Age', 30, 'Your age today.', 16, 80, 1), num('retAge', 'Retirement Age', 65, 'The age you plan to stop working and start withdrawing.', 17, 90, 1))
 + pair(money('salary', 'Annual Salary', 75000, 'Your yearly gross pay before taxes.', 1000), money('balance', 'Current 401(k) Balance', 20000, 'What is already in your account today.', 500))
 + pair(num('contrib', 'Your Contribution (% of Pay)', 8, 'The percent of each paycheck you defer into the 401(k).', 0, 100, 0.5),
        num('growth', 'Annual Salary Increase (%)', 3, 'Expected yearly raise. Set to 0 for a flat salary.', 0, 20, 0.25))
 + pair(num('matchPct', 'Employer Match (%)', 50, 'The cents your employer adds per dollar you contribute. 50 means a 50 percent match.', 0, 200, 1),
        num('matchCap', 'Match Applies Up To (% of Pay)', 6, 'The most of your pay the employer will match. A 50 percent match up to 6 percent adds 3 percent of pay.', 0, 100, 0.5))
 + pair(num('ret', 'Expected Annual Return (%)', 7, 'Average yearly investment return before inflation. Not guaranteed.', 0, 30, 0.1),
        num('infl', 'Inflation (%)', 2.5, 'Used to show your result in today\'s dollars.', 0, 15, 0.1))
)
NOTE = 'Contributions are capped at the 2026 IRS limit ($24,500, plus $8,000 catch-up at 50 and $11,250 at 60 to 63). The limit is held flat in future years.'

BODY = '''<h2>About the 401(k) Calculator</h2>
      <p>This 401(k) calculator projects how much you could have at retirement from your own contributions, your <strong>employer match</strong>, annual raises and investment growth. It also shows the result in <strong>today's dollars</strong> so you can judge what the balance would really buy, and it applies the 2026 IRS contribution limits so you do not over-project. Use it to see how a one percent higher contribution, a bigger match or a few more working years changes your nest egg.</p>

      <h2>How the 401(k) Projection Works</h2>
      <ol>
        <li><strong>Your contribution:</strong> salary × contribution percent, capped at the IRS limit for your age.</li>
        <li><strong>Employer match:</strong> match rate × the smaller of your contribution and (salary × match cap percent).</li>
        <li><strong>Growth:</strong> each month the balance earns the monthly return, then the month's contributions are added.</li>
        <li><strong>Raises:</strong> salary rises each year by your chosen percentage, so contributions rise with it.</li>
      </ol>
      <p><code>Monthly balance = (previous balance × (1 + annual return ÷ 12)) + (employee + employer contribution ÷ 12)</code></p>
      <p><code>Value in today's dollars = future balance ÷ (1 + inflation)^years</code></p>
      <div class="example">
        <p><strong>Example:</strong> A 30-year-old earning $75,000 with $20,000 saved contributes 8 percent. The employer matches 50 percent of the first 6 percent. Pay rises 3 percent a year and investments return 7 percent until age 65.</p>
        <p>Year one: you add $6,000 and your employer adds $2,250 (50% × 6% × $75,000). Compounded over 35 years the balance reaches roughly <strong>$1.89 million</strong>, which is about <strong>$795,000 in today's dollars</strong> at 2.5 percent inflation.</p>
      </div>

      <h2>2026 401(k) Contribution Limits</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Limit</th><th>2026 amount</th></tr></thead>
        <tbody>
          <tr><td>Employee deferral limit (under 50)</td><td>$24,500</td></tr>
          <tr><td>Catch-up contribution (age 50 and over)</td><td>+ $8,000 (total $32,500)</td></tr>
          <tr><td>Super catch-up (ages 60 to 63)</td><td>+ $11,250 (total $35,750)</td></tr>
          <tr><td>Total employee + employer limit (under 50)</td><td>$72,000</td></tr>
          <tr><td>Maximum pay counted for contributions</td><td>$360,000</td></tr>
        </tbody></table></div>
      <p>Source: IRS Notice 2025-67. Your plan may set lower limits, and highly paid employees can face extra testing. Limits are adjusted for inflation most years.</p>

      <h2>Never Leave the Employer Match on the Table</h2>
      <p>An employer match is an immediate return on your money. If your employer matches 50 percent up to 6 percent of pay, contributing 6 percent earns a 50 percent return the day it is deposited. Contribute at least enough to get the full match before putting extra savings anywhere else. Also check your plan's <strong>vesting schedule</strong>: some employers require 2 to 6 years of service before the match is fully yours.</p>

      <h2>Traditional vs. Roth 401(k)</h2>
      <ul>
        <li><strong>Traditional:</strong> contributions reduce taxable income now, and withdrawals in retirement are taxed as ordinary income.</li>
        <li><strong>Roth:</strong> contributions are made with after-tax dollars, and qualified withdrawals are tax-free.</li>
      </ul>
      <p>This calculator shows balances before tax. Withdrawals from a traditional 401(k) will be taxed, and required minimum distributions generally start at age 73. Estimate those with the <a href="retirement-calculator.html">retirement calculator</a> and model account growth in the <a href="compound-interest-calculator.html">compound interest calculator</a>.</p>

      <h2>Ways to Grow Your 401(k) Balance</h2>
      <ul>
        <li><strong>Raise your rate 1 percent a year.</strong> Many plans offer auto-escalation. You will barely notice the change.</li>
        <li><strong>Start early.</strong> Ten extra years of compounding can double the ending balance.</li>
        <li><strong>Keep fees low.</strong> A 1 percent annual fee can cost hundreds of thousands over a career.</li>
        <li><strong>Do not cash out when changing jobs.</strong> Roll the balance into an IRA or the new plan to avoid taxes and a 10 percent early withdrawal penalty.</li>
      </ul>'''

FAQS = [
 ('How much can I contribute to a 401(k) in 2026?', 'The employee limit is $24,500. If you are 50 or older you can add $8,000 for $32,500 in total, and ages 60 to 63 can add $11,250 for $35,750. Employer contributions are on top of this, up to a $72,000 combined limit.'),
 ('How does an employer 401(k) match work?', 'The employer adds money based on what you contribute. A common formula is 50 percent of your contributions up to 6 percent of pay. If you earn $75,000 and contribute 6 percent ($4,500), the employer adds $2,250.'),
 ('How much should I contribute to my 401(k)?', 'At minimum, enough to get the full employer match. Many planners suggest saving 10 to 15 percent of pay including the match, adjusted for your age and goals.'),
 ('What return should I assume for my 401(k)?', 'Long-run stock-heavy portfolios have historically averaged around 6 to 8 percent before inflation, but returns vary widely year to year and are not guaranteed. Test several rates.'),
 ('Is the 401(k) balance shown before or after taxes?', 'Before taxes. Traditional 401(k) withdrawals are taxed as ordinary income, while qualified Roth 401(k) withdrawals are not.'),
 ('What is a 401(k) vesting schedule?', 'Vesting is how long you must work before employer contributions belong to you. Your own contributions are always 100 percent yours.'),
 ('What is the 401(k) early withdrawal penalty?', 'Withdrawals before age 59 and a half are generally taxed and hit with an additional 10 percent penalty, with limited exceptions. Check your plan and IRS rules.'),
]

SPEC = dict(
 meta_title='401(k) Calculator 2026: Retirement Balance with Match',
 desc='Project your 401(k) balance at retirement with employer match, raises and returns. Uses 2026 IRS limits ($24,500) and shows results in today\'s dollars.',
 h1='401(k) Calculator', sub='Project your retirement balance with employer match',
 banner='Enter your age, pay, contribution and employer match to see how big your 401(k) could grow by retirement, before and after inflation.',
 card_title='401(k) Details', placeholder='Enter your 401(k) details', chart_title='Where Your 401(k) Comes From',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('retirement-calculator','Retirement Calculator'),('compound-interest-calculator','Compound Interest Calculator'),('investment-calculator','Investment Calculator'),('salary-calculator','Salary Calculator'),('inflation-calculator','Inflation Calculator'),('tax-calculator','Income Tax Calculator')],
 sources=[('IRS: 401(k) limit increases to $24,500 for 2026','https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500'),('IRS Notice 2025-67','https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-401k-and-profit-sharing-plan-contribution-limits'),('Investor.gov: 401(k) plans','https://www.investor.gov/introduction-investing/investing-basics/glossary/401k-plan')],
 disclaimer='Results are projections based on the figures you enter, not guarantees. Investment returns vary and can be negative. This is not financial, tax or legal advice. Plan rules, match formulas and IRS limits change; confirm details with your plan administrator.',
 footer_tag='Retirement Planning Tool', home_label='401(k) Calculator', home_after='retirement-calculator',
 kw='401k 401(k) retirement employer match contribution limit 2026 catch-up balance projection',
 hub='loans-and-investing-calculators', hub_after='retirement-calculator',
)

JS = r'''// 401(k) Calculator (2026 IRS limits, IRS Notice 2025-67)
let state = { chart: null };
const LIMIT = 24500, CATCH50 = 8000, CATCH6063 = 11250, COMP_CAP = 360000;
function limitFor(age) { return LIMIT + (age >= 60 && age <= 63 ? CATCH6063 : age >= 50 ? CATCH50 : 0); }
function compute401k(o) {
  const years = Math.max(0, Math.round(o.retAge - o.age));
  const mr = Math.pow(1 + o.ret / 100, 1 / 12) - 1;
  let bal = o.balance, sal = o.salary, empTot = 0, erTot = 0, capped = false, missedMatch = false;
  const sched = [];
  for (let y = 0; y < years; y++) {
    const age = o.age + y, pay = Math.min(sal, COMP_CAP);
    let ee = pay * o.contrib / 100;
    const lim = limitFor(age); if (ee > lim) { ee = lim; capped = true; }
    const er = (o.matchPct / 100) * Math.min(ee, pay * o.matchCap / 100);
    if (o.contrib < o.matchCap && o.matchPct > 0) missedMatch = true;
    for (let m = 0; m < 12; m++) bal = bal * (1 + mr) + (ee + er) / 12;
    empTot += ee; erTot += er;
    sched.push({ age: age + 1, salary: sal, ee: ee, er: er, balance: bal });
    sal *= 1 + o.growth / 100;
  }
  const real = bal / Math.pow(1 + o.infl / 100, years);
  const growthAmt = bal - o.balance - empTot - erTot;
  return { years: years, balance: bal, real: real, empTot: empTot, erTot: erTot, growthAmt: growthAmt, capped: capped, missedMatch: missedMatch, sched: sched, firstEe: sched[0] ? sched[0].ee : 0, firstEr: sched[0] ? sched[0].er : 0 };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) { if (!isFinite(v)) return '–'; d = d === undefined ? 0 : d; return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function num(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }
function calculate() {
  const o = { age: num('age'), retAge: num('retAge'), salary: num('salary'), balance: num('balance'), contrib: num('contrib'), growth: num('growth'), matchPct: num('matchPct'), matchCap: num('matchCap'), ret: num('ret'), infl: num('infl') };
  if (!(o.salary > 0) || o.retAge <= o.age) { showResults(false); return; }
  const r = compute401k(o);
  $('resultLabel').textContent = 'Estimated 401(k) Balance at Age ' + o.retAge;
  $('resultValueDisplay').textContent = money(r.balance);
  $('resultNote').textContent = 'About ' + money(r.real) + ' in today\'s dollars';
  const w = $('warnBox'); const msgs = [];
  if (r.capped) msgs.push('Your contribution exceeds the 2026 IRS limit in some years, so it was capped at ' + money(limitFor(o.age)) + ' (limit shown for your current age).');
  if (r.missedMatch) msgs.push('You contribute less than the match cap. Raising your contribution to ' + o.matchCap + '% captures the full employer match.');
  if (msgs.length) { w.style.display = 'block'; w.textContent = msgs.join(' '); } else w.style.display = 'none';
  const rows = [['Years until retirement', r.years + ''], ['First-year contribution (you)', money(r.firstEe)], ['First-year employer match', money(r.firstEr)],
    ['Starting balance', money(o.balance)], ['Total you contribute', money(r.empTot)], ['Total employer match', money(r.erTot)], ['Investment growth', money(r.growthAmt)],
    ['SUB:Balance at retirement', money(r.balance)], ['SUB:In today\'s dollars', money(r.real)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([o.balance, r.empTot, r.erTot, Math.max(0, r.growthAmt)]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Starting balance', 'Your contributions', 'Employer match', 'Investment growth'], datasets: [{ data: data, backgroundColor: ['hsl(215, 15%, 70%)', 'hsl(245, 75%, 60%)', 'hsl(150, 55%, 42%)', 'hsl(35, 90%, 55%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['salary', 'balance', 'contrib', 'matchPct', 'matchCap'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { compute401k };
'''
