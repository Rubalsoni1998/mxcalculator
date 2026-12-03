from calc_builder import money, num, select, pair
SLUG = 'simple-interest-calculator'
FORM = (
 money('principal', 'Principal (Starting Amount)', 10000, 'The amount you deposit or borrow at the start.', 100)
 + pair(num('rate', 'Annual Interest Rate (%)', 5, 'The yearly rate, not compounded. Simple interest is always charged on the original principal.', 0, 100, 0.01),
        select('unit', 'Time Unit', [('years', 'Years', True), ('months', 'Months', False), ('days', 'Days', False)], 'Whether the time you enter is in years, months or days.'))
 + num('time', 'Time Period', 3, 'How long the money is invested or borrowed, in the unit chosen above.', 0, 1000, 0.01)
 + select('dayCount', 'Day Count (for days only)', [('365', '365-day year', True), ('360', '360-day year (banker\'s)', False)], 'Used only when the time unit is days. Many loans use 360 days; most savings use 365.')
)
NOTE = 'Simple interest = principal × rate × time. Interest is not added back to the balance, so it never compounds.'

BODY = '''<h2>About the Simple Interest Calculator</h2>
      <p>This simple interest calculator finds the <strong>interest earned or owed</strong> on a principal amount at a fixed annual rate over a set period, and the <strong>total balance</strong> at the end. Simple interest is calculated only on the original principal, which makes it the easiest interest type to work out by hand. It is used for many short-term personal loans, auto loans, some bonds, certificates and promissory notes. You can enter the time in years, months or days.</p>

      <h2>Simple Interest Formula</h2>
      <p><code>I = P × r × t</code><br><code>A = P + I = P × (1 + r × t)</code></p>
      <p>P is the principal, r the annual rate as a decimal (5 percent = 0.05), t the time in <em>years</em>, I the interest and A the final amount. For months, divide by 12 to get t. For days, divide by 365 (or 360 for a banker's year).</p>
      <p>You can also solve for any one value when you know the others: <code>P = I ÷ (r × t)</code>, <code>r = I ÷ (P × t)</code>, <code>t = I ÷ (P × r)</code>.</p>
      <div class="example">
        <p><strong>Example:</strong> You deposit $10,000 at 5 percent simple interest for 3 years.</p>
        <p>I = 10,000 × 0.05 × 3 = <strong>$1,500</strong>. The final balance is $10,000 + $1,500 = <strong>$11,500</strong>, or $500 of interest each year.</p>
      </div>
      <div class="example">
        <p><strong>Example (days):</strong> A $2,500 short-term loan at 8 percent for 90 days on a 365-day year.</p>
        <p>t = 90 ÷ 365 = 0.2466 years. I = 2,500 × 0.08 × 0.2466 = <strong>$49.32</strong>. Total repaid: $2,549.32.</p>
      </div>

      <h2>Simple Interest vs. Compound Interest</h2>
      <p>With compound interest, earned interest is added to the balance and earns interest itself. Here is $10,000 at 5 percent over different periods:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Years</th><th>Simple interest balance</th><th>Compound (annual) balance</th><th>Difference</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>$10,500.00</td><td>$10,500.00</td><td>$0.00</td></tr>
          <tr><td>5</td><td>$12,500.00</td><td>$12,762.82</td><td>$262.82</td></tr>
          <tr><td>10</td><td>$15,000.00</td><td>$16,288.95</td><td>$1,288.95</td></tr>
          <tr><td>20</td><td>$20,000.00</td><td>$26,532.98</td><td>$6,532.98</td></tr>
        </tbody></table></div>
      <p>For savers, compounding is better. For borrowers, simple interest is better because you never pay interest on interest. To model compounding, use the <a href="compound-interest-calculator.html">compound interest calculator</a>.</p>

      <h2>Where Simple Interest Is Used</h2>
      <ul>
        <li><strong>Auto loans and some personal loans:</strong> Interest accrues daily on the unpaid principal balance. Paying early reduces the interest you owe.</li>
        <li><strong>Short-term notes and bonds:</strong> Treasury bills and many corporate notes pay a fixed coupon on face value.</li>
        <li><strong>Certificates and bank products:</strong> Some short CDs pay simple interest at maturity.</li>
        <li><strong>Late fees and invoices:</strong> Many contracts charge a flat monthly percentage on the overdue amount.</li>
      </ul>
      <p>Compare the true cost of a loan with the <a href="loan-calculator.html">loan calculator</a> or see yearly figures in the <a href="interest-calculator.html">interest calculator</a>.</p>'''

FAQS = [
 ('What is the simple interest formula?', 'Simple interest equals principal times annual rate times time in years (I = P × r × t). The final amount is the principal plus the interest.'),
 ('How do I calculate simple interest for months or days?', 'Convert the time to years first. Divide months by 12, or divide days by 365 (or 360 for a banker\'s year), then multiply by principal and rate.'),
 ('What is the difference between simple and compound interest?', 'Simple interest is charged only on the original principal. Compound interest is charged on the principal plus previously earned interest, so it grows faster over time.'),
 ('Is simple interest better for a loan or for savings?', 'Simple interest is better for borrowers because you pay less than with compounding. It is worse for savers because earnings do not build on themselves.'),
 ('How do I find the interest rate from simple interest?', 'Divide the interest earned by principal times time in years: r = I ÷ (P × t). Multiply by 100 for a percentage.'),
 ('Do car loans use simple interest?', 'Most US auto loans do. Interest is figured daily on the remaining principal, so extra or early payments reduce the total interest you pay.'),
]

SPEC = dict(
 meta_title='Simple Interest Calculator (Formula & Examples)',
 desc='Calculate simple interest and total balance with I = P × r × t. Enter principal, rate and time in years, months or days. Free, with formula and examples.',
 h1='Simple Interest Calculator', sub='Find interest earned or owed with I = P × r × t',
 banner='Enter a principal, annual rate and time period to see the simple interest and the final balance, with a year-by-year breakdown.',
 card_title='Simple Interest Details', placeholder='Enter loan or deposit details', chart_title='Principal vs. Interest',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('compound-interest-calculator','Compound Interest Calculator'),('interest-calculator','Interest Calculator'),('loan-calculator','Loan Calculator'),('interest-rate-calculator','Interest Rate Calculator'),('investment-calculator','Investment Calculator'),('finance-calculator','Finance Calculator')],
 sources=[('Investor.gov: Interest','https://www.investor.gov/introduction-investing/investing-basics/glossary/simple-interest'),('Consumer Financial Protection Bureau: Auto loans','https://www.consumerfinance.gov/consumer-tools/auto-loans/')],
 disclaimer='Results are estimates based on the figures you enter and are for general information only. This is not financial, tax or legal advice. Rates, fees and rules vary by lender and jurisdiction.',
 footer_tag='Financial Planning Tool', home_label='Simple Interest Calculator', home_after='interest-calculator',
 kw='simple interest formula principal rate time loan savings i=prt interest earned',
 hub='loans-and-investing-calculators', hub_after='interest-calculator',
)

JS = r'''// Simple Interest Calculator: I = P * r * t
let state = { chart: null };
function computeSimple(o) {
  const years = o.unit === 'years' ? o.time : o.unit === 'months' ? o.time / 12 : o.time / o.dayCount;
  const interest = o.principal * (o.rate / 100) * years;
  const schedule = [];
  const wholeYears = Math.min(Math.ceil(years), 50);
  for (let y = 1; y <= wholeYears; y++) { const t = Math.min(y, years); schedule.push({ year: y, interest: o.principal * (o.rate / 100) * t }); }
  return { years: years, interest: interest, total: o.principal + interest, perYear: o.principal * (o.rate / 100), perMonth: o.principal * (o.rate / 100) / 12, perDay: o.principal * (o.rate / 100) / o.dayCount, schedule: schedule };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) { if (!isFinite(v)) return '–'; d = d === undefined ? 2 : d; return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function calculate() {
  const p = parseFloat($('principal').value), r = parseFloat($('rate').value), t = parseFloat($('time').value);
  if (!(p > 0) || !(r >= 0) || !(t > 0)) { showResults(false); return; }
  const o = { principal: p, rate: r, time: t, unit: $('unit').value, dayCount: parseInt($('dayCount').value, 10) };
  const x = computeSimple(o);
  $('dayCount').closest('.form-group').style.display = o.unit === 'days' ? '' : 'none';
  $('resultLabel').textContent = 'Total Simple Interest';
  $('resultValueDisplay').textContent = money(x.interest);
  $('resultNote').textContent = 'Final balance: ' + money(x.total);
  $('warnBox').style.display = 'none';
  let rows = [['Principal', money(p)], ['Annual rate', r + '%'], ['Time (in years)', (+x.years.toFixed(4)) + ''],
    ['Interest per year', money(x.perYear)], ['Interest per month', money(x.perMonth)], ['Interest per day', money(x.perDay)],
    ['SUB:Total interest', money(x.interest)], ['SUB:Final balance', money(x.total)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) {
    return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>';
  }).join('');
  showResults(true);
  drawChart([p, x.interest]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d');
  if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(245, 75%, 60%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw, 2); } } } } } });
}
function clearForm() { ['principal', 'rate', 'time'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeSimple };
'''
