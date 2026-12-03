// Simple Interest Calculator: I = P * r * t
let state = { chart: null };
function computeSimple(o) {
  const years = o.unit === 'years' ? o.time : o.unit === 'months' ? o.time / 12 : o.time / o.dayCount;
  const interest = o.principal * (o.rate / 100) * years;
  const schedule = [];
  const wholeYears = Math.min(Math.ceil(years), 50);
  for (let y = 1; y <= wholeYears; y++) { const t = Math.min(y, years); schedule.push({ year: y, interest: o.principal * (o.rate / 100) * t }); }
  return { years: years, interest: interest, total: o.principal + interest, perYear: o.principal * (o.rate / 100), perMonth: o.principal * (o.rate / 100) / 12, perDay: o.principal * (o.rate / 100) / o.dayCount, schedule: schedule };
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
function calculate() {
  const p = parseFloat($('principal').value), r = parseFloat($('rate').value), t = parseFloat($('time').value);
  if (!(p > 0) || !(r >= 0) || !(t > 0)) { showResults(false); return; }
  const o = { principal: p, rate: r, time: t, unit: $('unit').value, dayCount: parseInt($('dayCount').value, 10) };
  const x = computeSimple(o);
  $('dayCount').closest('.form-group').style.display = o.unit === 'days' ? '' : 'none';
  $('resultLabel').textContent = 'Total Simple Interest';
  $('resultValueDisplay').textContent = money(x.interest);
  $('resultNote').textContent = 'Final balance: ' + money(x.total);
  $('warnBox').style.display = 'none';
  let rows = [['Principal', money(p)], ['Annual rate', r + '%'], ['Time (in years)', (+x.years.toFixed(4)) + ''],
    ['Interest per year', money(x.perYear)], ['Interest per month', money(x.perMonth)], ['Interest per day', money(x.perDay)],
    ['SUB:Total interest', money(x.interest)], ['SUB:Final balance', money(x.total)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) {
    return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>';
  }).join('');
  showResults(true);
  drawChart([p, x.interest]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d');
  if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(245, 75%, 60%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw, 2); } } } } } });
}
function clearForm() { ['principal', 'rate', 'time'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeSimple };
