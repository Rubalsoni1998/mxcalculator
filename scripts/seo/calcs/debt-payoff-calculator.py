from calc_builder import money, num, select, pair, text
SLUG = 'debt-payoff-calculator'
FORM = (
 pair(text('n1', 'Debt 1 Name', 'Credit card A', '', 'Name'), money('b1', 'Debt 1 Balance', 6000, 'Current balance of the first debt.', 100))
 + pair(num('r1', 'Debt 1 APR (%)', 24, 'Annual interest rate.', 0, 100, 0.01), money('m1', 'Debt 1 Min Payment', 150, 'The required monthly minimum.', 5))
 + pair(text('n2', 'Debt 2 Name', 'Credit card B', '', 'Name'), money('b2', 'Debt 2 Balance', 2500, 'Current balance of the second debt. Leave 0 to skip.', 100))
 + pair(num('r2', 'Debt 2 APR (%)', 15, 'Annual interest rate.', 0, 100, 0.01), money('m2', 'Debt 2 Min Payment', 75, 'The required monthly minimum.', 5))
 + pair(text('n3', 'Debt 3 Name', 'Car loan', '', 'Name'), money('b3', 'Debt 3 Balance', 9000, 'Current balance of the third debt. Leave 0 to skip.', 100))
 + pair(num('r3', 'Debt 3 APR (%)', 8, 'Annual interest rate.', 0, 100, 0.01), money('m3', 'Debt 3 Min Payment', 200, 'The required monthly minimum.', 5))
 + pair(money('extra', 'Extra Monthly Payment', 300, 'Money you can add above all minimums each month. It goes to the target debt.', 25),
        select('method', 'Payoff Method', [('avalanche', 'Avalanche (highest APR first)', True), ('snowball', 'Snowball (smallest balance first)', False)], 'Avalanche saves the most interest. Snowball clears small debts quickly for motivation.'))
)
NOTE = 'When a debt is paid off, its payment rolls into the next target debt, so your total monthly budget stays the same.'

BODY = '''<h2>About the Debt Payoff Calculator</h2>
      <p>This debt payoff calculator builds a plan to become debt-free using the <strong>debt avalanche</strong> or <strong>debt snowball</strong> method. Enter up to three debts with their balances, interest rates and minimum payments, add any extra money you can spare, and see your <strong>debt-free date, total interest and payoff order</strong>. It also compares your plan with paying only the minimums so you can see how much time and interest you save.</p>

      <h2>How the Debt Payoff Plan Works</h2>
      <ol>
        <li><strong>Pay every minimum</strong> on every debt each month.</li>
        <li><strong>Send all extra money</strong> to one target debt. Avalanche targets the highest APR; snowball targets the smallest balance.</li>
        <li><strong>Roll payments over.</strong> When a debt is cleared, add its old payment to the next target.</li>
        <li><strong>Repeat</strong> until every balance is zero.</li>
      </ol>
      <p><code>Monthly interest = balance × APR ÷ 12</code><br><code>Total monthly budget = sum of all minimums + extra payment</code></p>
      <div class="example">
        <p><strong>Example:</strong> You have a $6,000 card at 24 percent (minimum $150), a $2,500 card at 15 percent (minimum $75) and a $9,000 car loan at 8 percent (minimum $200), plus $300 of extra monthly money.</p>
        <p>With the <strong>avalanche</strong> method you are debt-free in <strong>28 months</strong> and pay about <strong>$2,701 in interest</strong>. With the <strong>snowball</strong> method it takes <strong>29 months</strong> and about <strong>$2,963</strong> in interest. Paying only the minimums on each debt separately takes 82 months and costs about $8,682 in interest.</p>
      </div>

      <h2>Avalanche vs. Snowball</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th></th><th>Avalanche</th><th>Snowball</th></tr></thead>
        <tbody>
          <tr><td>Targets first</td><td>Highest interest rate</td><td>Smallest balance</td></tr>
          <tr><td>Total interest</td><td>Lowest</td><td>Slightly higher</td></tr>
          <tr><td>Time to first payoff</td><td>Can be longer</td><td>Usually fastest</td></tr>
          <tr><td>Best for</td><td>Saving the most money</td><td>Staying motivated</td></tr>
        </tbody></table></div>
      <p>The difference is often modest. The best method is the one you will stick with. If your highest-rate debt is also your smallest, both methods give the same plan.</p>

      <h2>How to Find Extra Money for Debt</h2>
      <ul>
        <li><strong>Review spending</strong> on subscriptions, dining and insurance.</li>
        <li><strong>Sell unused items</strong> and put the cash toward the target debt.</li>
        <li><strong>Apply windfalls</strong> such as tax refunds, bonuses and gifts.</li>
        <li><strong>Negotiate rates.</strong> Calling your card issuer for a lower APR costs nothing.</li>
        <li><strong>Consider consolidation</strong> if you can get a lower fixed rate. Check offers with the <a href="loan-calculator.html">loan calculator</a>.</li>
      </ul>
      <p>For a single card, use the <a href="credit-card-payoff-calculator.html">credit card payoff calculator</a>. To see how interest builds, try the <a href="interest-calculator.html">interest calculator</a>.</p>'''

