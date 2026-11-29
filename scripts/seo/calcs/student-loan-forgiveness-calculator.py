from calc_builder import money, num, select, pair
FORM = (
 pair(money('balance', 'Federal Loan Balance', 50000, 'Total Direct Loan balance. Parent PLUS loans do not qualify for RAP unless consolidated under its rules.', 500),
      num('rate', 'Weighted Interest Rate (%)', 6.5, 'Average interest rate across your loans.', 0, 15, 0.05))
 + pair(money('agi', 'Adjusted Gross Income (AGI)', 55000, 'Line 11 of your Form 1040. RAP uses your total AGI with nothing excluded.', 1000),
        num('growth', 'Yearly Income Growth (%)', 3, 'How fast you expect your income to rise each year.', 0, 15, 0.5))
 + pair(num('dependents', 'Dependents', 0, 'Each dependent on your tax return lowers the monthly RAP payment by $50.', 0, 10, 1),
        select('pslf', 'Public Service Loan Forgiveness?', [('0', 'No', True), ('1', 'Yes, I work for a qualifying employer', False)], 'PSLF forgives the balance tax-free after 120 qualifying payments while you work for a government or nonprofit employer.'))
)
NOTE = 'Models the Repayment Assistance Plan (RAP) that opened July 1, 2026, using the formula in the 2025 law. Compare the result with the Tiered Standard Plan. Always confirm with your loan servicer or the Federal Student Aid Loan Simulator.'
BODY = '''<h2>About the Student Loan Forgiveness Calculator</h2>
      <p>This student loan forgiveness calculator estimates your monthly payment under the <strong>Repayment Assistance Plan (RAP)</strong>, the income-driven repayment plan that opened on July 1, 2026. It runs your loan month by month with rising income to show when it is paid off, or how much is <strong>forgiven after 30 years (360 payments)</strong>. It then compares the total cost with the Tiered Standard Plan and shows the effect of tax-free Public Service Loan Forgiveness (PSLF) after 120 payments. Updated November 27, 2026.</p>

      <h2>How the RAP Payment Is Calculated</h2>
      <p>RAP uses your <strong>total adjusted gross income (AGI)</strong>, with no income protected, and a percentage that rises by one point for every $10,000 of income:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Adjusted gross income</th><th>Percentage of AGI</th></tr></thead>
        <tbody>
          <tr><td>$10,000 or less</td><td>$10 a month flat</td></tr>
          <tr><td>$10,001 to $20,000</td><td>1%</td></tr>
          <tr><td>$20,001 to $30,000</td><td>2%</td></tr>
          <tr><td>$30,001 to $40,000</td><td>3%</td></tr>
          <tr><td>$40,001 to $50,000</td><td>4%</td></tr>
          <tr><td>$50,001 to $60,000</td><td>5%</td></tr>
          <tr><td>$60,001 to $70,000</td><td>6%</td></tr>
          <tr><td>$70,001 to $80,000</td><td>7%</td></tr>
          <tr><td>$80,001 to $90,000</td><td>8%</td></tr>
          <tr><td>$90,001 to $100,000</td><td>9%</td></tr>
          <tr><td>Over $100,000</td><td>10%</td></tr>
        </tbody></table></div>
      <p><code>Monthly payment = (AGI × percentage ÷ 12) − ($50 × dependents), never less than $10</code></p>
      <div class="example">
        <p><strong>Example:</strong> A borrower with $55,000 of AGI and no dependents falls in the 5% band.</p>
        <p>$55,000 × 5% ÷ 12 = <strong>$229.17 a month</strong>. With two dependents the payment drops by $100 to about $129.17.</p>
      </div>

      <h2>Built-In RAP Benefits</h2>
      <ul>
        <li><strong>Interest waiver:</strong> If your payment does not cover the month's interest, the unpaid interest is waived, so your balance does not grow.</li>
        <li><strong>Principal match:</strong> If your payment reduces principal by less than $50, the government adds a match so principal falls by up to $50 a month (never more than you paid).</li>
        <li><strong>$10 minimum:</strong> There are no $0 payments.</li>
        <li><strong>On-time payments:</strong> You must pay in full and on time to receive the interest waiver and match for the month.</li>
      </ul>

      <h2>Forgiveness: Timelines and Taxes</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Program</th><th>Payments needed</th><th>Federal tax on forgiven amount</th></tr></thead>
        <tbody>
          <tr><td>RAP</td><td>360 (30 years)</td><td>Taxable as income after 2025</td></tr>
          <tr><td>Public Service Loan Forgiveness</td><td>120 (10 years)</td><td>Tax-free</td></tr>
          <tr><td>Old IBR and PAYE plans</td><td>240 or 300 (20 or 25 years)</td><td>Taxable as income after 2025</td></tr>
        </tbody></table></div>
      <p>The American Rescue Plan exclusion for student loan forgiveness expired on December 31, 2025, so balances forgiven under income-driven plans from 2026 are generally taxable. Forgiveness due to death or total and permanent disability stays tax-free, and PSLF is tax-free.</p>

      <h2>RAP vs the Tiered Standard Plan</h2>
      <p>For new loans, the Tiered Standard Plan sets a fixed payment over a term based on your balance: 10 years under $25,000, 15 years from $25,000 to $49,999, 20 years from $50,000 to $99,999 and 25 years from $100,000. It costs less in total interest if you can afford the higher payment. RAP lowers payments when income is modest, but you may pay for longer. Compare costs for a loan with the <a href="loan-calculator.html">loan calculator</a>, or look at payoff timing with the <a href="amortization-calculator.html">amortization calculator</a>.</p>
      <h2>Who Can Use RAP</h2>
      <ul>
        <li>Borrowers with Direct Loans, including those disbursed before or after July 1, 2026.</li>
        <li>It is the only income-driven plan for new loans made from July 1, 2026.</li>
        <li>Married borrowers filing jointly use joint AGI, and those filing separately use their own.</li>
      </ul>'''
