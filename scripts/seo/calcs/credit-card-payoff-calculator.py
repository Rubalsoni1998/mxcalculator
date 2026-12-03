from calc_builder import money, num, select, pair
SLUG = 'credit-card-payoff-calculator'
FORM = (
 pair(money('balance', 'Credit Card Balance', 5000, 'What you owe on the card today.', 100), num('apr', 'Interest Rate (APR %)', 22, 'The annual percentage rate on your statement. Credit cards often charge 20 to 30 percent.', 0, 100, 0.01))
 + select('mode', 'What do you want to find?', [('pay', 'How long to pay off with a monthly payment', True), ('months', 'Monthly payment needed to be debt-free by a date', False)], 'Choose a fixed payment to see the payoff time, or a target time to see the payment you need.')
 + pair(money('payment', 'Monthly Payment', 200, 'The fixed amount you pay each month. Used when finding payoff time.', 10), num('target', 'Target Months', 24, 'Number of months in which you want to be debt-free. Used when finding the payment.', 1, 600, 1))
 + money('extra', 'Extra One-Time Payment Now (Optional)', 0, 'A lump sum applied to the balance today.', 100)
)
NOTE = 'Interest is charged monthly at APR ÷ 12 on the balance. This assumes no new purchases and a fixed rate.'

BODY = '''<h2>About the Credit Card Payoff Calculator</h2>
      <p>This credit card payoff calculator tells you <strong>how long it will take to pay off your balance</strong> with a fixed monthly payment, or <strong>how much you need to pay each month</strong> to be debt-free by a target date. It also shows the total interest you will pay and how much interest you save by paying more. Credit card interest compounds on the unpaid balance, so small increases in your payment can shorten the payoff by years.</p>

      <h2>Credit Card Payoff Formula</h2>
      <p>Each month the card charges interest on the remaining balance, then your payment is subtracted:</p>
      <p><code>Interest = balance × APR ÷ 12</code><br><code>New balance = balance + interest − payment</code></p>
      <p>To find the payment needed to clear a balance in n months, use the loan payment formula with monthly rate i = APR ÷ 12:</p>
      <p><code>Payment = balance × i ÷ (1 − (1 + i)^−n)</code></p>
      <p>To find the number of months for a given payment: <code>n = −ln(1 − balance × i ÷ payment) ÷ ln(1 + i)</code>. The payment must be larger than the first month's interest, or the balance never falls.</p>
      <div class="example">
        <p><strong>Example:</strong> You owe $5,000 at 22 percent APR and pay $200 a month.</p>
        <p>First-month interest is 5,000 × 0.22 ÷ 12 = $91.67, so only $108.33 reduces the balance. You are debt-free in <strong>34 months</strong> and pay about <strong>$1,750 in interest</strong>, for a total of $6,750.</p>
      </div>
      <div class="example">
        <p><strong>Example (target date):</strong> To clear the same $5,000 in 24 months you need about <strong>$259.39 a month</strong>, which costs roughly $1,225 in interest.</p>
      </div>

      <h2>How Your Payment Changes the Payoff</h2>
      <p>For a $5,000 balance at 22 percent APR:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Monthly payment</th><th>Months to pay off</th><th>Total interest</th></tr></thead>
        <tbody>
          <tr><td>$150</td><td>52</td><td>$2,798</td></tr>
          <tr><td>$200</td><td>34</td><td>$1,750</td></tr>
          <tr><td>$300</td><td>21</td><td>$1,022</td></tr>
        </tbody></table></div>
      <p>Raising the payment from $150 to $300 cuts the payoff time by more than half and saves about $1,776 in interest.</p>

      <h2>The Danger of Minimum Payments</h2>
      <p>Card issuers typically set the minimum at about 1 percent of the balance plus interest, or a small percentage such as 2 percent. As the balance falls, so does the minimum, which stretches payoff over many years. The CFPB requires statements to show how long it takes to pay off at the minimum. Paying a fixed dollar amount, even slightly more than the first minimum, is much faster.</p>

      <h2>Strategies to Pay Off Cards Faster</h2>
      <ul>
        <li><strong>Pay more than the minimum</strong> and keep the payment fixed even as the minimum drops.</li>
        <li><strong>Debt avalanche:</strong> pay extra on the card with the highest APR first. This minimizes total interest.</li>
        <li><strong>Debt snowball:</strong> pay off the smallest balance first for quick wins and motivation.</li>
        <li><strong>Balance transfer:</strong> a 0 percent intro APR card can pause interest, but watch the transfer fee, usually 3 to 5 percent.</li>
        <li><strong>Personal loan consolidation:</strong> a lower fixed rate can reduce interest if you stop adding new charges.</li>
      </ul>
      <p>Compare options with the <a href="loan-calculator.html">loan calculator</a>, or plan several debts at once with the <a href="debt-payoff-calculator.html">debt payoff calculator</a>.</p>'''

FAQS = [
 ('How long will it take to pay off my credit card?', 'It depends on the balance, APR and monthly payment. A $5,000 balance at 22 percent APR with $200 payments takes 34 months. Enter your own numbers above.'),
 ('How much should I pay each month to be debt-free in 2 years?', 'Use the payment mode above and enter 24 months. For $5,000 at 22 percent APR, that is about $259 per month.'),
 ('How is credit card interest calculated?', 'Issuers convert the APR to a daily rate and charge it on your daily balance, adding it to the account monthly. This calculator uses APR ÷ 12 on the monthly balance, which is a close estimate.'),
 ('Why is my balance barely going down?', 'When the APR is high, most of a small payment goes to interest. At 22 percent, interest on $5,000 is about $92 a month, so a $100 payment reduces the principal by only about $8.'),
 ('Is it better to pay the highest-rate card first?', 'Mathematically yes. The avalanche method saves the most interest. The snowball method costs a little more but works well for people who need early wins.'),
 ('What happens if my payment is less than the monthly interest?', 'The balance grows instead of shrinking and the debt is never paid off. The calculator warns you when this happens.'),
]

SPEC = dict(
 meta_title='Credit Card Payoff Calculator: Months & Interest',
 desc='Find how long to pay off your credit card, or the monthly payment needed to be debt-free by a date. See total interest and savings from paying extra.',
 h1='Credit Card Payoff Calculator', sub='See how long it takes to pay off your card',
 banner='Enter your balance, APR and monthly payment to see your payoff date and total interest, or set a target date to find the payment you need.',
 card_title='Credit Card Details', placeholder='Enter your card details', chart_title='Principal vs. Interest',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('debt-payoff-calculator','Debt Payoff Calculator'),('loan-calculator','Loan Calculator'),('interest-calculator','Interest Calculator'),('payment-calculator','Payment Calculator'),('interest-rate-calculator','Interest Rate Calculator'),('student-loan-calculator','Student Loan Calculator')],
 sources=[('CFPB: Credit cards','https://www.consumerfinance.gov/consumer-tools/credit-cards/'),('FTC: Credit cards','https://consumer.ftc.gov/credit-loans-debt'),('Federal Reserve: Consumer credit','https://www.federalreserve.gov/releases/g19/current/')],
 disclaimer='Results are estimates based on the figures you enter and are for general information only. This is not financial, tax or legal advice. Actual interest depends on your issuer\'s daily balance method, fees and rate changes.',
 footer_tag='Financial Planning Tool', home_label='Credit Card Payoff Calculator', home_after='loan-calculator',
 kw='credit card payoff calculator pay off credit card debt minimum payment apr interest months',
 hub='loans-and-investing-calculators', hub_after='loan-calculator',
)

JS = r'''// Credit Card Payoff Calculator
let state = { chart: null };
function simulate(bal, apr, pay) {
  const i = apr / 1200; let months = 0, interest = 0, b = bal;
  if (pay <= b * i && b > 0) return { never: true };
  while (b > 0.005 && months < 1200) { const int = b * i; interest += int; b = b + int - pay; months++; if (b < 0) b = 0; }
  return { never: false, months: months, interest: interest, total: bal + interest };
}
function payFor(bal, apr, n) { const i = apr / 1200; return i === 0 ? bal / n : bal * i / (1 - Math.pow(1 + i, -n)); }
function computeCard(o) {
  const bal = Math.max(0, o.balance - o.extra);
  const pay = o.mode === 'months' ? payFor(bal, o.apr, o.target) : o.payment;
  const r = simulate(bal, o.apr, pay);
  const ref = o.mode === 'pay' ? simulate(bal, o.apr, Math.max(pay / 2, 0)) : null;
  return { bal: bal, pay: pay, r: r, ref: ref, firstInterest: bal * o.apr / 1200 };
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
function num(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }
function when(m) { const d = new Date(); d.setMonth(d.getMonth() + m); return d.toLocaleDateString('en-US', { month: 'long', year: 'numeric' }); }
function dur(m) { const y = Math.floor(m / 12), r = m % 12; return (y ? y + ' yr ' : '') + (r || !y ? r + ' mo' : ''); }
function calculate() {
  const o = { balance: num('balance'), apr: num('apr'), mode: $('mode').value, payment: num('payment'), target: Math.max(1, Math.round(num('target'))), extra: num('extra') };
  if (!(o.balance > 0)) { showResults(false); return; }
  const x = computeCard(o), w = $('warnBox');
  if (x.bal <= 0) { $('resultLabel').textContent = 'Paid off'; $('resultValueDisplay').textContent = money(0); $('resultNote').textContent = 'Your extra payment covers the full balance.'; w.style.display = 'none'; $('breakdownTableBody').innerHTML = ''; showResults(true); return; }
  if (x.r.never) { showResults(false); return; }
  $('resultLabel').textContent = o.mode === 'months' ? 'Monthly Payment Needed' : 'Time to Pay Off';
  $('resultValueDisplay').textContent = o.mode === 'months' ? money(x.pay) : dur(x.r.months);
  $('resultNote').textContent = 'Debt-free by ' + when(x.r.months) + ' · Total interest ' + money(x.r.interest);
  if (o.mode === 'pay' && x.firstInterest >= o.payment) { w.style.display = 'block'; w.textContent = 'Your payment does not cover the first month\'s interest (' + money(x.firstInterest) + '), so the balance would never be paid off. Increase the payment.'; showResults(false); return; }
  w.style.display = 'none';
  const rows = [['Starting balance', money(x.bal)], ['Interest rate (APR)', o.apr + '%'], ['Monthly payment', money(x.pay)], ['Interest in month one', money(x.firstInterest)],
    ['Months to pay off', x.r.months + ''], ['SUB:Total interest', money(x.r.interest)], ['SUB:Total paid', money(x.r.total)]];
  if (x.ref && !x.ref.never) rows.push(['Interest if you paid half as much', money(x.ref.interest)], ['Interest saved vs. half payment', money(x.ref.interest - x.r.interest)]);
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.bal, x.r.interest]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(0, 70%, 62%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['balance', 'apr', 'payment', 'extra'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeCard, simulate, payFor };
'''
