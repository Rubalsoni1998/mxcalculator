// Savings Calculator: monthly compounding model
let state = { chart: null };
function computeSavings(o) {
  const net = o.rate / 100 * (1 - o.tax / 100), n = o.freq;
  const mr = Math.pow(1 + net / n, n / 12) - 1;
  let b = o.initial, dep = o.initial; const sched = [];
  for (let m = 1; m <= Math.round(o.years * 12); m++) {
    if (o.timing === 'begin') { b += o.monthly; dep += o.monthly; b *= 1 + mr; } else { b *= 1 + mr; b += o.monthly; dep += o.monthly; }
    if (m % 12 === 0 || m === Math.round(o.years * 12)) sched.push({ year: Math.ceil(m / 12), balance: b, deposits: dep });
  }
  const apy = Math.pow(1 + o.rate / 100 / n, n) - 1;
  return { balance: b, deposits: dep, interest: b - dep, apy: apy, real: b / Math.pow(1 + o.infl / 100, o.years), sched: sched };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) { if (!isFinite(v)) return '–'; d = d === undefined ? 0 : d; return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function num(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }
function calculate() {
  const o = { initial: num('initial'), monthly: num('monthly'), rate: num('rate'), years: num('years'), freq: parseInt($('freq').value, 10), timing: $('timing').value, tax: num('tax'), infl: num('infl') };
  if (!(o.years > 0) || (o.initial <= 0 && o.monthly <= 0)) { showResults(false); return; }
  const r = computeSavings(o);
  $('resultLabel').textContent = 'Savings Balance after ' + o.years + ' Years';
  $('resultValueDisplay').textContent = money(r.balance);
  $('resultNote').textContent = 'Interest earned: ' + money(r.interest) + ' (APY ' + (r.apy * 100).toFixed(2) + '%)';
  $('warnBox').style.display = 'none';
  const rows = [['Initial deposit', money(o.initial)], ['Total monthly deposits', money(r.deposits - o.initial)], ['Total deposited', money(r.deposits)],
    ['Effective yield (APY)', (r.apy * 100).toFixed(2) + '%'], ['SUB:Interest earned', money(r.interest)], ['SUB:Ending balance', money(r.balance)], ['Balance in today\'s dollars', money(r.real)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([r.deposits, Math.max(0, r.interest)]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Deposits', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(245, 75%, 60%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['initial', 'monthly', 'rate', 'years', 'tax'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeSavings };
