// Baby Gender Predictor (entertainment): Mayan method + folk-sign score. No scientific basis.
let state = { chart: null };
function computeGender(o) {
  const mayan = (o.age + o.year) % 2 === 0 ? 'girl' : 'boy';
  let boy = mayan === 'boy' ? 1 : 0, girl = mayan === 'girl' ? 1 : 0;
  ['heart', 'carry', 'sick', 'crave'].forEach(function (k) { if (o[k] === 'boy') boy++; else if (o[k] === 'girl') girl++; });
  const result = boy > girl ? 'boy' : girl > boy ? 'girl' : 'tie';
  return { mayan: mayan, boy: boy, girl: girl, result: result, sum: o.age + o.year };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function calculate() {
  const age = parseInt($('age').value, 10), year = parseInt($('year').value, 10);
  if (!(age > 0) || !(year > 1900)) { showResults(false); return; }
  const o = { age: age, year: year, heart: $('heart').value, carry: $('carry').value, sick: $('sick').value, crave: $('crave').value };
  const r = computeGender(o);
  $('resultLabel').textContent = 'Fun Prediction';
  $('resultValueDisplay').textContent = r.result === 'boy' ? 'It\'s a Boy! 💙' : r.result === 'girl' ? 'It\'s a Girl! 💗' : 'Too Close to Call';
  $('resultNote').textContent = r.boy + ' boy sign' + (r.boy === 1 ? '' : 's') + ' · ' + r.girl + ' girl sign' + (r.girl === 1 ? '' : 's');
  const warn = $('warnBox'); warn.style.display = 'block';
  warn.textContent = 'Just for fun: the true odds are about 51% boy and 49% girl, and these methods are no better than a coin flip. A blood test (NIPT) or ultrasound can tell you for sure.';
  const rows = [
    ['Age at conception + year', o.age + ' + ' + o.year + ' = ' + r.sum + (r.sum % 2 === 0 ? ' (even)' : ' (odd)')],
    ['Mayan method says', r.mayan === 'boy' ? 'Boy' : 'Girl'],
    ['Heart rate sign', o.heart === 'none' ? 'Skipped' : (o.heart === 'boy' ? 'Boy' : 'Girl')],
    ['Carrying sign', o.carry === 'none' ? 'Skipped' : (o.carry === 'boy' ? 'Boy' : 'Girl')],
    ['Morning sickness sign', o.sick === 'none' ? 'Skipped' : (o.sick === 'boy' ? 'Boy' : 'Girl')],
    ['Cravings sign', o.crave === 'none' ? 'Skipped' : (o.crave === 'boy' ? 'Boy' : 'Girl')],
    ['SUB:Total', r.boy + ' boy · ' + r.girl + ' girl']
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart(r.boy, r.girl);
}
function drawChart(b, g) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(b, g); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'bar',
    data: { labels: ['Boy signs', 'Girl signs'], datasets: [{ data: [b, g], backgroundColor: ['hsl(205, 80%, 55%)', 'hsl(330, 75%, 65%)'], borderRadius: 6 }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, ticks: { stepSize: 1 }, suggestedMax: 5 } } } });
}
function clearForm() { ['age', 'year'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeGender };
