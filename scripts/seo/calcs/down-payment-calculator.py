from calc_builder import money, num, select, pair
SLUG = 'down-payment-calculator'
FORM = (
 pair(money('price', 'Home Price', 400000, 'The purchase price of the home.', 5000), num('downPct', 'Down Payment (%)', 20, 'The share of the price you pay upfront. 20 percent avoids PMI on a conventional loan.', 0, 100, 0.5))
 + pair(num('rate', 'Mortgage Rate (%)', 6.5, 'Your annual interest rate.', 0, 25, 0.01), select('term', 'Loan Term', [('30', '30 years', True), ('20', '20 years', False), ('15', '15 years', False)], 'Length of the mortgage.'))
 + pair(num('taxRate', 'Property Tax (% / year)', 1.1, 'Annual property tax as a percent of home price. The US average is about 1 percent.', 0, 5, 0.01), money('insurance', 'Home Insurance ($/year)', 1800, 'Annual homeowners insurance premium.', 100))
 + pair(money('hoa', 'HOA ($/month)', 0, 'Monthly homeowners association dues, if any.', 25), num('closing', 'Closing Costs (%)', 3, 'Lender, title and other fees, usually 2 to 5 percent of the price.', 0, 10, 0.25))
 + num('pmiRate', 'PMI Rate (% of loan / year)', 0.5, 'Private mortgage insurance applies when you put down less than 20 percent. Typical range is 0.3 to 1.5 percent a year.', 0, 3, 0.05)
)
NOTE = 'PMI is added when the down payment is under 20 percent. Property tax, insurance and PMI vary by location and lender.'

BODY = '''<h2>About the Down Payment Calculator</h2>
      <p>This down payment calculator shows <strong>how much cash you need to buy a home</strong> and how the size of your down payment changes your loan amount, monthly mortgage payment and private mortgage insurance (PMI). Enter the home price and your down payment percent to see the dollar amount, the <strong>cash needed at closing</strong>, and a total monthly payment including property tax, insurance and HOA. A comparison table shows how 5, 10, 15 and 20 percent down differ.</p>

      <h2>Down Payment Formulas</h2>
      <p><code>Down payment = home price × down payment %</code><br><code>Loan amount = home price − down payment</code><br><code>Monthly payment (P&amp;I) = L × i ÷ (1 − (1 + i)^−n)</code></p>
      <p>L is the loan amount, i the monthly rate (annual rate ÷ 12) and n the number of payments. Monthly PMI is <code>loan × PMI rate ÷ 12</code>, charged while the loan is above 80 percent of the home's value. Cash to close is the down payment plus closing costs.</p>
      <div class="example">
        <p><strong>Example:</strong> You buy a $400,000 home at 6.5 percent for 30 years.</p>
        <p>With 20 percent down you pay $80,000, borrow $320,000 and pay <strong>$2,022.62</strong> a month in principal and interest with no PMI. With 10 percent down you pay $40,000, borrow $360,000, pay $2,275.44 plus about $150 a month in PMI, so <strong>$2,425.44</strong>. Including 3 percent closing costs, 20 percent down needs <strong>$92,000</strong> in cash.</p>
      </div>

      <h2>How Down Payment Size Changes Your Payment</h2>
      <p>For a $400,000 home at 6.5 percent over 30 years, with PMI estimated at 0.5 percent of the loan per year:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Down payment</th><th>Cash down</th><th>Loan</th><th>Principal &amp; interest</th><th>PMI</th><th>Total</th></tr></thead>
        <tbody>
          <tr><td>3.5% (FHA minimum)</td><td>$14,000</td><td>$386,000</td><td>$2,439.78</td><td>$160.83</td><td>$2,600.62</td></tr>
          <tr><td>5%</td><td>$20,000</td><td>$380,000</td><td>$2,401.86</td><td>$158.33</td><td>$2,560.19</td></tr>
          <tr><td>10%</td><td>$40,000</td><td>$360,000</td><td>$2,275.44</td><td>$150.00</td><td>$2,425.44</td></tr>
          <tr><td>15%</td><td>$60,000</td><td>$340,000</td><td>$2,149.03</td><td>$141.67</td><td>$2,290.70</td></tr>
          <tr><td>20%</td><td>$80,000</td><td>$320,000</td><td>$2,022.62</td><td>$0</td><td>$2,022.62</td></tr>
        </tbody></table></div>
      <p>Each extra $20,000 down lowers the payment by roughly $126 a month at these terms. Actual PMI rates are often higher for smaller down payments and lower credit scores.</p>

      <h2>Minimum Down Payment by Loan Type</h2>
      <ul>
        <li><strong>Conventional:</strong> as little as 3 percent for first-time buyers on some programs, 5 percent typical. PMI until you reach 20 percent equity.</li>
        <li><strong>FHA:</strong> 3.5 percent with a credit score of 580 or higher, with upfront and annual mortgage insurance premiums.</li>
        <li><strong>VA:</strong> 0 percent for eligible veterans and service members, with a funding fee.</li>
        <li><strong>USDA:</strong> 0 percent in eligible rural areas, with income limits.</li>
        <li><strong>Jumbo:</strong> often 10 to 20 percent or more.</li>
      </ul>

      <h2>Is 20 Percent Down Required?</h2>
      <p>No. Twenty percent is the level at which lenders no longer require PMI on conventional loans, but many buyers put down less. A smaller down payment keeps cash available for repairs and emergencies, while a larger one cuts monthly cost and total interest. Weigh both with the <a href="mortgage-calculator.html">mortgage calculator</a>, estimate insurance costs with the <a href="pmi-calculator.html">PMI calculator</a>, and plan for fees with the <a href="closing-cost-calculator.html">closing cost calculator</a>.</p>

      <h2>Ways to Save for a Down Payment</h2>
      <ul>
        <li><strong>Set a target</strong> using the table above and divide by the months you have to save.</li>
        <li><strong>Use a high-yield savings account</strong> and see growth with the <a href="savings-calculator.html">savings calculator</a>.</li>
        <li><strong>Look into assistance programs.</strong> State and local housing agencies offer grants and low-interest second loans.</li>
        <li><strong>Gifts from family</strong> are allowed on many loans with a gift letter.</li>
      </ul>'''

FAQS = [
 ('How much down payment do I need for a house?', 'It depends on the loan. Conventional loans can start at 3 to 5 percent, FHA at 3.5 percent, and VA or USDA loans at 0 percent. Putting 20 percent down avoids PMI on conventional loans.'),
 ('How much is a 20 percent down payment on a $400,000 house?', 'Twenty percent of $400,000 is $80,000. Add roughly 2 to 5 percent for closing costs, so plan for about $88,000 to $100,000 in cash.'),
 ('What is PMI and when does it go away?', 'Private mortgage insurance protects the lender when you put down less than 20 percent. On conventional loans you can request cancellation at 80 percent loan-to-value, and it ends automatically at 78 percent.'),
 ('Should I put 20 percent down or less?', 'A larger down payment lowers your monthly payment and total interest and removes PMI. A smaller one preserves cash for emergencies and repairs. The right choice depends on your savings and the interest rate.'),
 ('Does the down payment include closing costs?', 'No. Closing costs are separate and typically add 2 to 5 percent of the price. This calculator shows both so you can see the total cash needed.'),
 ('Can I use a gift for my down payment?', 'Often yes. Most loan programs allow gift funds from family with a signed gift letter, though rules differ by loan type.'),
]

SPEC = dict(
 meta_title='Down Payment Calculator: How Much to Put Down',
 desc='Find your down payment, loan amount, monthly payment, PMI and cash needed at closing. Compare 5, 10, 15 and 20 percent down on any home price.',
 h1='Down Payment Calculator', sub='See how your down payment changes your mortgage',
 banner='Enter a home price and down payment percent to see the cash you need, your loan amount, PMI and total monthly payment.',
 card_title='Home Purchase Details', placeholder='Enter home purchase details', chart_title='Monthly Payment Breakdown',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('mortgage-calculator','Mortgage Calculator'),('pmi-calculator','PMI Calculator'),('closing-cost-calculator','Closing Cost Calculator'),('amortization-calculator','Amortization Calculator'),('property-tax-calculator','Property Tax Calculator'),('savings-calculator','Savings Calculator')],
 sources=[('CFPB: Down payments','https://www.consumerfinance.gov/owning-a-home/'),('HUD: FHA loans','https://www.hud.gov/buying/loans'),('VA Home Loans','https://www.va.gov/housing-assistance/home-loans/')],
 disclaimer='Results are estimates based on the figures you enter and are for general information only. This is not financial, tax or legal advice. Rates, PMI, taxes, insurance and loan rules vary by lender and location.',
 footer_tag='Home Buying Tool', home_label='Down Payment Calculator', home_after='mortgage-calculator',
 kw='down payment calculator how much down payment house 20 percent pmi cash to close mortgage',
 hub='home-buying-calculators', hub_after='mortgage-calculator',
)

