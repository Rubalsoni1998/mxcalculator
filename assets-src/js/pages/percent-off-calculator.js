// Percent Off Calculator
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