FAQS = [
 ('What is the debt avalanche method?', 'You pay the minimum on every debt and put all extra money toward the debt with the highest interest rate. When it is paid off you move to the next highest rate. It minimizes total interest.'),
 ('What is the debt snowball method?', 'You pay the minimum on every debt and put extra money toward the smallest balance first. Quick wins build momentum, even though it can cost slightly more in interest.'),
 ('Which is better, snowball or avalanche?', 'Avalanche costs less in interest. Snowball can be easier to stick with. Choose the one you will follow.'),
 ('How do I get out of debt fast?', 'List your debts, pay every minimum, add as much extra as you can to one target debt, and roll each freed payment forward. Lowering rates through negotiation or consolidation also helps.'),
 ('Should I save or pay debt first?', 'Most advisors suggest a small starter emergency fund first, then high-interest debt, then a larger emergency fund and investing.'),
 ('Does paying off debt hurt my credit score?', 'Paying down balances usually raises your score by lowering credit utilization. Closing old accounts can reduce your average account age, so consider keeping them open.'),
]

SPEC = dict(
 meta_title='Debt Payoff Calculator: Snowball vs Avalanche',
 desc='Plan your debt-free date with the snowball or avalanche method. Enter balances, APRs and payments to see payoff order, total interest and interest saved.',
 h1='Debt Payoff Calculator', sub='Snowball or avalanche: plan your debt-free date',
 banner='Enter your debts, minimum payments and any extra monthly amount to see how long it takes to be debt-free and how much interest you save.',
 card_title='Your Debts', placeholder='Enter your debts', chart_title='Principal vs. Interest',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('credit-card-payoff-calculator','Credit Card Payoff Calculator'),('loan-calculator','Loan Calculator'),('interest-calculator','Interest Calculator'),('payment-calculator','Payment Calculator'),('student-loan-calculator','Student Loan Calculator'),('net-worth-calculator','Net Worth Calculator')],
 sources=[('CFPB: Managing debt','https://www.consumerfinance.gov/consumer-tools/debt-collection/'),('FTC: Getting out of debt','https://consumer.ftc.gov/credit-loans-debt'),('Federal Reserve: Consumer credit','https://www.federalreserve.gov/releases/g19/current/')],
 disclaimer='Results are estimates based on the figures you enter and are for general information only. This is not financial, tax or legal advice. Actual interest depends on lender methods, fees and rate changes.',
 footer_tag='Financial Planning Tool', home_label='Debt Payoff Calculator', home_after='credit-card-payoff-calculator',
 kw='debt payoff calculator debt snowball avalanche pay off debt faster credit card loan plan',
 hub='loans-and-investing-calculators', hub_after='credit-card-payoff-calculator',
)