FAQS = [
 ('What is the Repayment Assistance Plan (RAP)?', 'RAP is the federal income-driven repayment plan created by the 2025 tax and spending law. It opened on July 1, 2026. Payments are 1% to 10% of adjusted gross income with a $10 minimum, and any balance is forgiven after 30 years.'),
 ('How is my RAP payment calculated?', 'Multiply your AGI by the percentage for your income band, divide by 12, and subtract $50 for each dependent. The minimum is $10 a month.'),
 ('Is student loan forgiveness taxable in 2026?', 'Generally yes. The federal tax exclusion for income-driven plan forgiveness expired on December 31, 2025. Public Service Loan Forgiveness and discharges for death or total and permanent disability remain tax-free.'),
 ('How long until loan forgiveness under RAP?', 'Any remaining balance is forgiven after 360 qualifying on-time payments, which is 30 years.'),
 ('How does PSLF work with RAP?', 'RAP payments count toward PSLF. If you work full-time for a qualifying government or nonprofit employer, your balance is forgiven tax-free after 120 qualifying payments.'),
 ('What is the RAP principal match?', 'If your monthly payment reduces your principal by less than $50, the government adds a match so your principal falls by up to $50, not more than the amount you paid.'),
 ('Does my balance grow under RAP?', 'No. If your payment is less than the interest, the unpaid interest is waived each month as long as you pay on time, so the balance does not grow.'),
 ('Is RAP better than the Standard Plan?', 'It depends on your income and balance. RAP gives lower payments and forgiveness for lower earners, while the Standard Plan costs less in total if you can afford the higher payment. Compare both with this calculator.'),
]
SPEC = dict(
 meta_title='Student Loan Forgiveness Calculator (RAP 2026)',
 desc='Estimate your RAP student loan payment, years to payoff and forgiven balance under 2026 rules. Compare with the standard plan and PSLF. Free calculator.',
 h1='Student Loan Forgiveness Calculator', sub='RAP payment, payoff time and forgiveness under 2026 rules',
 banner='Enter your loan balance, interest rate, income and dependents to estimate your RAP payment and how much could be forgiven.',
 card_title='Loan & Income Details', placeholder='Enter loan details', chart_title='Loan Balance Over Time',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('loan-calculator','Loan Calculator'),('amortization-calculator','Amortization Schedule Calculator'),('interest-rate-calculator','Interest Rate Calculator'),('payment-calculator','Payment Calculator'),('salary-calculator','Salary Calculator'),('tax-bracket-calculator','Tax Bracket Calculator')],
 sources=[('Federal Student Aid: Repayment Assistance Plan','https://studentaid.gov/announcements-events/rap'),('Federal Student Aid: Loan Simulator','https://studentaid.gov/loan-simulator/'),('IRS: Student loan debt cancellation','https://www.irs.gov/taxtopics/tc431'),('Public Law 119-21 (2025 reconciliation law)','https://www.congress.gov/bill/119th-congress/house-bill/1')],
 disclaimer='Estimate for general information using the RAP formula in Public Law 119-21 and a simplified model of income growth. Servicers calculate your actual payment from your tax return. This is not financial or tax advice.',
 footer_tag='Student Loan Tool', home_label='Student Loan Forgiveness Calculator (RAP)', home_after='auto-loan-calculator',
 kw='student loan forgiveness rap repayment assistance plan idr pslf income driven 2026 federal loans', hub='loans-and-investing-calculators', hub_after='interest-rate-calculator',
)
JS = r'''// Student Loan Forgiveness Calculator (Repayment Assistance Plan, from July 1, 2026)
// Sources: Public Law 119-21 (RAP formula, $50 dependent reduction, $10 minimum, interest waiver, $50 principal match, 30-year forgiveness); Tiered Standard Plan terms.
let state = { chart: null };

function rapPayment(agi, dependents) {
  const rate = Math.min(10, Math.max(0, Math.floor((agi - 1) / 10000)));   // 1% per $10,000 band, cap 10%
  return Math.max(10, agi * rate / 100 / 12 - 50 * dependents);
}
function standardTerm(bal) { return bal < 25000 ? 10 : bal < 50000 ? 15 : bal < 100000 ? 20 : 25; }

function simulateRap(o) {
  let bal = o.balance, paid = 0, waived = 0, matched = 0, months = 0, balances = [bal], firstPay = rapPayment(o.agi, o.dependents);
  const r = o.rate / 100 / 12, limit = o.pslf ? 120 : 360;
  let pslfForgiven = 0;
  for (let m = 1; m <= limit && bal > 0.005; m++) {
    const agi = o.agi * Math.pow(1 + o.growth / 100, Math.floor((m - 1) / 12));
    let pay = rapPayment(agi, o.dependents);
    const interest = bal * r;
    if (pay >= bal + interest) pay = bal + interest;
    let p = 0, match = 0;
    if (pay >= interest) p = pay - interest; else waived += interest - pay;
    if (pay < bal + interest) { match = Math.max(0, Math.min(50, pay) - p); match = Math.min(match, bal - p); }
    bal = Math.max(0, bal - p - match);
    paid += pay; matched += match; months = m;
    if (m % 12 === 0) balances.push(bal);
  }
  if (months % 12 !== 0) balances.push(bal);
  const forgiven = bal > 0.005 ? bal : 0;
  return { paid: paid, waived: waived, matched: matched, months: months, forgiven: forgiven, balances: balances, firstPay: firstPay, paidOff: forgiven === 0 };
}
function simulateStandard(balance, rate) {
  const n = standardTerm(balance) * 12, r = rate / 100 / 12;
  const pay = r === 0 ? balance / n : balance * r / (1 - Math.pow(1 + r, -n));
  const balances = [balance]; let bal = balance;
  for (let m = 1; m <= n; m++) { bal = bal * (1 + r) - pay; if (m % 12 === 0) balances.push(Math.max(0, bal)); }
  return { pay: pay, total: pay * n, interest: pay * n - balance, years: n / 12, balances: balances };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) { if (!isFinite(v)) return '–'; d = d === undefined ? 2 : d;
  return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function val(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }
function yrs(m) { return (m / 12).toFixed(1) + ' years'; }

function calculate() {
  const balance = parseFloat($('balance').value), agi = parseFloat($('agi').value);
  if (!(balance > 0) || !(agi >= 0)) { showResults(false); return; }
  const o = { balance: balance, rate: val('rate'), agi: agi, growth: val('growth'), dependents: Math.floor(val('dependents')), pslf: $('pslf').value === '1' };
  const rap = simulateRap(o), std = simulateStandard(balance, o.rate);
  $('resultLabel').textContent = 'RAP Monthly Payment (First Year)';
  $('resultValueDisplay').textContent = money(rap.firstPay, 2);
  $('resultNote').textContent = rap.paidOff ? 'Paid off in about ' + yrs(rap.months) + ' · total paid ' + money(rap.paid, 0)
    : money(rap.forgiven, 0) + ' forgiven after ' + (o.pslf ? '120 PSLF payments (tax-free)' : '30 years (taxable)');
  const warn = $('warnBox');
  if (!o.pslf && rap.forgiven > 0) { warn.style.display = 'block'; warn.textContent = 'Forgiveness after 2025 is generally treated as taxable income. A ' + money(rap.forgiven, 0) + ' forgiven balance could add a large tax bill in the year it is forgiven.'; }
  else if (o.pslf) { warn.style.display = 'block'; warn.textContent = 'PSLF requires full-time work for a qualifying employer and 120 qualifying payments. Forgiveness is federal tax-free.'; }
  else warn.style.display = 'none';
  const rows = [
    ['Loan balance and rate', money(balance, 0) + ' at ' + o.rate + '%'],
    ['Year 1 RAP payment', money(rap.firstPay)],
    ['Total paid under RAP', money(rap.paid, 0)],
    ['Unpaid interest waived', money(rap.waived, 0)],
    ['Principal match received', money(rap.matched, 0)],
    ['SUB:' + (rap.paidOff ? 'RAP payoff time' : 'Balance forgiven'), rap.paidOff ? yrs(rap.months) : money(rap.forgiven, 0)],
    ['Tiered Standard Plan payment (' + std.years + ' years)', money(std.pay)],
    ['Total paid, Standard Plan', money(std.total, 0)],
    ['Interest paid, Standard Plan', money(std.interest, 0)],
    ['SUB:RAP vs Standard (total paid)', (rap.paid <= std.total ? 'RAP is ' + money(std.total - rap.paid, 0) + ' lower' : 'RAP is ' + money(rap.paid - std.total, 0) + ' higher')]
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart(rap.balances, std.balances);
}
function drawChart(a, b) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(a, b); }, 200); return; }
  const n = Math.max(a.length, b.length), labels = [];
  for (let i = 0; i < n; i++) labels.push('Year ' + i);
  const pad = function (x) { const y = x.slice(); while (y.length < n) y.push(0); return y; };
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'line',
    data: { labels: labels, datasets: [
      { label: 'RAP balance', data: pad(a), borderColor: 'hsl(215, 70%, 40%)', backgroundColor: 'hsla(215, 70%, 40%, .1)', tension: .2, pointRadius: 0, fill: true },
      { label: 'Standard Plan balance', data: pad(b), borderColor: 'hsl(150, 55%, 42%)', tension: .2, pointRadius: 0 }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.dataset.label + ': ' + money(c.raw, 0); } } } }, scales: { y: { ticks: { callback: function (v) { return '$' + v.toLocaleString(); } } } } } });
}
function clearForm() { ['balance', 'rate', 'agi', 'growth', 'dependents'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { rapPayment, simulateRap, simulateStandard, standardTerm };
'''
