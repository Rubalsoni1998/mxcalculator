// W-4 Withholding Calculator (US federal, 2026)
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
