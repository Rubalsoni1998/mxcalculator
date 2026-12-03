from calc_builder import money, num, select, pair
SLUG = 'savings-calculator'
FORM = (
 pair(money('initial', 'Initial Deposit', 5000, 'The amount in your savings account today.', 100), money('monthly', 'Monthly Deposit', 200, 'The amount you add every month.', 25))
 + pair(num('rate', 'Annual Interest Rate (%)', 4.5, 'The stated annual rate (APR) your account pays.', 0, 100, 0.01), num('years', 'Years to Save', 10, 'How long you plan to keep saving.', 0, 80, 0.5))
 + pair(select('freq', 'Compounding', [('365', 'Daily', True), ('12', 'Monthly', False), ('4', 'Quarterly', False), ('1', 'Annually', False)], 'How often interest is added. Most high-yield savings accounts compound daily.'),
        select('timing', 'Deposit Timing', [('end', 'End of month', True), ('begin', 'Start of month', False)], 'Deposits made at the start of the month earn one extra month of interest.'))
 + pair(num('tax', 'Tax on Interest (%)', 0, 'Your marginal tax rate on interest. Savings interest is taxed as ordinary income. Leave 0 for a tax-free or tax-deferred account.', 0, 60, 1), num('infl', 'Inflation (%)', 2.5, 'Used to show the balance in today\'s dollars.', 0, 15, 0.1))
)
NOTE = 'After-tax interest is modeled by reducing the rate by your tax percent. Rates on savings accounts change; this assumes one fixed rate.'

BODY = '''<h2>About the Savings Calculator</h2>
      <p>This savings calculator shows how much your money can grow in a savings account, high-yield savings account (HYSA), money market account or CD when you add a starting deposit and <strong>regular monthly deposits</strong>. It reports your final balance, the interest earned, the effective yield (APY), the effect of taxes, and the balance in <strong>today's dollars</strong> after inflation. Use it to set a savings goal, compare accounts or see how much a small monthly deposit adds up to.</p>

      <h2>Savings Account Formula</h2>
      <p><code>Monthly rate = (1 + r ÷ n)^(n ÷ 12) − 1</code><br><code>Balance = previous balance × (1 + monthly rate) + monthly deposit</code></p>
      <p>Here r is the annual rate as a decimal and n the compounding periods per year. The calculator repeats the monthly step for every month. With no deposits it reduces to the standard compound interest formula, <code>A = P × (1 + r ÷ n)^(n × t)</code>.</p>
      <p><code>APY = (1 + r ÷ n)^n − 1</code> is the effective yearly return after compounding.</p>
      <div class="example">
        <p><strong>Example:</strong> You start with $5,000 and add $200 a month for 10 years in an account paying 4.5 percent compounded daily.</p>
        <p>You deposit $29,000 in total ($5,000 + 120 × $200). The final balance is about <strong>$38,094</strong>, so you earn about <strong>$9,094 in interest</strong>. The starting $5,000 alone, with no deposits, would grow to about $7,841.</p>
      </div>
      <div class="example">
        <p><strong>Example (taxes):</strong> The same savings plan taxed at 22 percent on interest ends at about <strong>$35,811</strong>, with $6,811 of after-tax interest.</p>
      </div>

      <h2>How Much Could a Monthly Deposit Grow To?</h2>
      <p>Saving $300 a month with no starting balance at 4 percent, compounded daily:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Years</th><th>Total deposited</th><th>Balance</th><th>Interest earned</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>$3,600</td><td>$3,667</td><td>$67</td></tr>
          <tr><td>5</td><td>$18,000</td><td>$19,893</td><td>$1,893</td></tr>
          <tr><td>10</td><td>$36,000</td><td>$44,190</td><td>$8,190</td></tr>
          <tr><td>20</td><td>$72,000</td><td>$110,112</td><td>$38,112</td></tr>
        </tbody></table></div>
      <p>Early on, your deposits do most of the work. After a decade or two, interest starts to contribute a large share of the growth.</p>

      <h2>APR vs. APY</h2>
      <p>APR is the stated annual rate. APY includes compounding, so it is the better number for comparing accounts. A 4.5 percent rate compounded monthly has an APY of about 4.59 percent. When two accounts quote the same APY, the compounding schedule does not matter.</p>

      <h2>Where to Keep Your Savings</h2>
      <ul>
        <li><strong>High-yield savings account:</strong> variable rate, flexible access, FDIC or NCUA insured up to $250,000 per depositor, per institution, per ownership category.</li>
        <li><strong>Certificate of deposit (CD):</strong> fixed rate for a set term, with a penalty for early withdrawal.</li>
        <li><strong>Money market account:</strong> savings-style account that may offer check writing or a debit card.</li>
        <li><strong>Treasury bills and I bonds:</strong> government-backed and exempt from state income tax.</li>
      </ul>
      <p>Savings rates move with the Federal Reserve, so check your account's current APY. To see what inflation does to your balance use the <a href="inflation-calculator.html">inflation calculator</a>, and to plan for retirement try the <a href="retirement-calculator.html">retirement calculator</a>.</p>

      <h2>Tips to Reach Your Savings Goal Faster</h2>
      <ul>
        <li><strong>Automate deposits</strong> on payday so saving happens before spending.</li>
        <li><strong>Build an emergency fund first</strong> covering 3 to 6 months of expenses.</li>
        <li><strong>Move to a higher APY.</strong> A one-point rate difference on $20,000 is about $200 a year.</li>
        <li><strong>Raise deposits with every raise.</strong> Saving half of each increase barely hurts take-home pay.</li>
      </ul>'''

