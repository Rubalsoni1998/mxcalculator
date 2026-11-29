// Baby Growth Percentile Calculator (WHO Child Growth Standards, 0-24 months)
// Data: WHO "Simplified field tables" weight-for-age and length-for-age, percentiles 3, 15, 50, 85, 97 by month.
let state = { chart: null };
const Z = [-1.8808, -1.0364, 0, 1.0364, 1.8808];     // z-scores of P3, P15, P50, P85, P97
function rows(s) { return s.trim().split('\n').map(function (r) { return r.trim().split(/\s+/).map(Number); }); }
const DATA = {
  weight: {
    boy: rows(`2.5 2.9 3.3 3.9 4.3
3.4 3.9 4.5 5.1 5.7
4.4 4.9 5.6 6.3 7.0
5.1 5.6 6.4 7.2 7.9
5.6 6.2 7.0 7.9 8.6
6.1 6.7 7.5 8.4 9.2
6.4 7.1 7.9 8.9 9.7
6.7 7.4 8.3 9.3 10.2
7.0 7.7 8.6 9.6 10.5
7.2 7.9 8.9 10.0 10.9
7.5 8.2 9.2 10.3 11.2
7.7 8.4 9.4 10.5 11.5
7.8 8.6 9.6 10.8 11.8
8.0 8.8 9.9 11.1 12.1
8.2 9.0 10.1 11.3 12.4
8.4 9.2 10.3 11.6 12.7
8.5 9.4 10.5 11.8 12.9
8.7 9.6 10.7 12.0 13.2
8.9 9.7 10.9 12.3 13.5
9.0 9.9 11.1 12.5 13.7
9.2 10.1 11.3 12.7 14.0
9.3 10.3 11.5 13.0 14.3
9.5 10.5 11.8 13.2 14.5
9.7 10.6 12.0 13.4 14.8
9.8 10.8 12.2 13.7 15.1`),
    girl: rows(`2.4 2.8 3.2 3.7 4.2
3.2 3.6 4.2 4.8 5.4
4.0 4.5 5.1 5.9 6.5
4.6 5.1 5.8 6.7 7.4
5.1 5.6 6.4 7.3 8.1
5.5 6.1 6.9 7.8 8.7
5.8 6.4 7.3 8.3 9.2
6.1 6.7 7.6 8.7 9.6
6.3 7.0 7.9 9.0 10.0
6.6 7.3 8.2 9.3 10.4
6.8 7.5 8.5 9.6 10.7
7.0 7.7 8.7 9.9 11.0
7.1 7.9 8.9 10.2 11.3
7.3 8.1 9.2 10.4 11.6
7.5 8.3 9.4 10.7 11.9
7.7 8.5 9.6 10.9 12.2
7.8 8.7 9.8 11.2 12.5
8.0 8.8 10.0 11.4 12.7
8.2 9.0 10.2 11.6 13.0
8.3 9.2 10.4 11.9 13.3
8.5 9.4 10.6 12.1 13.5
8.7 9.6 10.9 12.4 13.8
8.8 9.8 11.1 12.6 14.1
9.0 9.9 11.3 12.8 14.3
9.2 10.1 11.5 13.1 14.6`)
  },
  length: {
    boy: rows(`46.3 47.9 49.9 51.8 53.4
51.1 52.7 54.7 56.7 58.4
54.7 56.4 58.4 60.5 62.2
57.6 59.3 61.4 63.5 65.3
60.0 61.7 63.9 66.0 67.8
61.9 63.7 65.9 68.1 69.9
63.6 65.4 67.6 69.8 71.6
65.1 66.9 69.2 71.4 73.2
66.5 68.3 70.6 72.9 74.7
67.7 69.6 72.0 74.3 76.2
69.0 70.9 73.3 75.6 77.6
70.2 72.1 74.5 77.0 78.9
71.3 73.3 75.7 78.2 80.2
72.4 74.4 76.9 79.4 81.5
73.4 75.5 78.0 80.6 82.7
74.4 76.5 79.1 81.8 83.9
75.4 77.5 80.2 82.9 85.1
76.3 78.5 81.2 84.0 86.2
77.2 79.5 82.3 85.1 87.3
78.1 80.4 83.2 86.1 88.4
78.9 81.3 84.2 87.1 89.5
79.7 82.2 85.1 88.1 90.5
80.5 83.0 86.0 89.1 91.6
81.3 83.8 86.9 90.0 92.6
82.1 84.6 87.8 91.0 93.6`),
    girl: rows(`45.6 47.2 49.1 51.1 52.7
50.0 51.7 53.7 55.7 57.4
53.2 55.0 57.1 59.2 60.9
55.8 57.6 59.8 62.0 63.8
58.0 59.8 62.1 64.3 66.2
59.9 61.7 64.0 66.3 68.2
61.5 63.4 65.7 68.1 70.0
62.9 64.9 67.3 69.7 71.6
64.3 66.3 68.7 71.2 73.2
65.6 67.6 70.1 72.6 74.7
66.8 68.9 71.5 74.0 76.1
68.0 70.2 72.8 75.4 77.5
69.2 71.3 74.0 76.7 78.9
70.3 72.5 75.2 77.9 80.2
71.3 73.6 76.4 79.2 81.4
72.4 74.7 77.5 80.3 82.7
73.3 75.7 78.6 81.5 83.9
74.3 76.7 79.7 82.6 85.0
75.2 77.7 80.7 83.7 86.2
76.2 78.7 81.7 84.8 87.3
77.0 79.6 82.7 85.8 88.4
77.9 80.5 83.7 86.8 89.4
78.7 81.4 84.6 87.8 90.5
79.6 82.2 85.5 88.8 91.5
80.3 83.1 86.4 89.8 92.5`)
  }
};
function normCdf(z) {      // Abramowitz and Stegun 7.1.26
  const t = 1 / (1 + 0.3275911 * Math.abs(z)), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-z * z / 2);
  return 0.5 * (1 + (z < 0 ? -y : y));
}
function refAt(table, ageM) {
  const a = Math.min(24, Math.max(0, ageM)), i = Math.min(23, Math.floor(a)), f = a - i;
  return table[i].map(function (v, k) { return v + (table[i + 1][k] - v) * f; });
}
function percentile(ref, x) {
  let z;
  if (x <= ref[0]) z = Z[0] + (x - ref[0]) / (ref[1] - ref[0]) * (Z[1] - Z[0]);
  else if (x >= ref[4]) z = Z[4] + (x - ref[4]) / (ref[4] - ref[3]) * (Z[4] - Z[3]);
  else { let k = 0; while (x > ref[k + 1]) k++; z = Z[k] + (x - ref[k]) / (ref[k + 1] - ref[k]) * (Z[k + 1] - Z[k]); }
  z = Math.max(-4, Math.min(4, z));
  return { z: z, pct: normCdf(z) * 100 };
}
function computeGrowth(o) {
  const kg = (o.lb + o.oz / 16) * 0.45359237, cm = o.inches * 2.54;
  const w = percentile(refAt(DATA.weight[o.sex], o.age), kg), l = percentile(refAt(DATA.length[o.sex], o.age), cm);
  return { kg: kg, cm: cm, w: w, l: l, wRef: refAt(DATA.weight[o.sex], o.age), lRef: refAt(DATA.length[o.sex], o.age) };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function ord(n) { const v = Math.round(n), s = ['th', 'st', 'nd', 'rd'], m = v % 100; return v + (s[(m - 20) % 10] || s[m] || s[0]); }
function pshow(p) { return p < 0.1 ? '<0.1' : p > 99.9 ? '>99.9' : (p < 1 || p > 99 ? p.toFixed(1) : String(Math.round(p))); }
function band(p) { return p < 3 ? 'Below the 3rd percentile' : p > 97 ? 'Above the 97th percentile' : p < 15 ? 'Lower end of the typical range' : p > 85 ? 'Upper end of the typical range' : 'Middle of the typical range'; }

function calculate() {
  const age = parseFloat($('age').value), lb = parseFloat($('lb').value) || 0, oz = parseFloat($('oz').value) || 0, inches = parseFloat($('inches').value);
  if (!(age >= 0 && age <= 24) || !(lb + oz > 0) || !(inches > 0)) { showResults(false); return; }
  const r = computeGrowth({ sex: $('sex').value, age: age, lb: lb, oz: oz, inches: inches });
  $('resultLabel').textContent = 'Weight Percentile';
  $('resultValueDisplay').textContent = ord(r.w.pct);
  $('resultNote').textContent = 'Length percentile: ' + ord(r.l.pct) + ' (WHO standards)';
  const warn = $('warnBox'), out = r.w.pct < 3 || r.w.pct > 97 || r.l.pct < 3 || r.l.pct > 97;
  const gap = Math.abs(r.w.pct - r.l.pct) > 50;
  if (out) { warn.style.display = 'block'; warn.textContent = 'A measurement is outside the 3rd to 97th percentile range. This is not always a problem, but please review your baby growth with your pediatrician.'; }
  else if (gap) { warn.style.display = 'block'; warn.textContent = 'Weight and length percentiles are far apart. Ask your pediatrician whether your baby proportions are on track.'; }
  else warn.style.display = 'none';
  const rows = [
    ['Baby weight', Math.floor((r.kg / 0.45359237)) + ' lb ' + (((r.kg / 0.45359237) % 1) * 16).toFixed(1) + ' oz (' + r.kg.toFixed(2) + ' kg)'],
    ['WHO median weight for age', r.wRef[2].toFixed(2) + ' kg (' + (r.wRef[2] / 0.45359237).toFixed(1) + ' lb)'],
    ['SUB:Weight percentile', pshow(r.w.pct) + ' · ' + band(r.w.pct)],
    ['Baby length', inches.toFixed(2) + ' in (' + r.cm.toFixed(1) + ' cm)'],
    ['WHO median length for age', r.lRef[2].toFixed(1) + ' cm (' + (r.lRef[2] / 2.54).toFixed(1) + ' in)'],
    ['SUB:Length percentile', pshow(r.l.pct) + ' · ' + band(r.l.pct)]
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart(r.w.pct, r.l.pct);
}
function drawChart(w, l) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(w, l); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'bar',
    data: { labels: ['Weight', 'Length'], datasets: [{ data: [w, l], backgroundColor: ['hsl(215, 70%, 40%)', 'hsl(150, 55%, 42%)'], borderRadius: 6 }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false }, tooltip: { callbacks: { label: function (c) { return ord(c.raw) + ' percentile'; } } } }, scales: { y: { min: 0, max: 100, ticks: { callback: function (v) { return v + '%'; } } } } } });
}
function clearForm() { ['age', 'lb', 'oz', 'inches'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeGrowth };
