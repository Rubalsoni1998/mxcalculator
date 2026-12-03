from calc_builder import money, num, select, pair
SLUG = 'student-loan-calculator'
FORM = (
 pair(money('balance', 'Loan Balance', 30000, 'The total amount you owe, including any interest that has capitalized.', 500), num('rate', 'Interest Rate (%)', 6.52, 'Fixed annual rate. The 2026-27 federal undergraduate rate is 6.52 percent.', 0, 25, 0.01))
 + pair(select('term', 'Repayment Term', [('5', '5 years', False), ('10', '10 years (standard federal)', True), ('15', '15 years', False), ('20', '20 years', False), ('25', '25 years', False), ('30', '30 years', False)], 'The standard federal repayment plan is 10 years.'),
        money('extra', 'Extra Monthly Payment', 100, 'Optional extra you add each month. It goes straight to principal.', 10))
 + money('lump', 'One-Time Extra Payment Now (Optional)', 0, 'A lump sum applied to the balance today, such as a tax refund.', 100)
)
NOTE = 'Federal loans use simple daily interest; this calculator uses standard monthly amortization, which is a close estimate.'

BODY = '''<h2>About the Student Loan Calculator</h2>
      <p>This student loan calculator estimates your <strong>monthly payment, total interest and payoff date</strong> for federal or private student loans, and shows how <strong>extra payments</strong> shorten repayment and cut interest. Enter your balance, interest rate and repayment term. Add an extra monthly amount or a one-time lump sum to see exactly how many months and how much interest you save.</p>

      <h2>Student Loan Payment Formula</h2>
      <p><code>Monthly payment = L × i ÷ (1 − (1 + i)^−n)</code></p>
      <p>L is the loan balance, i is the monthly interest rate (annual rate ÷ 12) and n is the number of monthly payments (years × 12). Each month, interest is balance × i, and the rest of your payment reduces the principal. Total interest equals the payment times n, minus the balance.</p>
      <div class="example">
        <p><strong>Example:</strong> You owe $30,000 at 6.52 percent on a 10-year plan.</p>
        <p>The monthly payment is <strong>$340.95</strong> and total interest is <strong>$10,913.92</strong>. Adding $100 a month pays the loan off in <strong>86 months</strong> and saves <strong>$3,359.17</strong> in interest.</p>
      </div>

      <h2>Monthly Payment per $10,000 at 6.52%</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Term</th><th>Monthly payment</th><th>Total interest</th></tr></thead>
        <tbody>
          <tr><td>5 years</td><td>$195.76</td><td>$1,745.31</td></tr>
          <tr><td>10 years</td><td>$113.65</td><td>$3,637.97</td></tr>
          <tr><td>20 years</td><td>$74.68</td><td>$7,922.03</td></tr>
          <tr><td>25 years</td><td>$67.65</td><td>$10,293.72</td></tr>
        </tbody></table></div>
      <p>A longer term lowers the monthly payment but raises the total interest you pay.</p>

      <h2>2026-27 Federal Student Loan Interest Rates</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Loan type</th><th>Fixed rate (disbursed July 1, 2026 to June 30, 2027)</th></tr></thead>
        <tbody>
          <tr><td>Direct Subsidized and Unsubsidized (undergraduate)</td><td>6.52%</td></tr>
          <tr><td>Direct Unsubsidized (graduate and professional)</td><td>8.07%</td></tr>
          <tr><td>Direct PLUS (parents)</td><td>9.07%</td></tr>
        </tbody></table></div>
      <p>Federal rates are set each year from the 10-year Treasury auction and are fixed for the life of each loan. Private lenders set their own fixed or variable rates based on your credit. Always confirm the current rate on StudentAid.gov.</p>

      <h2>How to Pay Off Student Loans Faster</h2>
      <ul>
        <li><strong>Pay extra toward principal.</strong> Tell your servicer the extra amount applies to principal, not to future payments.</li>
        <li><strong>Make biweekly payments.</strong> Half payments every two weeks produce one extra payment per year.</li>
        <li><strong>Target the highest rate first</strong> if you have several loans. Use the <a href="debt-payoff-calculator.html">debt payoff calculator</a> to plan.</li>
        <li><strong>Consider refinancing</strong> private loans if your credit has improved. Refinancing federal loans gives up federal protections.</li>
        <li><strong>Claim the interest deduction.</strong> Up to $2,500 of student loan interest may be deductible, subject to income limits.</li>
      </ul>
      <p>See your full amortization with the <a href="amortization-calculator.html">amortization calculator</a>, or compare against other debts with the <a href="loan-calculator.html">loan calculator</a>.</p>'''

FAQS = [
 ('How do I calculate my monthly student loan payment?', 'Use the amortization formula L × i ÷ (1 − (1 + i)^−n), where L is the balance, i the monthly rate and n the number of months. This calculator does it for you.'),
 ('What is the current federal student loan interest rate?', 'For loans first disbursed July 1, 2026 to June 30, 2027, the fixed rates are 6.52 percent for undergraduates, 8.07 percent for graduate students and 9.07 percent for Parent PLUS loans.'),
 ('How much will extra payments save me?', 'Even small extra payments help. On a $30,000 loan at 6.52 percent over 10 years, $100 extra per month saves roughly $3,359.17 in interest and many months of payments.'),
 ('What is the standard repayment term for federal student loans?', 'The standard repayment plan is 10 years. Other plans extend repayment to 20 or 25 years or tie payments to your income.'),
 ('Is student loan interest tax deductible?', 'You can generally deduct up to $2,500 of qualified student loan interest per year, with the deduction phasing out at higher incomes. See IRS Publication 970.'),
 ('Should I refinance my student loans?', 'Refinancing can lower your rate, but refinancing federal loans into a private loan means losing income-driven plans, forgiveness options and deferment protections.'),
]

SPEC = dict(
 meta_title='Student Loan Calculator: Payment & Payoff Time',
 desc='Calculate your student loan payment, total interest and payoff date. See how extra payments save time and money. Uses 2026-27 federal rates. Free.',
 h1='Student Loan Calculator', sub='Estimate your payment and see how extra payments help',
 banner='Enter your balance, rate and term to see your monthly payment, total interest and how much extra payments save.',
 card_title='Student Loan Details', placeholder='Enter your loan details', chart_title='Principal vs. Interest',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('loan-calculator','Loan Calculator'),('amortization-calculator','Amortization Calculator'),('debt-payoff-calculator','Debt Payoff Calculator'),('interest-calculator','Interest Calculator'),('payment-calculator','Payment Calculator'),('student-loan-forgiveness-calculator','Student Loan Forgiveness Calculator')],
 sources=[('Federal Student Aid: Interest rates and fees','https://studentaid.gov/understand-aid/types/loans/interest-rates'),('Federal Student Aid: Repayment plans','https://studentaid.gov/manage-loans/repayment/plans'),('IRS Publication 970','https://www.irs.gov/publications/p970')],
 disclaimer='Results are estimates based on the figures you enter and are for general information only. This is not financial, tax or legal advice. Servicer methods, plan eligibility and federal rules change; confirm details with your loan servicer or StudentAid.gov.',
 footer_tag='Financial Planning Tool', home_label='Student Loan Calculator', home_after='debt-payoff-calculator',
 kw='student loan calculator student loan payment federal loan interest rate 2026 payoff extra payments repayment',
 hub='loans-and-investing-calculators', hub_after='debt-payoff-calculator',
)

JS = r'''// Student Loan Calculator
let state = { chart: null };
function pmt(L, rate, years) { const i = rate / 1200, n = years * 12; return L <= 0 ? 0 : i === 0 ? L / n : L * i / (1 - Math.pow(1 + i, -n)); }
function payoff(bal, rate, pay) {
  const i = rate / 1200; let b = bal, m = 0, interest = 0;
  while (b > 0.005 && m < 1200) { const int = b * i; interest += int; b = b + int - pay; m++; if (pay <= int) return null; }
  return { months: m, interest: interest };
}
function computeStudent(o) {
  const bal = Math.max(0, o.balance - o.lump), base = pmt(bal, o.rate, o.term);
  const std = payoff(bal, o.rate, base), fast = payoff(bal, o.rate, base + o.extra);
  return { bal: bal, pay: base, std: std, fast: fast, stdInterest: base * o.term * 12 - bal };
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
function dur(m) { const y = Math.floor(m / 12), r = m % 12; return (y ? y + ' yr ' : '') + (r || !y ? r + ' mo' : ''); }
function calculate() {
  const o = { balance: num('balance'), rate: num('rate'), term: parseInt($('term').value, 10), extra: num('extra'), lump: num('lump') };
  if (!(o.balance > 0)) { showResults(false); return; }
  const x = computeStudent(o);
  $('warnBox').style.display = 'none';
  if (x.bal <= 0) { $('resultLabel').textContent = 'Paid off'; $('resultValueDisplay').textContent = money(0); $('resultNote').textContent = 'Your lump sum covers the full balance.'; $('breakdownTableBody').innerHTML = ''; showResults(true); return; }
  $('resultLabel').textContent = 'Monthly Payment';
  $('resultValueDisplay').textContent = money(x.pay);
  $('resultNote').textContent = 'Total interest ' + money(x.stdInterest) + ' over ' + o.term + ' years';
  const rows = [['Loan balance', money(x.bal)], ['Interest rate', o.rate + '%'], ['Term', o.term + ' years'], ['SUB:Monthly payment', money(x.pay)], ['SUB:Total interest (standard)', money(x.stdInterest)], ['Total paid (standard)', money(x.bal + x.stdInterest)]];
  if (o.extra > 0 && x.fast) rows.push(['With extra: monthly payment', money(x.pay + o.extra)], ['With extra: payoff time', dur(x.fast.months)], ['With extra: total interest', money(x.fast.interest)], ['SUB:Interest saved', money(x.stdInterest - x.fast.interest)], ['SUB:Time saved', dur(Math.max(0, o.term * 12 - x.fast.months))]);
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.bal, x.stdInterest]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(245, 75%, 60%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['balance', 'rate', 'extra', 'lump'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeStudent, pmt, payoff };
'''
