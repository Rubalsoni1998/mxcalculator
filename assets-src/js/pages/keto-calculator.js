// Keto Calculator (Mifflin-St Jeor energy needs, Boer lean mass, very-low-carb macros)
// Sources: Mifflin et al. 1990; Boer 1984; NIH StatPearls (keto = 20-50 g net carbs/day, ~55-75% fat).
let state = { chart: null };
function computeKeto(o) {
  const kg = o.weightLb * 0.45359237, cm = (o.feet * 12 + o.inches) * 2.54;
  const bmr = 10 * kg + 6.25 * cm - 5 * o.age + (o.sex === 'male' ? 5 : -161);
  const tdee = bmr * o.activity;
  const calories = Math.round(tdee * o.goal);
  let lbm;
  if (o.bodyfat > 0) lbm = kg * (1 - o.bodyfat / 100);
  else { lbm = o.sex === 'male' ? 0.407 * kg + 0.267 * cm - 19.2 : 0.252 * kg + 0.473 * cm - 48.3; lbm = Math.min(kg * 0.95, Math.max(kg * 0.4, lbm)); }
  let protein = Math.round(lbm * o.protein), carbs = o.carbs;
  let fat = Math.round((calories - carbs * 4 - protein * 4) / 9);
  let adjusted = false;
  if (fat < 20) { protein = Math.max(0, Math.round((calories - carbs * 4 - 20 * 9) / 4)); fat = 20; adjusted = true; }
  const kc = { carbs: carbs * 4, protein: protein * 4, fat: fat * 9 };
  const total = kc.carbs + kc.protein + kc.fat;
  return { bmr: bmr, tdee: tdee, calories: calories, lbm: lbm, carbs: carbs, protein: protein, fat: fat, kc: kc, pct: { carbs: kc.carbs / total * 100, protein: kc.protein / total * 100, fat: kc.fat / total * 100 }, adjusted: adjusted };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function fmt(n) { return Math.round(n).toLocaleString('en-US'); }

function calculate() {
  const age = parseFloat($('age').value), weight = parseFloat($('weight').value), feet = parseFloat($('feet').value), inches = parseFloat($('inches').value) || 0;
  if (!(age > 0) || !(weight > 0) || !(feet > 0)) { showResults(false); return; }
  const o = { sex: $('sex').value, age: age, feet: feet, inches: inches, weightLb: weight, bodyfat: parseFloat($('bodyfat').value) || 0, activity: parseFloat($('activity').value), goal: parseFloat($('goal').value), carbs: parseFloat($('carbs').value), protein: parseFloat($('protein').value) };
  const r = computeKeto(o);
  $('resultLabel').textContent = 'Daily Calories on Keto';
  $('resultValueDisplay').textContent = fmt(r.calories) + ' kcal';
  $('resultNote').textContent = r.carbs + ' g net carbs · ' + r.protein + ' g protein · ' + r.fat + ' g fat';
  const warn = $('warnBox');
  if (r.calories < 1200) { warn.style.display = 'block'; warn.textContent = 'This target is below 1,200 calories, which is generally not recommended without medical supervision. Choose a smaller deficit.'; }
  else if (r.adjusted) { warn.style.display = 'block'; warn.textContent = 'Protein was lowered so that fat stays above 20 g. Consider a smaller deficit or a lower protein level.'; }
  else warn.style.display = 'none';
  const rows = [
    ['Basal metabolic rate (BMR)', fmt(r.bmr) + ' kcal'], ['Maintenance calories (TDEE)', fmt(r.tdee) + ' kcal'], ['Lean body mass used', (r.lbm * 2.20462).toFixed(0) + ' lb (' + r.lbm.toFixed(0) + ' kg)'],
    ['SUB:Daily calories', fmt(r.calories) + ' kcal'],
    ['Net carbs', r.carbs + ' g · ' + fmt(r.kc.carbs) + ' kcal · ' + r.pct.carbs.toFixed(0) + '%'],
    ['Protein', r.protein + ' g · ' + fmt(r.kc.protein) + ' kcal · ' + r.pct.protein.toFixed(0) + '%'],
    ['Fat', r.fat + ' g · ' + fmt(r.kc.fat) + ' kcal · ' + r.pct.fat.toFixed(0) + '%']
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([r.kc.carbs, r.kc.protein, r.kc.fat]);
}
function drawChart(d) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(d); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut',
    data: { labels: ['Net carbs', 'Protein', 'Fat'], datasets: [{ data: d, backgroundColor: ['hsl(35, 90%, 55%)', 'hsl(215, 70%, 40%)', 'hsl(150, 55%, 42%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + Math.round(c.raw) + ' kcal'; } } } } } });
}
function clearForm() { ['age', 'feet', 'inches', 'weight', 'bodyfat'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeKeto };
