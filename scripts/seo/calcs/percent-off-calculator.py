from calc_builder import money, num, select, pair
SLUG = 'percent-off-calculator'
FORM = (
 select('mode', 'What do you want to find?', [('sale', 'Price after X% off', True), ('original', 'Original price before X% off', False), ('percent', 'Percent off between two prices', False)], 'Pick the unknown value. Fill in the other fields.')
 + pair(money('price', 'Original Price', 129.99, 'The regular price. Used for modes 1 and 3.', 0.01), num('pct', 'Percent Off (%)', 35, 'The discount percentage. Used for modes 1 and 2.', 0, 100, 0.1))
 + money('sale', 'Sale Price', 60, 'The price after the discount. Used for modes 2 and 3.', 0.01)
)
NOTE = 'Price after X% off = original × (1 − X ÷ 100). Original = sale price ÷ (1 − X ÷ 100).'

BODY = '''<h2>About the Percent Off Calculator</h2>
      <p>This percent off calculator solves the three questions shoppers ask most: <strong>what is the price after X percent off</strong>, <strong>what was the original price</strong> before a discount, and <strong>what percent off is a sale</strong> compared with the regular price. Enter any two values and get the third, plus the dollar amount you save. For stacked coupons and sales tax, use the <a href="discount-calculator.html">discount calculator</a>.</p>

      <h2>Percent Off Formulas</h2>
      <p><code>Sale price = original × (1 − percent off ÷ 100)</code><br><code>Savings = original × percent off ÷ 100</code><br><code>Original price = sale price ÷ (1 − percent off ÷ 100)</code><br><code>Percent off = (original − sale) ÷ original × 100</code></p>
      <div class="example">
        <p><strong>Example 1 (sale price):</strong> A $129.99 item is 35 percent off. Sale price = 129.99 × 0.65 = <strong>$84.49</strong>. You save <strong>$45.50</strong>.</p>
      </div>
      <div class="example">
        <p><strong>Example 2 (original price):</strong> You paid $60 for an item marked 25 percent off. Original = 60 ÷ 0.75 = <strong>$80.00</strong>, so you saved $20.</p>
      </div>
      <div class="example">
        <p><strong>Example 3 (percent off):</strong> A $50 item is now $35. Percent off = (50 − 35) ÷ 50 × 100 = <strong>30 percent</strong>.</p>
      </div>

      <h2>Quick Mental Math for Percent Off</h2>
      <ul>
        <li><strong>10% off:</strong> move the decimal one place left and subtract. $45 becomes $40.50.</li>
        <li><strong>20% off:</strong> find 10 percent and double it.</li>
        <li><strong>25% off:</strong> take off a quarter. Divide by 4 and subtract.</li>
        <li><strong>50% off:</strong> cut the price in half.</li>
        <li><strong>Multiply by the complement:</strong> for 35 percent off, multiply by 0.65.</li>
      </ul>

      <h2>Percent Off Reference Table</h2>
      <p>Multiplier to apply to the original price:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Percent off</th><th>Multiply price by</th><th>Percent off</th><th>Multiply price by</th></tr></thead>
        <tbody>
          <tr><td>5%</td><td>0.95</td><td>35%</td><td>0.65</td></tr>
          <tr><td>10%</td><td>0.90</td><td>40%</td><td>0.60</td></tr>
          <tr><td>15%</td><td>0.85</td><td>50%</td><td>0.50</td></tr>
          <tr><td>20%</td><td>0.80</td><td>60%</td><td>0.40</td></tr>
          <tr><td>25%</td><td>0.75</td><td>75%</td><td>0.25</td></tr>
          <tr><td>30%</td><td>0.70</td><td>90%</td><td>0.10</td></tr>
        </tbody></table></div>

      <h2>Common Mistakes</h2>
      <ul>
        <li><strong>Adding stacked discounts.</strong> 20 percent off plus 10 percent off is 28 percent, not 30.</li>
        <li><strong>Reversing a discount incorrectly.</strong> Adding 25 percent back to a price that was cut 25 percent does not restore the original. Divide by 0.75 instead.</li>
        <li><strong>Forgetting tax.</strong> The shelf price excludes sales tax. Estimate it with the <a href="sales-tax-calculator.html">sales tax calculator</a>.</li>
      </ul>
      <p>For other percentage problems, try the <a href="percent-calculator.html">percent calculator</a> or the <a href="percent-change-calculator.html">percent change calculator</a>.</p>'''

FAQS = [
 ('How do I calculate percent off?', 'Multiply the original price by the percent off as a decimal to find the savings, then subtract it from the price. For 35 percent off $129.99, the savings are $45.50 and the sale price is $84.49.'),
 ('How do I find the original price from the sale price?', 'Divide the sale price by 1 minus the discount as a decimal. If $60 is 25 percent off, the original price is 60 ÷ 0.75 = $80.'),
 ('How do I find the percent off between two prices?', 'Subtract the new price from the old price, divide by the old price and multiply by 100. From $50 to $35 is 30 percent off.'),
 ('What is 20 percent off $75?', 'Twenty percent of $75 is $15, so the sale price is $60.'),
 ('Why is 50 percent off then 20 percent off not 70 percent off?', 'The second discount applies to the reduced price. 50 percent off leaves 0.50 of the price, and 20 percent off leaves 0.80 of that, so you pay 0.40 of the original, a 60 percent discount.'),
 ('Is percent off the same as percent discount?', 'Yes. Percent off, percent discount and markdown percentage all mean the share of the original price that is removed.'),
]

SPEC = dict(
 meta_title='Percent Off Calculator: Sale Price & Original Price',
 desc='Find the price after X percent off, the original price before a discount, or the percent off between two prices. Free calculator with formulas.',
 h1='Percent Off Calculator', sub='Price after discount, original price or percent off',
 banner='Choose what you want to find, enter the other values and see the result with the dollar amount you save.',
 card_title='Percent Off Details', placeholder='Enter your prices', chart_title='You Pay vs. You Save',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('discount-calculator','Discount Calculator'),('percent-calculator','Percent Calculator'),('percent-change-calculator','Percent Change Calculator'),('sales-tax-calculator','Sales Tax Calculator'),('fraction-calculator','Fraction Calculator'),('scientific-calculator','Scientific Calculator')],
 sources=[('USA.gov: Shopping and sales','https://www.usa.gov/shopping'),('FTC: Advertising and marketing','https://www.ftc.gov/business-guidance/advertising-marketing')],
 disclaimer='Results are estimates based on the figures you enter and are for general information only. Store rounding, coupon rules and sales tax vary.',
 footer_tag='Everyday Math Tool', home_label='Percent Off Calculator', home_after='discount-calculator',
 kw='percent off calculator percentage off sale price original price discount percent markdown',
 hub='tax-calculators', hub_after='sales-tax-calculator',
)

JS = r'''// Percent Off Calculator
let state = { chart: null };
function computePercentOff(o) {
  if (o.mode === 'sale') { const sale = o.price * (1 - o.pct / 100); return { original: o.price, sale: sale, pct: o.pct, savings: o.price - sale }; }
  if (o.mode === 'original') { const orig = o.pct >= 100 ? NaN : o.sale / (1 - o.pct / 100); return { original: orig, sale: o.sale, pct: o.pct, savings: orig - o.sale }; }
  return { original: o.price, sale: o.sale, pct: o.price > 0 ? (o.price - o.sale) / o.price * 100 : 0, savings: o.price - o.sale };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    $('mode').addEventListener('change', function () { calculate(); });
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) { if (!isFinite(v)) return '–'; d = d === undefined ? 2 : d; return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function num(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }
function calculate() {
  const o = { mode: $('mode').value, price: num('price'), pct: Math.min(100, num('pct')), sale: num('sale') };
  const need = o.mode === 'sale' ? o.price > 0 : o.mode === 'original' ? o.sale > 0 && o.pct < 100 : o.price > 0 && o.sale <= o.price;
  if (!need) { showResults(false); return; }
  const x = computePercentOff(o);
  $('warnBox').style.display = 'none';
  if (o.mode === 'sale') { $('resultLabel').textContent = 'Price After ' + o.pct + '% Off'; $('resultValueDisplay').textContent = money(x.sale); }
  else if (o.mode === 'original') { $('resultLabel').textContent = 'Original Price'; $('resultValueDisplay').textContent = money(x.original); }
  else { $('resultLabel').textContent = 'Percent Off'; $('resultValueDisplay').textContent = x.pct.toFixed(2) + '%'; }
  $('resultNote').textContent = 'You save ' + money(x.savings);
  const rows = [['Original price', money(x.original)], ['Percent off', (+x.pct.toFixed(2)) + '%'], ['SUB:Sale price', money(x.sale)], ['SUB:You save', money(x.savings)], ['Price multiplier', (x.sale / x.original).toFixed(4)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.sale, Math.max(0, x.savings)]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['You pay', 'You save'], datasets: [{ data: data, backgroundColor: ['hsl(245, 75%, 60%)', 'hsl(150, 55%, 42%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['price', 'pct', 'sale'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computePercentOff };
'''
