// Discount Calculator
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
