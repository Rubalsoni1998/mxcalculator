from calc_builder import money, num, select, pair
SLUG = 'w4-withholding-calculator'
FORM = (
 select('filingStatus', 'Filing Status (W-4 Step 1c)', [('single', 'Single or Married filing separately', True), ('mfj', 'Married filing jointly', False), ('hoh', 'Head of household', False)],
        'The box you check in Step 1(c) of Form W-4. It sets the standard deduction built into withholding.')
 + pair(select('payFreq', 'Pay Frequency', [('52', 'Weekly (52)', False), ('26', 'Biweekly (26)', True), ('24', 'Semimonthly (24)', False), ('12', 'Monthly (12)', False)], 'How often you are paid.'),
        select('step2', 'Step 2 Box Checked?', [('0', 'No', True), ('1', 'Yes (two jobs or spouse works)', False)], 'Check the Step 2(c) box on both jobs when two jobs have similar pay. It withholds at higher rates to cover the second income.'))
 + money('gross', 'Gross Pay per Paycheck', 2884.62, 'Pay before any deductions for one pay period.', 50)
 + pair(money('retire', '401(k) / 403(b) per Paycheck', 0, 'Pre-tax retirement contributions. They lower federal income tax wages but not Social Security or Medicare wages.', 10),
        money('benefits', 'Pre-tax Benefits per Paycheck', 0, 'Health, dental, vision, HSA or FSA through a cafeteria plan. They lower income tax, Social Security and Medicare wages.', 10))
 + pair(money('credits', 'Step 3: Credits (Yearly)', 0, 'Dependents and other credits claimed on Step 3. For 2026 this is $2,200 per child under 17 and $500 per other dependent.', 100),
        money('otherInc', 'Step 4(a): Other Income (Yearly)', 0, 'Income without withholding, such as interest or dividends. Do not include jobs.', 100))
 + pair(money('deductions', 'Step 4(b): Extra Deductions (Yearly)', 0, 'Deductions above the standard deduction: itemized deductions, qualified tips, qualified overtime, car loan interest, and the 65+ deduction. Leave $0 to use the standard deduction.', 100),
        money('extra', 'Step 4(c): Extra Withholding / Paycheck', 0, 'Extra dollars to withhold from every paycheck.', 5))
)
NOTE = 'Uses the IRS 2026 Publication 15-T automated percentage method for Forms W-4 from 2020 or later. State and local taxes are not included.'