FAQS = [
 ('How is savings account interest calculated?', 'Each period the bank multiplies your balance by the periodic rate and adds the result. With daily compounding, interest is added every day and then earns interest itself.'),
 ('How much will $200 a month grow to?', 'At 4.5 percent compounded daily with a $5,000 start, $200 a month grows to about $38,094 after 10 years. Enter your own numbers above for a precise result.'),
 ('What is the difference between APR and APY?', 'APR is the stated rate without compounding. APY includes compounding and shows what you actually earn in a year. Use APY to compare accounts.'),
 ('Is savings account interest taxable?', 'Yes. Interest is taxed as ordinary income at the federal level and often at the state level. Banks report interest of $10 or more on Form 1099-INT.'),
 ('Is my savings account insured?', 'Deposits at FDIC-insured banks and NCUA-insured credit unions are protected up to $250,000 per depositor, per institution, per ownership category.'),
 ('Does a higher compounding frequency matter?', 'Only slightly. Daily compounding earns a little more than monthly, but the interest rate and time matter far more.'),
]

SPEC = dict(
 meta_title='Savings Calculator: Savings Growth with Interest',
 desc='Calculate how your savings grow with monthly deposits and compound interest. See final balance, interest earned, APY, taxes and inflation-adjusted value.',
 h1='Savings Calculator', sub='See how your savings grow with deposits and interest',
 banner='Enter a starting deposit, monthly deposit, interest rate and time to see your savings balance, interest earned and APY.',
 card_title='Savings Details', placeholder='Enter your savings details', chart_title='Deposits vs. Interest',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('compound-interest-calculator','Compound Interest Calculator'),('interest-calculator','Interest Calculator'),('investment-calculator','Investment Calculator'),('inflation-calculator','Inflation Calculator'),('retirement-calculator','Retirement Calculator'),('simple-interest-calculator','Simple Interest Calculator')],
 sources=[('FDIC: Deposit insurance','https://www.fdic.gov/deposit-insurance'),('Investor.gov: Savings calculator','https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator'),('IRS: Topic 403, Interest received','https://www.irs.gov/taxtopics/tc403')],
 disclaimer='Results are estimates based on the figures you enter and are for general information only. This is not financial, tax or legal advice. Rates, fees and rules vary by institution.',
 footer_tag='Financial Planning Tool', home_label='Savings Calculator', home_after='compound-interest-calculator',
 kw='savings calculator high yield savings account apy interest monthly deposit growth emergency fund',
 hub='loans-and-investing-calculators', hub_after='compound-interest-calculator',
)

JS = r'''// Savings Calculator: monthly compounding model
let state = { chart: null };
function computeSavings(o) {
  const net = o.rate / 100 * (1 - o.tax / 100), n = o.freq;
  const mr = Math.pow(1 + net / n, n / 12) - 1;
  let b = o.initial, dep = o.initial; const sched = [];
  for (let m = 1; m <= Math.round(o.years * 12); m++) {
    if (o.timing === 'begin') { b += o.monthly; dep += o.monthly; b *= 1 + mr; } else { b *= 1 + mr; b += o.monthly; dep += o.monthly; }
    if (m % 12 === 0 || m === Math.round(o.years * 12)) sched.push({ year: Math.ceil(m / 12), balance: b, deposits: dep });
  }
  const apy = Math.pow(1 + o.rate / 100 / n, n) - 1;
  return { balance: b, deposits: dep, interest: b - dep, apy: apy, real: b / Math.pow(1 + o.infl / 100, o.years), sched: sched };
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
  const o = { initial: num('initial'), monthly: num('monthly'), rate: num('rate'), years: num('years'), freq: parseInt($('freq').value, 10), timing: $('timing').value, tax: num('tax'), infl: num('infl') };
  if (!(o.years > 0) || (o.initial <= 0 && o.monthly <= 0)) { showResults(false); return; }
  const r = computeSavings(o);
  $('resultLabel').textContent = 'Savings Balance after ' + o.years + ' Years';
  $('resultValueDisplay').textContent = money(r.balance);
  $('resultNote').textContent = 'Interest earned: ' + money(r.interest) + ' (APY ' + (r.apy * 100).toFixed(2) + '%)';
  $('warnBox').style.display = 'none';
  const rows = [['Initial deposit', money(o.initial)], ['Total monthly deposits', money(r.deposits - o.initial)], ['Total deposited', money(r.deposits)],
    ['Effective yield (APY)', (r.apy * 100).toFixed(2) + '%'], ['SUB:Interest earned', money(r.interest)], ['SUB:Ending balance', money(r.balance)], ['Balance in today\'s dollars', money(r.real)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([r.deposits, Math.max(0, r.interest)]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Deposits', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(245, 75%, 60%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['initial', 'monthly', 'rate', 'years', 'tax'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeSavings };
'''
