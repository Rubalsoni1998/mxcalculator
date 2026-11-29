from calc_builder import money, num, select, pair
FORM = (
 pair(num('usage', 'Monthly Electricity Use (kWh)', 1076, 'Find it on your bill. The EIA 2026 US average is about 1,076 kWh a month.', 100, 5000, 10),
      num('rate', 'Electricity Rate (¢ per kWh)', 18.3, 'Your utility price per kWh. The EIA expects a 2026 US residential average of about 18.3 cents.', 5, 60, 0.1))
 + pair(num('size', 'Solar System Size (kW)', 8, 'System size in kilowatts. Roughly 400 watts per panel, so 8 kW is about 20 panels.', 1, 30, 0.5),
        num('ppw', 'Installed Cost ($ per watt)', 2.57, 'EnergySage reported a median quote of $2.57 per watt in the first half of 2026, before incentives.', 1, 6, 0.05))
 + select('sun', 'Sun Exposure', [('1100', 'Lower (cloudier regions): about 1,100 kWh per kW a year', False), ('1350', 'Average (Midwest, Mid-Atlantic, Southeast): about 1,350', True), ('1500', 'High (California, Texas, Florida): about 1,500', False), ('1700', 'Very high (Arizona, Nevada, New Mexico): about 1,700', False)], 'Typical yearly output per kilowatt of panels on a good roof. Use NREL PVWatts for your address.')
 + pair(money('incentive', 'State or Local Incentives ($)', 0, 'Rebates or state tax credits that lower your cost. The federal 30% credit for purchased systems ended on December 31, 2025.', 500),
        num('fedpct', 'Federal Credit (%)', 0, 'Leave at 0 for a system you buy in 2026. Enter a percent only if you know you qualify, for example from a 2025 installation.', 0, 30, 1))
 + pair(num('esc', 'Yearly Electricity Price Rise (%)', 3, 'How fast you expect your utility rates to grow. EIA data show residential prices rising several percent a year recently.', 0, 10, 0.5),
        select('credit', 'How Your Utility Credits Solar', [('1', 'Full retail rate (net metering)', True), ('0.75', 'About 75% of retail value', False), ('0.5', 'About 50% of retail value', False)], 'Some states pay less than the retail rate for power you send to the grid, which lowers the value of each kWh.'))
)
NOTE = 'Estimate for a purchased system with 0.5% yearly panel degradation. Savings are capped at your electricity use. Taxes, financing interest, battery storage and inverter replacement are not included. Use NREL PVWatts and installer quotes for your address.'
BODY = '''<h2>About the Solar Panel Savings Calculator</h2>
      <p>This solar panel savings calculator estimates how much a home solar system could save you on electricity, how long it takes to <strong>pay for itself</strong> and your <strong>25-year net savings</strong>. Enter your usage, utility rate, system size and cost per watt. It uses 2026 numbers: a median installed price of about <strong>$2.57 per watt</strong> and an average US residential electricity price near <strong>18.3 cents per kWh</strong>. Because the federal residential solar tax credit has ended, the calculator starts with a 0% federal credit. Updated November 27, 2026.</p>

      <h2>Is There a Federal Solar Tax Credit in 2026?</h2>
      <p>For homeowners who buy a system with cash or a loan, <strong>no</strong>. The 30% Residential Clean Energy Credit (Section 25D) ended for expenditures made after December 31, 2025 under the One Big Beautiful Bill Act. A system you own and place in service in 2026 receives no federal residential credit, and no phase-down applies.</p>
      <ul>
        <li><strong>Installed in 2025:</strong> if your system was placed in service by December 31, 2025, you can claim 30% on your 2025 return with IRS Form 5695, and unused credit carries forward.</li>
        <li><strong>Leases and PPAs:</strong> the company that owns the system may still claim the commercial Section 48E credit, which can lower your payment, subject to the law's deadlines.</li>
        <li><strong>State and local incentives:</strong> rebates, state tax credits, property tax exemptions and net metering vary by location. Enter them in the incentives field.</li>
      </ul>

      <h2>How the Calculation Works</h2>
      <ol>
        <li><strong>Annual production</strong> = system size (kW) × yearly output per kW for your sun exposure.</li>
        <li><strong>Year-1 savings</strong> = the smaller of production and your yearly use, × your rate × the utility credit share.</li>
        <li><strong>Later years:</strong> your rate rises by the yearly increase and output falls by 0.5% a year from panel degradation.</li>
        <li><strong>Net cost</strong> = system size × 1,000 × cost per watt, minus the federal credit and other incentives.</li>
        <li><strong>Payback</strong> is the year when cumulative savings equal net cost, and <strong>25-year net savings</strong> = total savings minus net cost.</li>
      </ol>
      <div class="example">
        <p><strong>Example:</strong> A home using 1,076 kWh a month (12,912 kWh a year) installs an 8 kW system at $2.57 per watt in an average-sun area (1,350 kWh per kW), with 18.3 cents per kWh, a 3% yearly rate rise and no incentives.</p>
        <p>The system costs 8,000 × $2.57 = <strong>$20,560</strong> and produces 10,800 kWh in year 1, saving about $1,976. With rising rates it pays for itself in about <strong>9.4 years</strong> and nets about <strong>$46,800 over 25 years</strong>.</p>
      </div>

      <h2>2026 Solar Cost and Price Benchmarks</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Item</th><th>2026 figure</th></tr></thead>
        <tbody>
          <tr><td>Median quoted price (EnergySage, H1 2026)</td><td>$2.57 per watt</td></tr>
          <tr><td>Typical quote range</td><td>About $2.38 to $2.94 per watt</td></tr>
          <tr><td>Median 12 kW system before incentives</td><td>About $30,700</td></tr>
          <tr><td>US average residential electricity price (EIA, 2026)</td><td>About 18.3 cents per kWh</td></tr>
          <tr><td>US average home use (EIA, 2026)</td><td>About 1,076 kWh a month</td></tr>
          <tr><td>Federal credit for a purchased system</td><td>0%</td></tr>
        </tbody></table></div>
      <p>Installed prices vary by state and installer: marketplace medians have ranged from about $2.00 per watt in Texas to over $3.00 in Illinois. Get several quotes and compare price per watt.</p>

      <h2>What Affects Your Solar Savings</h2>
      <ul>
        <li><strong>Electricity rate:</strong> the higher your rate, the faster solar pays back.</li>
        <li><strong>Sun and roof:</strong> south-facing, unshaded roofs in sunny states produce the most.</li>
        <li><strong>Net metering rules:</strong> states that pay less than the retail rate for exported power reduce savings.</li>
        <li><strong>Ownership model:</strong> buying has the best long-term return, while prepaid leases and PPAs can cost less upfront.</li>
        <li><strong>System size:</strong> sizing to offset your own use avoids paying for output you cannot use.</li>
      </ul>
      <p>Compare financing with the <a href="loan-calculator.html">loan calculator</a>, look at long-run growth with the <a href="compound-interest-calculator.html">compound interest calculator</a>, and see tax effects with the <a href="tax-calculator.html">federal income tax calculator</a>.</p>'''
FAQS = [
 ('Is there still a federal tax credit for solar panels in 2026?', 'Not for homeowners who buy their system. The 30% Section 25D credit ended for expenditures after December 31, 2025. Leased and PPA systems may still receive value through the owner\'s Section 48E credit.'),
 ('How much do solar panels cost in 2026?', 'Quotes on EnergySage had a median of about $2.57 per watt in the first half of 2026, which is about $20,600 for an 8 kW system before incentives.'),
 ('How long does it take for solar panels to pay for themselves?', 'Typically 7 to 12 years without the federal credit, depending on your electricity rate, sun and system cost. Higher rates and more sun shorten payback.'),
 ('How many solar panels do I need?', 'Divide your yearly electricity use by the yearly output per kW for your area to find system size in kW, then divide by the panel wattage. For 12,900 kWh a year and 1,350 kWh per kW, you need about 9.6 kW, or 24 panels of 400 watts.'),
 ('How much electricity does a solar panel system produce?', 'An average US system produces roughly 1,100 to 1,700 kWh per kW per year depending on sun, tilt and shade. A 1,500 kWh per kW figure is typical for a south-facing roof in California.'),
 ('Do solar panels lose efficiency over time?', 'Yes, slowly. A typical panel loses about 0.5% of output per year, and the calculator includes that decline.'),
 ('What is net metering?', 'Net metering credits you for power your system sends to the grid. Some utilities credit at the full retail rate, and others pay less. Use the credit setting above to reflect your utility.'),
 ('Should I buy, lease or use a PPA?', 'Buying usually has the best lifetime savings. Leases and PPAs reduce upfront cost and can pass through a federal credit claimed by the owner, but you save less over time and should read escalators carefully.'),
]
SPEC = dict(
 meta_title='Solar Panel Savings Calculator 2026 (Payback)',
 desc='Estimate solar panel savings, payback and 25-year returns with 2026 prices: $2.57 per watt, ~18.3 cents per kWh, and no federal credit for purchases.',
 h1='Solar Panel Savings Calculator', sub='Payback period and 25-year savings using 2026 prices',
 banner='Enter your electricity use, rate and solar system size to estimate savings and payback with 2026 costs and no federal credit.',
 card_title='Home & System', placeholder='Enter your system details', chart_title='Cumulative Savings Over 25 Years',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('loan-calculator','Loan Calculator'),('compound-interest-calculator','Compound Interest Calculator'),('investment-calculator','Investment Calculator'),('tax-calculator','Federal Income Tax Calculator'),('mortgage-calculator','Mortgage Calculator'),('inflation-calculator','Inflation Calculator')],
 sources=[('EIA Short-Term Energy Outlook (residential price and use)','https://www.eia.gov/outlooks/steo/'),('EnergySage Marketplace: solar panel cost','https://www.energysage.com/solar-panels/solar-panel-cost/'),('IRS: Residential Clean Energy Credit','https://www.irs.gov/credits-deductions/residential-clean-energy-credit'),('NREL PVWatts Calculator','https://pvwatts.nrel.gov/')],
 disclaimer='Estimates for general information only. Actual savings depend on your roof, shading, utility rate structure, financing and local incentives. This is not tax or financial advice; get several installer quotes and check NREL PVWatts.',
 footer_tag='Home Tool', home_label='Solar Panel Savings Calculator', home_after='paint-calculator',
 kw='solar panel savings payback calculator cost per watt 2026 net metering solar tax credit expired kwh', hub='everyday-calculators', hub_after='paint-calculator',
)
JS = r'''// Solar Panel Savings Calculator (purchased system, 2026 assumptions)
// Sources: EIA STEO May 2026 (about 18.3 cents/kWh, 1,076 kWh/month); EnergySage H1 2026 ($2.57/W median); IRS: Section 25D ended after Dec 31, 2025.
let state = { chart: null };
function computeSolar(o) {
  const cost = o.size * 1000 * o.ppw, net = Math.max(0, cost * (1 - o.fedpct / 100) - o.incentive);
  const use = o.usage * 12, prod1 = o.size * o.sun, years = 25, cum = [-net], sav = [];
  let total = 0, payback = null, c = -net;
  for (let y = 1; y <= years; y++) {
    const prod = prod1 * Math.pow(0.995, y - 1), rate = o.rate / 100 * Math.pow(1 + o.esc / 100, y - 1);
    const s = Math.min(prod, use) * rate * o.credit; sav.push(s); total += s;
    const prev = c; c += s; cum.push(c);
    if (payback === null && c >= 0) payback = (y - 1) + (-prev) / s;
  }
  const rec = use / o.sun;
  return { cost: cost, net: net, prod1: prod1, use: use, offset: Math.min(100, prod1 / use * 100), year1: sav[0], total: total, net25: total - net, payback: payback, cum: cum, roi: net > 0 ? (total - net) / net * 100 : 0, rec: rec, over: prod1 > use, bill: use * o.rate / 100 };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) { if (!isFinite(v)) return '–'; d = d === undefined ? 0 : d;
  return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function val(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }
function calculate() {
  const usage = parseFloat($('usage').value), rate = parseFloat($('rate').value), size = parseFloat($('size').value), ppw = parseFloat($('ppw').value);
  if (!(usage > 0) || !(rate > 0) || !(size > 0) || !(ppw > 0)) { showResults(false); return; }
  const o = { usage: usage, rate: rate, size: size, ppw: ppw, sun: parseFloat($('sun').value), incentive: val('incentive'), fedpct: Math.min(30, val('fedpct')), esc: val('esc'), credit: parseFloat($('credit').value) };
  const r = computeSolar(o);
  $('resultLabel').textContent = 'Estimated Payback Period';
  $('resultValueDisplay').textContent = r.payback === null ? 'Over 25 years' : r.payback.toFixed(1) + ' years';
  $('resultNote').textContent = '25-year net savings: ' + (r.net25 < 0 ? '−' : '') + money(Math.abs(r.net25));
  const warn = $('warnBox');
  if (r.over) { warn.style.display = 'block'; warn.textContent = 'This system is estimated to produce more than you use. Savings are capped at your usage, so a system of about ' + r.rec.toFixed(1) + ' kW would offset 100% at lower cost.'; }
  else if (o.fedpct === 0 && o.incentive === 0) { warn.style.display = 'block'; warn.textContent = 'No federal credit is applied. The 30% credit for purchased systems ended on December 31, 2025. Check state and local incentives.'; }
  else warn.style.display = 'none';
  const rows = [
    ['System cost before incentives', money(r.cost)], ['Federal credit and other incentives', '− ' + money(r.cost - r.net)], ['SUB:Net system cost', money(r.net)],
    ['Year-1 production', Math.round(r.prod1).toLocaleString('en-US') + ' kWh'], ['Share of your usage offset', r.offset.toFixed(0) + '%'],
    ['Current yearly electricity cost', money(r.bill)], ['Year-1 savings', money(r.year1)], ['SUB:Payback period', r.payback === null ? 'Over 25 years' : r.payback.toFixed(1) + ' years'],
    ['25-year total savings', money(r.total)], ['SUB:25-year net savings', (r.net25 < 0 ? '− ' : '') + money(Math.abs(r.net25))], ['Return on investment (25 years)', r.roi.toFixed(0) + '%'],
    ['System size to offset 100% of usage', r.rec.toFixed(1) + ' kW']
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart(r.cum);
}
function drawChart(cum) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(cum); }, 200); return; }
  const labels = cum.map(function (_, i) { return 'Year ' + i; });
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'line',
    data: { labels: labels, datasets: [{ label: 'Cumulative net savings', data: cum, borderColor: 'hsl(150, 55%, 38%)', backgroundColor: 'hsla(150, 55%, 38%, .12)', fill: true, tension: .2, pointRadius: 0 }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false }, tooltip: { callbacks: { label: function (c) { return money(c.raw); } } } }, scales: { y: { ticks: { callback: function (v) { return '$' + v.toLocaleString(); } } } } } });
}
function clearForm() { ['usage', 'rate', 'size', 'ppw', 'incentive', 'fedpct', 'esc'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeSolar };
'''