BODY = '''<h2>About the W-4 Withholding Calculator</h2>
      <p>This W-4 withholding calculator shows how much <strong>federal income tax your employer should withhold from each paycheck</strong> in 2026 based on the entries on your Form W-4. It applies the same percentage method the IRS publishes in Publication 15-T for payroll systems, then adds Social Security and Medicare tax to estimate your take-home pay. It also projects your 2026 tax bill and tells you whether your current W-4 is on track for a <strong>refund or a balance due</strong>. Use it to fix a W-4 that withholds too much or too little. Updated November 27, 2026.</p>

      <h2>How Federal Withholding Is Calculated in 2026</h2>
      <p>Payroll systems follow IRS Publication 15-T, Worksheet 1A. The steps are:</p>
      <ol>
        <li><strong>Annualize pay.</strong> Taxable wages per paycheck (gross pay minus pre-tax 401(k) and benefits) are multiplied by the number of pay periods.</li>
        <li><strong>Adjust with your W-4.</strong> Add Step 4(a) other income, subtract Step 4(b) deductions, and subtract <strong>$12,900</strong> if you are married filing jointly or <strong>$8,600</strong> for any other status. If the Step 2 box is checked, nothing is subtracted.</li>
        <li><strong>Look up the tax.</strong> Find the row in the annual percentage table for your filing status and take the base amount plus the percentage of the excess.</li>
        <li><strong>Subtract credits.</strong> Take away the Step 3 total, then divide by the number of pay periods.</li>
        <li><strong>Add extra withholding.</strong> Add the Step 4(c) dollars to get the amount withheld per paycheck.</li>
      </ol>
      <p><code>Withholding per paycheck = (Tentative annual tax − Step 3 credits) ÷ pay periods + Step 4(c)</code></p>
      <div class="example">
        <p><strong>Example:</strong> A single employee earns $75,000 a year, paid biweekly ($2,884.62 gross), with no entries in Steps 2 to 4.</p>
        <p>Annual wages are $75,000. Subtracting $8,600 leaves $66,400. That falls in the $57,900 to $113,200 row: $5,800 + 22% × ($66,400 − $57,900) = $5,800 + $1,870 = $7,670. Divided by 26 pay periods, federal withholding is about <strong>$295 per paycheck</strong>.</p>
      </div>
      <div class="example">
        <p><strong>Example (married, one child):</strong> A married couple filing jointly, one spouse earning $90,000 a year paid semimonthly ($3,750 gross), with $2,200 entered in Step 3 for one child.</p>
        <p>$90,000 − $12,900 = $77,100. In the $44,100 to $120,100 row: $2,480 + 12% × ($77,100 − $44,100) = $2,480 + $3,960 = $6,440. After the $2,200 credit, $4,240 ÷ 24 = about <strong>$176.67 per paycheck</strong>.</p>
      </div>

      <h2>2026 Annual Percentage Method Tables (Standard Withholding)</h2>
      <p>These are the IRS rate schedules used when the Step 2 box is <em>not</em> checked. The amounts apply to your adjusted annual wage.</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Rate</th><th>Single / MFS: wage over</th><th>Married filing jointly: wage over</th><th>Head of household: wage over</th></tr></thead>
        <tbody>
          <tr><td>0%</td><td>$0</td><td>$0</td><td>$0</td></tr>
          <tr><td>10%</td><td>$7,500</td><td>$19,300</td><td>$15,550</td></tr>
          <tr><td>12%</td><td>$19,900</td><td>$44,100</td><td>$33,250</td></tr>
          <tr><td>22%</td><td>$57,900</td><td>$120,100</td><td>$83,000</td></tr>
          <tr><td>24%</td><td>$113,200</td><td>$230,700</td><td>$121,250</td></tr>
          <tr><td>32%</td><td>$209,275</td><td>$422,850</td><td>$217,300</td></tr>
          <tr><td>35%</td><td>$263,725</td><td>$531,750</td><td>$271,750</td></tr>
          <tr><td>37%</td><td>$648,100</td><td>$788,000</td><td>$656,150</td></tr>
        </tbody></table></div>
      <p>The 0% band is higher than the standard deduction because the form-based tables already build in part of it. Your actual tax is figured on your tax return using the regular brackets, so withholding is only an estimate of that bill.</p>

      <h2>2026 Form W-4: What Changed</h2>
      <ul>
        <li><strong>Standard deduction:</strong> $16,100 single or married filing separately, $32,200 married filing jointly, $24,150 head of household for 2026.</li>
        <li><strong>Step 3 credits:</strong> The child credit amount on the form is now $2,200 per qualifying child under 17.</li>
        <li><strong>Step 4(b) deductions worksheet:</strong> Expanded to a full page with lines for qualified tips (up to $25,000), qualified overtime (up to $12,500, or $25,000 if married filing jointly), qualified passenger vehicle loan interest (up to $10,000), the deduction for taxpayers 65 and older, and itemized deductions.</li>
        <li><strong>Exempt checkbox:</strong> A checkbox replaces writing "Exempt" below Step 4(c).</li>
        <li><strong>Step 4(b) left blank:</strong> Withholding uses the standard deduction.</li>
      </ul>

      <h2>Social Security and Medicare Tax (FICA)</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Item</th><th>2026 amount</th></tr></thead>
        <tbody>
          <tr><td>Social Security tax rate (employee)</td><td>6.2%</td></tr>
          <tr><td>Social Security wage base</td><td>$184,500</td></tr>
          <tr><td>Maximum Social Security tax per employee</td><td>$11,439</td></tr>
          <tr><td>Medicare tax rate (employee)</td><td>1.45% on all wages</td></tr>
          <tr><td>Additional Medicare Tax</td><td>0.9% on wages over $200,000</td></tr>
        </tbody></table></div>
      <p>FICA is not part of income tax withholding and is not changed by your W-4. Pre-tax health benefits reduce FICA wages, but 401(k) contributions do not.</p>

      <h2>How to Fix Over- or Under-Withholding</h2>
      <ul>
        <li><strong>Getting a big refund?</strong> You are lending the IRS money. Enter dependents in Step 3 or extra deductions in Step 4(b) to raise your paycheck.</li>
        <li><strong>Owing at tax time?</strong> Add dollars in Step 4(c) for each paycheck. Divide your expected balance by the paychecks left in the year.</li>
        <li><strong>Two jobs or a working spouse?</strong> Check the Step 2 box on both W-4s, or use the IRS Tax Withholding Estimator.</li>
        <li><strong>Side income?</strong> Add it in Step 4(a), or make quarterly estimated payments.</li>
      </ul>
      <p>Because year-to-date pay is not considered, changes made late in the year have fewer paychecks to work with. See your refund in detail with the <a href="tax-refund-estimator.html">federal tax refund estimator</a> and check your credits with the <a href="child-tax-credit-calculator.html">child tax credit calculator</a>.</p>'''

FAQS = [
 ('How much federal tax should be withheld from my paycheck in 2026?', 'It depends on your pay, filing status, pay frequency and W-4 entries. For a single employee earning $75,000 with a standard W-4, about $295 is withheld per biweekly paycheck. Enter your own numbers above for an exact estimate.'),
 ('How do I fill out a W-4 to get more money in my paycheck?', 'Enter dependents and credits in Step 3, enter extra deductions in Step 4(b) such as itemized deductions, qualified tips or qualified overtime, and avoid extra withholding in Step 4(c). Check the result so you do not end up owing at tax time.'),
 ('What does checking the Step 2 box do?', 'It tells your employer to use higher withholding rates and no built-in standard deduction. This is meant for people with two jobs or a working spouse, and it is the simplest way to avoid under-withholding.'),
 ('What is the difference between withholding and tax owed?', 'Withholding is the amount taken from each paycheck as a prepayment. Your tax owed is figured on your return. If you paid more than you owe you get a refund; if you paid less you owe the difference.'),
 ('Can I claim exempt from withholding?', 'Only if you had no federal income tax liability last year and expect none this year. The 2026 Form W-4 has a checkbox for this, and you must submit a new form every year.'),
 ('Does this calculator include state tax?', 'No. It only estimates federal income tax, Social Security and Medicare. State and local withholding rules vary and are not included in your net pay estimate.'),
 ('Why is my actual paycheck different from the estimate?', 'Employers may use the wage bracket method, round amounts, include other pre-tax or post-tax deductions, withhold state tax, or apply bonuses at a flat 22% supplemental rate. Use this as a close estimate and compare it with your pay stub.'),
 ('How often should I update my W-4?', 'Update it after marriage, divorce, a new child, a second job, a big raise, or any change in other income. The IRS also suggests checking your withholding at the start of each year.'),
]

SPEC = dict(
 meta_title='W-4 Withholding Calculator 2026 (Paycheck Tax)',
 desc='Estimate federal income tax withheld per paycheck from your 2026 Form W-4. Uses IRS Pub 15-T tables, includes FICA, take-home pay and refund or owed.',
 h1='W-4 Withholding Calculator', sub='Estimate 2026 federal tax withheld from each paycheck',
 banner='Enter your pay and the steps on your Form W-4 to see federal tax withheld per paycheck, your take-home pay, and whether you are headed for a refund or a balance due.',
 card_title='Paycheck & W-4 Details', placeholder='Enter paycheck details', chart_title='Where Your Paycheck Goes',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('tax-refund-estimator','Federal Tax Refund Estimator'),('tax-calculator','Federal Income Tax Calculator'),('tax-bracket-calculator','Tax Bracket Calculator'),('child-tax-credit-calculator','Child Tax Credit Calculator'),('salary-calculator','Salary Calculator'),('eitc-calculator','Earned Income Tax Credit (EITC) Calculator')],
 sources=[('IRS Publication 15-T (2026)','https://www.irs.gov/publications/p15t'),('IRS Form W-4','https://www.irs.gov/forms-pubs/about-form-w-4'),('IRS Tax Withholding Estimator','https://www.irs.gov/individuals/tax-withholding-estimator'),('SSA contribution and benefit base','https://www.ssa.gov/oact/cola/cbb.html')],
 disclaimer='Estimates for general information using IRS Publication 15-T (2026) and the 2026 standard deduction and tax brackets. Your employer may use a different method and your final tax is set on your return. This is not tax advice; consult a tax professional or the IRS Tax Withholding Estimator.',
 footer_tag='Tax Tool', home_label='W-4 Withholding Calculator', home_after='tax-refund-estimator',
 kw='w4 w-4 withholding paycheck federal tax form 2026 take home pay exempt step 2 step 3 step 4',
 hub='tax-calculators', hub_after='tax-refund-estimator',
)

JS = r'''// W-4 Withholding Calculator (US federal, 2026)
// Sources: IRS Publication 15-T (2026), Worksheet 1A and the Annual Percentage Method tables; SSA 2026 wage base; IRS Rev. Proc. 2025-32.
let state = { chart: null };

// [at least, base tax, rate, subtract-from] rows of the 2026 Pub 15-T annual percentage tables (automated payroll systems)
const STANDARD = {
  single: [[0,0,0],[7500,0,.10],[19900,1240,.12],[57900,5800,.22],[113200,17966,.24],[209275,41024,.32],[263725,58448,.35],[648100,192979.25,.37]],
  mfj:    [[0,0,0],[19300,0,.10],[44100,2480,.12],[120100,11600,.22],[230700,35932,.24],[422850,82048,.32],[531750,116896,.35],[788000,206583.5,.37]],
  hoh:    [[0,0,0],[15550,0,.10],[33250,1770,.12],[83000,7740,.22],[121250,16155,.24],[217300,39207,.32],[271750,56631,.35],[656150,191171,.37]]
};
const CHECKBOX = {
  single: [[0,0,0],[8050,0,.10],[14250,620,.12],[33250,2900,.22],[60900,8983,.24],[108938,20512,.32],[136163,29224,.35],[328350,96489.63,.37]],
  mfj:    [[0,0,0],[16100,0,.10],[28500,1240,.12],[66500,5800,.22],[121800,17966,.24],[217875,41024,.32],[272325,58448,.35],[400450,103291.75,.37]],
  hoh:    [[0,0,0],[12075,0,.10],[20925,885,.12],[45800,3870,.22],[64925,8077.5,.24],[112950,19603.5,.32],[140175,28315.5,.35],[332375,95585.5,.37]]
};
const W4_STD = { single: 8600, hoh: 8600, mfj: 12900 };          // Worksheet 1A line 1g
// Actual 2026 return: standard deduction and bracket tops (Rev. Proc. 2025-32)
const STD_DED = { single: 16100, mfj: 32200, hoh: 24150 };
const RATES = [.10, .12, .22, .24, .32, .35, .37];
const LIMITS = { single: [12400, 50400, 105700, 201775, 256225, 640600], mfj: [24800, 100800, 211400, 403550, 512450, 768700], hoh: [17700, 67450, 105700, 201750, 256200, 640600] };
const SS_RATE = 0.062, SS_BASE = 184500, MED_RATE = 0.0145, ADD_MED = 0.009, ADD_MED_THRESHOLD = 200000;

function lookup(table, wage) {
  let row = table[0];
  for (let i = 0; i < table.length; i++) if (wage >= table[i][0]) row = table[i];
  return row[1] + row[2] * (wage - row[0]);
}
function bracketTax(taxable, status) {
  const lim = LIMITS[status]; let tax = 0, prev = 0;
  for (let i = 0; i < lim.length; i++) { if (taxable > lim[i]) { tax += (lim[i] - prev) * RATES[i]; prev = lim[i]; } else { tax += (taxable - prev) * RATES[i]; return tax; } }
  return tax + (taxable - prev) * RATES[6];
}

// Pure calculation (no DOM) so it can be tested in Node.
function computeW4(o) {
  const taxableP = Math.max(0, o.gross - o.retire - o.benefits);
  const annualWages = taxableP * o.freq;
  const line1g = o.step2 ? 0 : W4_STD[o.status];
  const adjusted = Math.max(0, annualWages + o.otherInc - o.deductions - line1g);
  const tentative = lookup((o.step2 ? CHECKBOX : STANDARD)[o.status], adjusted);
  const afterCredits = Math.max(0, tentative - o.credits);
  const fedPer = afterCredits / o.freq + o.extra;

  const ficaP = Math.max(0, o.gross - o.benefits);
  const ficaAnnual = ficaP * o.freq;
  const ssPer = Math.min(ficaAnnual, SS_BASE) * SS_RATE / o.freq;
  const medPer = ficaP * MED_RATE + Math.max(0, ficaAnnual - ADD_MED_THRESHOLD) * ADD_MED / o.freq;
  const net = o.gross - o.retire - o.benefits - fedPer - ssPer - medPer;

  // projected 2026 tax return (one job, same pay all year)
  const taxableIncome = Math.max(0, annualWages + o.otherInc - STD_DED[o.status] - o.deductions);
  const liability = Math.max(0, bracketTax(taxableIncome, o.status) - o.credits);
  const withheldYear = fedPer * o.freq;
  return { taxableP, annualWages, line1g, adjusted, tentative, afterCredits, fedPer, ssPer, medPer, net, taxableIncome, liability, withheldYear, balance: withheldYear - liability };
}

if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) {
  if (!isFinite(v)) return '–';
  d = d === undefined ? 2 : d;
  return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v);
}
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function val(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }

function calculate() {
  const gross = parseFloat($('gross').value);
  if (!(gross > 0)) { showResults(false); return; }
  const o = { status: $('filingStatus').value, freq: parseInt($('payFreq').value, 10), step2: $('step2').value === '1', gross: gross,
    retire: val('retire'), benefits: val('benefits'), credits: val('credits'), otherInc: val('otherInc'), deductions: val('deductions'), extra: val('extra') };
  const r = computeW4(o);

  $('resultLabel').textContent = 'Federal Income Tax Withheld per Paycheck';
  $('resultValueDisplay').textContent = money(r.fedPer, 2);
  $('resultNote').textContent = 'Estimated take-home pay: ' + money(r.net, 2) + ' per paycheck (before state tax)';

  const warn = $('warnBox');
  if (r.balance < -50) { warn.style.display = 'block'; warn.textContent = 'You may owe about ' + money(-r.balance, 0) + ' at tax time. Add about ' + money(-r.balance / o.freq, 2) + ' per paycheck in Step 4(c) to break even.'; }
  else if (r.balance > 500) { warn.style.display = 'block'; warn.textContent = 'You may get a refund of about ' + money(r.balance, 0) + '. Entering credits in Step 3 or deductions in Step 4(b) could raise your paycheck.'; }
  else warn.style.display = 'none';

  const rows = [
    ['Gross pay per paycheck', money(o.gross)],
    ['Pre-tax 401(k) and benefits', '− ' + money(o.retire + o.benefits)],
    ['Annualized taxable wages', money(r.annualWages, 0)],
    ['W-4 adjustments (Steps 4a, 4b and built-in deduction)', money(r.adjusted - r.annualWages, 0)],
    ['Adjusted annual wage (Pub 15-T)', money(r.adjusted, 0)],
    ['Tentative annual withholding', money(r.tentative, 0)],
    ['Step 3 credits', '− ' + money(Math.min(o.credits, r.tentative), 0)],
    ['SUB:Federal income tax per paycheck', money(r.fedPer)],
    ['Social Security (6.2%)', money(r.ssPer)],
    ['Medicare (1.45%+)', money(r.medPer)],
    ['SUB:Take-home pay per paycheck', money(r.net)],
    ['Projected 2026 tax after credits', money(r.liability, 0)],
    ['Projected federal tax withheld for the year', money(r.withheldYear, 0)],
    ['SUB:' + (r.balance >= 0 ? 'Estimated refund' : 'Estimated balance due'), money(Math.abs(r.balance), 0)]
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>';
  }).join('');
  showResults(true);
  drawChart([Math.max(0, r.net), r.fedPer, r.ssPer, r.medPer, o.retire + o.benefits]);
}

function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d');
  if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, {
    type: 'doughnut',
    data: { labels: ['Take-home pay', 'Federal income tax', 'Social Security', 'Medicare', '401(k) and benefits'],
      datasets: [{ data: data, backgroundColor: ['hsl(150, 55%, 42%)', 'hsl(215, 70%, 40%)', 'hsl(35, 90%, 55%)', 'hsl(0, 70%, 62%)', 'hsl(215, 15%, 70%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%',
      plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw, 2); } } } } }
  });
}

function clearForm() {
  ['gross', 'retire', 'benefits', 'credits', 'otherInc', 'deductions', 'extra'].forEach(function (id) { $(id).value = ''; });
  showResults(false);
}
if (typeof module !== 'undefined') module.exports = { computeW4 };
'''
