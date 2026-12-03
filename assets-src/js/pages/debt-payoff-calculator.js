// Debt Payoff Calculator (avalanche / snowball)
let state = { chart: null };
function sim(debts, extra, method) {
  const ds = debts.map(function (d) { return { n: d.n, b: d.bal, apr: d.apr, min: d.min, done: 0 }; });
  const budget = ds.reduce(function (s, d) { return s + d.min; }, 0) + extra;
  let m = 0, interest = 0; const order = [];
  while (ds.some(function (d) { return d.b > 0.005; }) && m < 1200) {
    m++; let avail = budget;
    ds.forEach(function (d) { if (d.b > 0.005) { const i = d.b * d.apr / 1200; d.b += i; interest += i; } });
    ds.forEach(function (d) { if (d.b > 0.005) { const p = Math.min(d.min, d.b); d.b -= p; avail -= p; } });
    const act = ds.filter(function (d) { return d.b > 0.005; }).sort(function (a, b) { return method === 'avalanche' ? b.apr - a.apr : a.b - b.b; });
    for (let k = 0; k < act.length && avail > 0.0001; k++) { const p = Math.min(avail, act[k].b); act[k].b -= p; avail -= p; }
    ds.forEach(function (d) { if (d.b <= 0.005 && !d.done) { d.done = m; order.push({ n: d.n, month: m }); } });
  }
  return { months: m, interest: interest, order: order, budget: budget, stuck: ds.some(function (d) { return d.b > 0.005; }) };
}
function baseline(debts) {
  let months = 0, interest = 0;
  debts.forEach(function (d) {
    let b = d.bal, m = 0; const i = d.apr / 1200;
    if (d.min <= b * i && b > 0) { months = Infinity; return; }
    while (b > 0.005 && m < 1200) { const int = b * i; interest += int; b = b + int - d.min; m++; }
    months = Math.max(months, m);
  });
  return { months: months, interest: interest };
}
function computeDebts(o) {
  const debts = o.debts.filter(function (d) { return d.bal > 0; });
  return { plan: sim(debts, o.extra, o.method), base: baseline(debts), principal: debts.reduce(function (s, d) { return s + d.bal; }, 0), debts: debts };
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
function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
function dur(m) { const y = Math.floor(m / 12), r = m % 12; return (y ? y + ' yr ' : '') + (r || !y ? r + ' mo' : ''); }
function calculate() {
  const debts = [1, 2, 3].map(function (k) { return { n: ($('n' + k).value || 'Debt ' + k).trim(), bal: num('b' + k), apr: num('r' + k), min: num('m' + k) }; });
  const o = { debts: debts, extra: num('extra'), method: $('method').value };
  const active = debts.filter(function (d) { return d.bal > 0; });
  if (!active.length) { showResults(false); return; }
  const w = $('warnBox'), bad = active.filter(function (d) { return d.min <= d.bal * d.apr / 1200 && o.extra <= 0; });
  const x = computeDebts(o);
  if (x.plan.stuck) { w.style.display = 'block'; w.textContent = 'Your payments do not cover the interest on at least one debt. Increase a minimum or the extra payment.'; showResults(false); return; }
  w.style.display = 'none';
  $('resultLabel').textContent = 'Debt-Free In';
  $('resultValueDisplay').textContent = dur(x.plan.months);
  $('resultNote').textContent = 'Total interest ' + money(x.plan.interest) + ' · Monthly budget ' + money(x.plan.budget);
  const rows = [['Total debt today', money(x.principal)], ['Method', o.method === 'avalanche' ? 'Avalanche' : 'Snowball'], ['Monthly budget (minimums + extra)', money(x.plan.budget)]];
  x.plan.order.forEach(function (p, i) { rows.push(['Payoff #' + (i + 1) + ': ' + esc(p.n), 'Month ' + p.month]); });
  rows.push(['SUB:Total interest (your plan)', money(x.plan.interest)], ['SUB:Months to debt-free', x.plan.months + '']);
  if (isFinite(x.base.months)) rows.push(['Minimums only: months', x.base.months + ''], ['Minimums only: interest', money(x.base.interest)], ['Interest saved', money(Math.max(0, x.base.interest - x.plan.interest))], ['Months saved', Math.max(0, x.base.months - x.plan.months) + '']);
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.principal, x.plan.interest]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(0, 70%, 62%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['b1', 'r1', 'm1', 'b2', 'r2', 'm2', 'b3', 'r3', 'm3', 'extra'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeDebts, sim, baseline };
