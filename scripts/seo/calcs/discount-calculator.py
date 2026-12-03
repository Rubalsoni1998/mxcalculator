from calc_builder import money, num, select, pair
SLUG = 'discount-calculator'
FORM = (
 select('mode', 'What do you want to find?', [('sale', 'Sale price from a discount %', True), ('percent', 'Discount % from original and sale price', False)], 'Choose whether you know the discount percentage or the two prices.')
 + pair(money('price', 'Original Price', 80, 'The price before any discount.', 1), num('disc', 'Discount (%)', 25, 'The percentage taken off the original price.', 0, 100, 0.5))
 + pair(num('disc2', 'Extra Discount (%) (Optional)', 10, 'A second discount stacked on the reduced price, such as a coupon. It applies after the first discount, not added to it.', 0, 100, 0.5), num('taxRate', 'Sales Tax (%) (Optional)', 8, 'Tax charged on the discounted price.', 0, 30, 0.01))
 + pair(money('salePrice', 'Sale Price (for % mode)', 60, 'The price you pay after the discount. Used only when finding the discount percentage.', 1), num('qty', 'Quantity', 1, 'Number of items.', 1, 10000, 1))
)
NOTE = 'Two discounts multiply: 25% off then 10% off is 32.5% off in total, not 35%.'

BODY = '''<h2>About the Discount Calculator</h2>
      <p>This discount calculator finds the <strong>sale price, the amount you save and the final price with sales tax</strong> for any percent off. You can stack a second discount such as a coupon, and it shows the true combined discount. Switch modes to work backwards: enter the original and sale prices to find the discount percentage. It works for store sales, Black Friday deals, clearance markdowns and coupon codes.</p>

      <h2>Discount Formula</h2>
      <p><code>Savings = original price × discount ÷ 100</code><br><code>Sale price = original price − savings = original price × (1 − discount ÷ 100)</code></p>
      <p>To find the discount percent from two prices: <code>Discount % = (original − sale) ÷ original × 100</code>.</p>
      <p>For stacked discounts, multiply the remaining fractions: <code>Final price = original × (1 − d₁) × (1 − d₂)</code>. Add sales tax last: <code>Total = final price × (1 + tax rate)</code>.</p>
      <div class="example">
        <p><strong>Example:</strong> A jacket costs $80 and is 25 percent off, with an extra 10 percent coupon and 8 percent sales tax.</p>
        <p>25 percent off: $80 × 0.75 = <strong>$60.00</strong>. Extra 10 percent off: $60 × 0.90 = <strong>$54.00</strong>. Tax: $54 × 0.08 = $4.32, so you pay <strong>$58.32</strong>. You save $26 in total, a combined discount of <strong>32.5 percent</strong>.</p>
      </div>
      <div class="example">
        <p><strong>Example (find the percent):</strong> A $120 item is on sale for $84. The discount is (120 − 84) ÷ 120 = <strong>30 percent</strong>, saving $36.</p>
      </div>

      <h2>Common Discounts at a Glance</h2>
      <p>Sale price for common percent-off deals on a $100 item:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Discount</th><th>You save</th><th>You pay</th></tr></thead>
        <tbody>
          <tr><td>10% off</td><td>$10.00</td><td>$90.00</td></tr>
          <tr><td>20% off</td><td>$20.00</td><td>$80.00</td></tr>
          <tr><td>25% off</td><td>$25.00</td><td>$75.00</td></tr>
          <tr><td>30% off</td><td>$30.00</td><td>$70.00</td></tr>
          <tr><td>40% off</td><td>$40.00</td><td>$60.00</td></tr>
          <tr><td>50% off</td><td>$50.00</td><td>$50.00</td></tr>
          <tr><td>70% off</td><td>$70.00</td><td>$30.00</td></tr>
        </tbody></table></div>

      <h2>Why Stacked Discounts Are Less Than You Expect</h2>
      <p>A second percentage applies to the already reduced price, so two discounts never add up. 20 percent off plus 20 percent off is 36 percent off, not 40 percent. Likewise, 50 percent off plus an extra 20 percent off is 60 percent off. Check whether a coupon applies before or after the sale price, since some stores apply it only to the original price.</p>

      <h2>Tips for Getting a Real Deal</h2>
      <ul>
        <li><strong>Compare the final price,</strong> not the percentage. A 40 percent discount on an inflated price may be worse than 20 percent off a fair one.</li>
        <li><strong>Remember sales tax.</strong> Tax is calculated on the discounted price in most US states. See rates with the <a href="sales-tax-calculator.html">sales tax calculator</a>.</li>
        <li><strong>Check price history.</strong> Use a price tracker to confirm the "original" price was real.</li>
        <li><strong>Use percentage tools.</strong> For other percentage problems try the <a href="percent-calculator.html">percent calculator</a> or the <a href="percent-change-calculator.html">percent change calculator</a>.</li>
      </ul>'''

FAQS = [
 ('How do I calculate a discount?', 'Multiply the original price by the discount percentage to get the savings, then subtract it from the original price. For 25 percent off $80, savings are $20 and the sale price is $60.'),
 ('How do I find the percent off from two prices?', 'Subtract the sale price from the original price, divide by the original price and multiply by 100. For $120 reduced to $84, that is 30 percent off.'),
 ('Do two discounts add together?', 'No. The second discount applies to the already reduced price, so 25 percent off followed by 10 percent off equals 32.5 percent off in total.'),
 ('Is sales tax charged before or after the discount?', 'In most US states, tax is charged on the discounted price. Manufacturer coupons can be treated differently, so check your state rules.'),
 ('How do I calculate 20 percent off?', 'Multiply the price by 0.80 to get the sale price, or multiply by 0.20 to get the amount you save. For a $50 item, the sale price is $40.'),
 ('What is the discount rate?', 'The discount rate is the percentage by which a price is reduced, found as (original − sale) ÷ original.'),
]

SPEC = dict(
 meta_title='Discount Calculator: Sale Price & Percent Off',
 desc='Find the sale price, savings and final cost with tax for any percent off. Stack coupons, or find the discount percentage from two prices. Free, with formula.',
 h1='Discount Calculator', sub='Calculate sale price, savings and percent off',
 banner='Enter a price and a discount percentage to see your sale price, how much you save and the final cost with tax and a second coupon.',
 card_title='Discount Details', placeholder='Enter price and discount', chart_title='Where Your Money Goes',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('percent-calculator','Percent Calculator'),('percent-change-calculator','Percent Change Calculator'),('sales-tax-calculator','Sales Tax Calculator'),('percent-off-calculator','Percent Off Calculator'),('fraction-calculator','Fraction Calculator'),('finance-calculator','Finance Calculator')],
 sources=[('FTC: Sale and discount advertising','https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business'),('USA.gov: Shopping tips','https://www.usa.gov/shopping')],
 disclaimer='Results are estimates based on the figures you enter and are for general information only. Store discount rules, tax treatment of coupons and rounding vary by retailer and state.',
 footer_tag='Everyday Math Tool', home_label='Discount Calculator', home_after='sales-tax-calculator',
 kw='discount calculator percent off sale price coupon markdown savings stacked discount',
 hub='tax-calculators', hub_after='sales-tax-calculator',
)

JS = r'''// Discount Calculator
let state = { chart: null };
function computeDiscount(o) {
  if (o.mode === 'percent') {
    const savings = o.price - o.salePrice;
    return { pct: o.price > 0 ? savings / o.price * 100 : 0, first: o.salePrice, final: o.salePrice, savings: savings, tax: 0, total: o.salePrice, combined: o.price > 0 ? savings / o.price * 100 : 0, qty: 1 };
  }
  const first = o.price * (1 - o.disc / 100), final = first * (1 - o.disc2 / 100), tax = final * o.taxRate / 100;
  return { first: first, final: final, tax: tax, total: (final + tax) * o.qty, savings: (o.price - final) * o.qty, combined: o.price > 0 ? (1 - final / o.price) * 100 : 0, qty: o.qty };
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
  const o = { mode: $('mode').value, price: num('price'), disc: Math.min(100, num('disc')), disc2: Math.min(100, num('disc2')), taxRate: num('taxRate'), salePrice: num('salePrice'), qty: Math.max(1, num('qty') || 1) };
  if (!(o.price > 0) || (o.mode === 'percent' && o.salePrice > o.price)) { showResults(false); return; }
  const x = computeDiscount(o);
  $('warnBox').style.display = 'none';
  if (o.mode === 'percent') {
    $('resultLabel').textContent = 'Discount Percentage'; $('resultValueDisplay').textContent = x.pct.toFixed(2) + '%';
    $('resultNote').textContent = 'You save ' + money(x.savings) + ' off ' + money(o.price);
    $('breakdownTableBody').innerHTML = [['Original price', money(o.price)], ['Sale price', money(o.salePrice)], ['SUB:You save', money(x.savings)], ['SUB:Discount', x.pct.toFixed(2) + '%']].map(row).join('');
    showResults(true); drawChart([o.salePrice, x.savings]); return;
  }
  $('resultLabel').textContent = o.qty > 1 ? 'Total Price (' + o.qty + ' items)' : 'Final Price';
  $('resultValueDisplay').textContent = money(x.total);
  $('resultNote').textContent = 'You save ' + money(x.savings) + ' (' + x.combined.toFixed(1) + '% combined discount)';
  const rows = [['Original price', money(o.price)], ['After ' + o.disc + '% off', money(x.first)]];
  if (o.disc2 > 0) rows.push(['After extra ' + o.disc2 + '% off', money(x.final)]);
  rows.push(['Sales tax (' + o.taxRate + '%)', money(x.tax)], ['SUB:Total you pay', money(x.total)], ['SUB:Total saved', money(x.savings)], ['Combined discount', x.combined.toFixed(2) + '%']);
  $('breakdownTableBody').innerHTML = rows.map(row).join('');
  showResults(true);
  drawChart([x.final * x.qty, x.tax * x.qty, x.savings]);
}
function row(q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const labels = data.length === 2 ? ['You pay', 'You save'] : ['Price after discount', 'Sales tax', 'You save'];
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: labels, datasets: [{ data: data, backgroundColor: ['hsl(245, 75%, 60%)', 'hsl(35, 90%, 55%)', 'hsl(150, 55%, 42%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['price', 'disc', 'disc2', 'taxRate', 'salePrice'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeDiscount };
'''