JS = r'''// Down Payment Calculator
let state = { chart: null };
function pmt(L, rate, years) { const i = rate / 1200, n = years * 12; return L <= 0 ? 0 : i === 0 ? L / n : L * i / (1 - Math.pow(1 + i, -n)); }
function computeDown(o) {
  const down = o.price * o.downPct / 100, loan = Math.max(0, o.price - down);
  const pi = pmt(loan, o.rate, o.term);
  const pmi = o.downPct < 20 ? loan * o.pmiRate / 100 / 12 : 0;
  const tax = o.price * o.taxRate / 100 / 12, ins = o.insurance / 12;
  const closing = o.price * o.closing / 100;
  const total = pi + pmi + tax + ins + o.hoa;
  const months = o.term * 12, interest = pi * months - loan;
  return { down: down, loan: loan, pi: pi, pmi: pmi, tax: tax, ins: ins, hoa: o.hoa, total: total, closing: closing, cash: down + closing, interest: interest };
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
function calculate() {
  const o = { price: num('price'), downPct: Math.min(100, num('downPct')), rate: num('rate'), term: parseInt($('term').value, 10), taxRate: num('taxRate'), insurance: num('insurance'), hoa: num('hoa'), closing: num('closing'), pmiRate: num('pmiRate') };
  if (!(o.price > 0)) { showResults(false); return; }
  const x = computeDown(o);
  $('resultLabel').textContent = 'Down Payment (' + o.downPct + '%)';
  $('resultValueDisplay').textContent = money(x.down, 0);
  $('resultNote').textContent = 'Cash needed at closing: ' + money(x.cash, 0) + ' · Monthly payment: ' + money(x.total);
  const w = $('warnBox');
  if (o.downPct < 20 && o.downPct < 100) { w.style.display = 'block'; w.textContent = 'With less than 20% down you will likely pay PMI (about ' + money(x.pmi) + ' a month here). Putting down ' + money(o.price * 0.2, 0) + ' would remove it.'; } else w.style.display = 'none';
  const rows = [['Home price', money(o.price, 0)], ['Down payment', money(x.down, 0)], ['Loan amount', money(x.loan, 0)], ['Closing costs (' + o.closing + '%)', money(x.closing, 0)], ['SUB:Cash needed to close', money(x.cash, 0)],
    ['Principal and interest', money(x.pi)], ['PMI', money(x.pmi)], ['Property tax', money(x.tax)], ['Home insurance', money(x.ins)], ['HOA', money(x.hoa)], ['SUB:Total monthly payment', money(x.total)], ['Total interest over the loan', money(x.interest, 0)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.pi, x.pmi, x.tax, x.ins, x.hoa]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal and interest', 'PMI', 'Property tax', 'Insurance', 'HOA'], datasets: [{ data: data, backgroundColor: ['hsl(245, 75%, 60%)', 'hsl(0, 70%, 62%)', 'hsl(35, 90%, 55%)', 'hsl(150, 55%, 42%)', 'hsl(215, 15%, 70%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['price', 'downPct', 'rate', 'taxRate', 'insurance', 'hoa', 'closing', 'pmiRate'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeDown, pmt };
'''
