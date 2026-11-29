// Solar Panel Savings Calculator (purchased system, 2026 assumptions)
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
