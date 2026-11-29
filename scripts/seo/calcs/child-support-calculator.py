from calc_builder import money, num, select, pair
FORM = (
 select('method', 'Calculation Method', [('shares', 'Income shares (most states)', True), ('pct', 'Percentage of payer income (Texas guidelines)', False)],
        'Most states use income shares, where both parents income is combined. Texas applies a percentage to the paying parent net resources only.')
 + pair(money('incomeA', 'Paying Parent Net Income (Monthly)', 5000, 'Monthly income after taxes and mandatory deductions. In Texas this is called net resources.', 100),
        money('incomeB', 'Other Parent Net Income (Monthly)', 3500, 'Monthly net income of the parent the child lives with most. Used by the income shares method.', 100))
 + pair(num('children', 'Number of Children', 1, 'Children covered by the order.', 1, 6, 1),
        num('overnights', 'Overnights with Paying Parent (Yearly)', 52, 'Nights per year the children spend with the paying parent. At 92 or more (25%), shared-parenting credit is applied in the income shares method.', 0, 365, 1))
 + pair(money('childcare', 'Child Care (Monthly)', 0, 'Work-related child care cost, split in proportion to income.', 25),
        money('insurance', 'Child Health Insurance (Monthly)', 0, 'The part of the health insurance premium that covers the children, split in proportion to income.', 25))
)
NOTE = 'A simplified estimate. Income shares uses average percentages of combined net income, not any one state schedule. Texas uses 20%, 25%, 30%, 35% and 40% of net resources up to $11,700 a month. Your state worksheet and court decide the real amount.'
BODY = '''<h2>About the Child Support Calculator</h2>
      <p>This child support calculator estimates a monthly payment from both parents' net incomes, the number of children, shared parenting time, child care and health insurance. Child support is set by each state, and there is <strong>no single federal formula</strong>. States use one of three models: <strong>income shares</strong> (most states), <strong>percentage of income</strong> (for example Texas, Wisconsin and Nevada) or the <strong>Melson formula</strong> (Delaware, Hawaii and Montana). Choose a method above to see an estimate, then confirm it on your state's official calculator. Updated November 27, 2026.</p>

      <h2>How Child Support Is Calculated</h2>
      <h3>Income shares model</h3>
      <p>The state assumes children should receive the share of income they would have had if the parents lived together. Steps:</p>
      <ol>
        <li>Add both parents' net monthly incomes to get the combined income.</li>
        <li>Find the basic support obligation for that income and number of children (this tool uses a simplified percentage: 20% of combined income for one child, 30% for two, 36% for three, 40% for four, 43% for five and 45% for six).</li>
        <li>Add child care and the children's health insurance to get the total obligation.</li>
        <li>Split it between the parents in proportion to income. The paying parent's share is their percentage of combined income.</li>
        <li>If the children spend 92 or more overnights a year with the paying parent, a shared-parenting credit is applied: each parent's share of a 1.5 times larger basic amount is offset against the other.</li>
      </ol>
      <p><code>Payer share = Total obligation × Payer income ÷ Combined income</code></p>
      <h3>Percentage of income model (Texas)</h3>
      <p>Only the paying parent's net resources count. Support is a set percentage of net monthly resources up to the cap, which has been <strong>$11,700 a month since September 1, 2025</strong> (it was $9,200 before).</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Children</th><th>Texas % of net resources</th><th>Maximum at $11,700 cap</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>20%</td><td>$2,340 a month</td></tr>
          <tr><td>2</td><td>25%</td><td>$2,925 a month</td></tr>
          <tr><td>3</td><td>30%</td><td>$3,510 a month</td></tr>
          <tr><td>4</td><td>35%</td><td>$4,095 a month</td></tr>
          <tr><td>5 or more</td><td>40%</td><td>$4,680 a month</td></tr>
        </tbody></table></div>
      <p>Above the cap, a court may order more support if the children's proven needs justify it. Lower percentages apply when net resources are under $1,000 a month, and this simplified tool does not model that.</p>

      <div class="example">
        <p><strong>Example (income shares):</strong> The paying parent has $5,000 net a month and the other parent $3,500, with one child, $400 child care and no shared custody.</p>
        <p>Combined income is $8,500. Basic obligation is 20% × $8,500 = $1,700. Adding child care gives $2,100. The payer's share is $5,000 ÷ $8,500 = 58.8%, so support is about <strong>$1,235 a month</strong>.</p>
      </div>
      <div class="example">
        <p><strong>Example (Texas):</strong> Net resources of $5,000 a month and two children.</p>
        <p>25% × $5,000 = <strong>$1,250 a month</strong>.</p>
      </div>

      <h2>What Counts as Income</h2>
      <ul>
        <li>Wages, salary, bonuses, commissions and overtime.</li>
        <li>Self-employment and business income after expenses.</li>
        <li>Interest, dividends, rental income, unemployment and disability benefits, and often Social Security benefits.</li>
        <li>Courts can assign income to a parent who is voluntarily unemployed or underemployed.</li>
      </ul>

      <h2>What Can Change the Amount</h2>
      <ul>
        <li><strong>Parenting time:</strong> More overnights with the paying parent usually lowers support.</li>
        <li><strong>Extra costs:</strong> Child care, health insurance, uninsured medical costs, tuition and special needs.</li>
        <li><strong>Other children:</strong> Support already paid for other children can be deducted in many states.</li>
        <li><strong>Age limits:</strong> Support usually lasts until 18 or high school graduation, and up to 21 in some states.</li>
        <li><strong>Modification:</strong> Orders can be changed after a material change in income or custody.</li>
      </ul>
      <p>Compare take-home pay with the <a href="salary-calculator.html">salary calculator</a> and the <a href="w4-withholding-calculator.html">W-4 withholding calculator</a>.</p>'''
FAQS = [
 ('How is child support calculated?', 'Each state has its own guidelines. Most use income shares, which combine both parents incomes and divide the cost of raising the children in proportion to income. Texas and a few other states use a percentage of the paying parent income.'),
 ('How much is child support for one child in Texas?', 'Texas guideline support for one child is 20% of the paying parent monthly net resources, up to a maximum of $2,340 a month at the $11,700 cap that took effect on September 1, 2025.'),
 ('Does shared custody lower child support?', 'Usually yes. Most states reduce support once the paying parent has a set number of overnights, often around 20% to 35% of the year. This tool applies a shared-parenting credit at 92 or more overnights.'),
 ('Is child support based on gross or net income?', 'It depends on the state. Many states start from gross income and then apply a schedule, while Texas uses net resources. This tool asks for net income because it is the simpler number for most people to find.'),
 ('Is child support taxable or deductible?', 'No. Under federal law child support is not taxable income to the parent who receives it and is not deductible for the parent who pays it.'),
 ('Can child support be changed?', 'Yes. Either parent can ask a court to modify an order after a significant change, such as job loss, a large raise, a change in custody or a change in the children needs. Texas also allows a review after three years if the amount would change by 20% or $100.'),
 ('At what age does child support end?', 'In most states support ends at 18, or at high school graduation up to age 19. Some states extend it to 21, and support can continue for a child with a disability.'),
 ('How accurate is this child support calculator?', 'It is an estimate. Income shares uses simplified percentages rather than a state schedule, and it does not model every deduction or deviation. Use your state official child support calculator or a family law attorney for a binding figure.'),
]
SPEC = dict(
 meta_title='Child Support Calculator 2026 (Estimate by Income)',
 desc='Estimate monthly child support with income shares or the Texas percentage guidelines. Add child care, insurance and parenting time. Free 2026 estimator.',
 h1='Child Support Calculator', sub='Estimate monthly child support from both parents incomes',
 banner='Enter each parent net income, the number of children and parenting time to estimate a monthly child support payment.',
 card_title='Parents & Children', placeholder='Enter income details', chart_title='Who Covers the Cost',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('salary-calculator','Salary Calculator'),('w4-withholding-calculator','W-4 Withholding Calculator'),('tax-calculator','Federal Income Tax Calculator'),('child-tax-credit-calculator','Child Tax Credit Calculator'),('net-worth-calculator','Net Worth Calculator'),('eitc-calculator','Earned Income Tax Credit (EITC) Calculator')],
 sources=[('Texas Office of the Attorney General: Child Support','https://www.texasattorneygeneral.gov/child-support'),('Texas Family Code Chapter 154','https://statutes.capitol.texas.gov/Docs/FA/htm/FA.154.htm'),('Texas Register: 2025 net resources cap notice','https://www.sos.state.tx.us/texreg/archive/August292025/In%20Addition/In%20Addition.html'),('HHS Office of Child Support Services','https://www.acf.hhs.gov/css')],
 disclaimer='Estimate for general information only. Child support is set by state law and the court, and your result may differ. This is not legal advice; use your state official calculator or consult a family law attorney.',
 footer_tag='Family Tool', home_label='Child Support Calculator', home_after='salary-calculator',
 kw='child support payment estimate income shares texas guidelines custody parenting time alimony', hub='loans-and-investing-calculators', hub_after='salary-calculator',
)
JS = r'''// Child Support Calculator (US estimate: income shares or Texas percentage guidelines)
// Sources: Texas Family Code ch. 154 (cap $11,700/month from Sept 1, 2025); income shares percentages are a simplified approximation.
let state = { chart: null };
const TX_PCT = [0, .20, .25, .30, .35, .40, .40];
const TX_CAP = 11700;
const BASIC = [0, .20, .30, .36, .40, .43, .45];     // simplified share of combined net income
const SHARED_MULT = 1.5, SHARED_MIN_NIGHTS = 92;

function computeSupport(o) {
  const n = Math.min(6, Math.max(1, o.children));
  if (o.method === 'pct') {
    const base = Math.min(o.incomeA, TX_CAP);
    const pay = base * TX_PCT[n];
    return { pay: pay, total: pay, shareA: 1, combined: o.incomeA, basic: pay, capped: o.incomeA > TX_CAP, base: base, pct: TX_PCT[n], credit: 0 };
  }
  const combined = o.incomeA + o.incomeB;
  const shareA = combined > 0 ? o.incomeA / combined : 0;
  const basic = combined * BASIC[n];
  const total = basic + o.childcare + o.insurance;
  let pay = total * shareA, credit = 0;
  if (o.overnights >= SHARED_MIN_NIGHTS) {
    const t = o.overnights / 365;
    const extras = o.childcare + o.insurance;
    const aOwes = (basic * SHARED_MULT * shareA) * (1 - t);
    const bOwes = (basic * SHARED_MULT * (1 - shareA)) * t;
    const shared = aOwes - bOwes;
    pay = shared + extras * shareA;
    credit = (total * shareA) - pay;
  }
  return { pay: Math.max(0, pay), total: total, shareA: shareA, combined: combined, basic: basic, capped: false, credit: credit, pct: BASIC[n] };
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

function calculate() {
  const method = $('method').value;
  const incomeA = parseFloat($('incomeA').value);
  if (!(incomeA > 0)) { showResults(false); return; }
  const o = { method: method, incomeA: incomeA, incomeB: val('incomeB'), children: parseInt($('children').value, 10) || 1, overnights: Math.min(365, val('overnights')), childcare: val('childcare'), insurance: val('insurance') };
  const r = computeSupport(o);
  $('resultLabel').textContent = 'Estimated Monthly Child Support';
  $('resultValueDisplay').textContent = money(r.pay, 0);
  $('resultNote').textContent = money(r.pay * 12, 0) + ' per year' + (r.pay > 0 ? ' · ' + (r.pay / incomeA * 100).toFixed(1) + '% of the payer net income' : '');
  const warn = $('warnBox');
  if (method === 'pct' && r.capped) { warn.style.display = 'block'; warn.textContent = 'Net resources above $11,700 a month are outside the guideline cap. A court may order more if the children proven needs justify it.'; }
  else if (method === 'shares' && o.overnights >= SHARED_MIN_NIGHTS) { warn.style.display = 'block'; warn.textContent = 'Shared parenting credit applied (' + o.overnights + ' overnights, ' + (o.overnights / 365 * 100).toFixed(0) + '% of the year). It lowered support by about ' + money(r.credit, 0) + ' a month.'; }
  else warn.style.display = 'none';
  const rows = method === 'pct' ? [
    ['Net resources used (cap $11,700)', money(r.base, 0)], ['Texas percentage for ' + o.children + (o.children === 1 ? ' child' : ' children'), (r.pct * 100) + '%'],
    ['SUB:Monthly child support', money(r.pay, 0)], ['Yearly total', money(r.pay * 12, 0)]
  ] : [
    ['Combined net income', money(r.combined, 0)], ['Basic obligation (' + (r.pct * 100) + '% of combined)', money(r.basic, 0)],
    ['Child care and health insurance', money(o.childcare + o.insurance, 0)], ['Total obligation', money(r.total, 0)],
    ['Paying parent share of income', (r.shareA * 100).toFixed(1) + '%'], ['Shared parenting credit', r.credit > 0 ? '− ' + money(r.credit, 0) : '$0'],
    ['SUB:Monthly child support', money(r.pay, 0)], ['Yearly total', money(r.pay * 12, 0)]
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  const other = method === 'pct' ? 0 : Math.max(0, r.total - r.pay);
  drawChart(r.pay, other);
}
function drawChart(pay, other) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(pay, other); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut',
    data: { labels: ['Paid by paying parent', 'Covered by other parent'], datasets: [{ data: [pay, other], backgroundColor: ['hsl(215, 70%, 40%)', 'hsl(150, 55%, 42%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw, 0); } } } } } });
}
function clearForm() { ['incomeA', 'incomeB', 'overnights', 'childcare', 'insurance'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeSupport };
'''
