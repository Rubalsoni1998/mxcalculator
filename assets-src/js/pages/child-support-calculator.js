// Child Support Calculator (US estimate: income shares or Texas percentage guidelines)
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