JS = r'''// Debt Payoff Calculator (avalanche / snowball)
let state = { chart: null };
function sim(debts, extra, method) {
  const ds = debts.map(function (d) { return { n: d.n, b: d.bal, apr: d.apr, min: d.min, done: 0 }; });
  const budget = ds.reduce(function (s, d) { return s + d.min; }, 0) + extra;
  let m = 0, interest = 0; const order = [];
  while (ds.some(function (d) { return d.b > 0.005; }) && m < 1200) {
    m++; let avail = budget;
    ds.forEach(function (d) { if (d.b > 0.005) { const i = d.b * d.apr / 1200; d.b += i; interest += i; } });
    ds.forEach(function (d) { if (d.b > 0.005) { const p = Math.min(d.min, d.b); d.b -= p; avail -= p; } });
    const act = ds.filter(function (d) { return d.b > 0.005; }).sort(function (a, b) { return method === 'avalanche' ? b.apr - a.apr : a.b - b.b; });
    for (let k = 0; k < act.length && avail > 0.0001; k++) { const p = Math.min(avail, act[k].b); act[k].b -= p; avail -= p; }
    ds.forEach(function (d) { if (d.b <= 0.005 && !d.done) { d.done = m; order.push({ n: d.n, month: m }); } });
  }
  return { months: m, interest: interest, order: order, budget: budget, stuck: ds.some(function (d) { return d.b > 0.005; }) };
}
function baseline(debts) {
  let months = 0, interest = 0;
  debts.forEach(function (d) {
    let b = d.bal, m = 0; const i = d.apr / 1200;
    if (d.min <= b * i && b > 0) { months = Infinity; return; }
    while (b > 0.005 && m < 1200) { const int = b * i; interest += int; b = b + int - d.min; m++; }
    months = Math.max(months, m);
  });
  return { months: months, interest: interest };
}
function computeDebts(o) {
  const debts = o.debts.filter(function (d) { return d.bal > 0; });
  return { plan: sim(debts, o.extra, o.method), base: baseline(debts), principal: debts.reduce(function (s, d) { return s + d.bal; }, 0), debts: debts };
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
function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
function dur(m) { const y = Math.floor(m / 12), r = m % 12; return (y ? y + ' yr ' : '') + (r || !y ? r + ' mo' : ''); }
function calculate() {
  const debts = [1, 2, 3].map(function (k) { return { n: ($('n' + k).value || 'Debt ' + k).trim(), bal: num('b' + k), apr: num('r' + k), min: num('m' + k) }; });
  const o = { debts: debts, extra: num('extra'), method: $('method').value };
  const active = debts.filter(function (d) { return d.bal > 0; });
  if (!active.length) { showResults(false); return; }
  const w = $('warnBox'), bad = active.filter(function (d) { return d.min <= d.bal * d.apr / 1200 && o.extra <= 0; });
  const x = computeDebts(o);
  if (x.plan.stuck) { w.style.display = 'block'; w.textContent = 'Your payments do not cover the interest on at least one debt. Increase a minimum or the extra payment.'; showResults(false); return; }
  w.style.display = 'none';
  $('resultLabel').textContent = 'Debt-Free In';
  $('resultValueDisplay').textContent = dur(x.plan.months);
  $('resultNote').textContent = 'Total interest ' + money(x.plan.interest) + ' · Monthly budget ' + money(x.plan.budget);
  const rows = [['Total debt today', money(x.principal)], ['Method', o.method === 'avalanche' ? 'Avalanche' : 'Snowball'], ['Monthly budget (minimums + extra)', money(x.plan.budget)]];
  x.plan.order.forEach(function (p, i) { rows.push(['Payoff #' + (i + 1) + ': ' + esc(p.n), 'Month ' + p.month]); });
  rows.push(['SUB:Total interest (your plan)', money(x.plan.interest)], ['SUB:Months to debt-free', x.plan.months + '']);
  if (isFinite(x.base.months)) rows.push(['Minimums only: months', x.base.months + ''], ['Minimums only: interest', money(x.base.interest)], ['Interest saved', money(Math.max(0, x.base.interest - x.plan.interest))], ['Months saved', Math.max(0, x.base.months - x.plan.months) + '']);
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.principal, x.plan.interest]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(0, 70%, 62%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['b1', 'r1', 'm1', 'b2', 'r2', 'm2', 'b3', 'r3', 'm3', 'extra'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeDebts, sim, baseline };
'''
