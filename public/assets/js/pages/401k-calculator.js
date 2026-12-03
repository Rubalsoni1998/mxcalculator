// 401(k) Calculator (2026 IRS limits, IRS Notice 2025-67)
let state = { chart: null };
const LIMIT = 24500, CATCH50 = 8000, CATCH6063 = 11250, COMP_CAP = 360000;
function limitFor(age) { return LIMIT + (age >= 60 && age <= 63 ? CATCH6063 : age >= 50 ? CATCH50 : 0); }
function compute401k(o) {
  const years = Math.max(0, Math.round(o.retAge - o.age));
  const mr = Math.pow(1 + o.ret / 100, 1 / 12) - 1;
  let bal = o.balance, sal = o.salary, empTot = 0, erTot = 0, capped = false, missedMatch = false;
  const sched = [];
  for (let y = 0; y < years; y++) {
    const age = o.age + y, pay = Math.min(sal, COMP_CAP);
    let ee = pay * o.contrib / 100;
    const lim = limitFor(age); if (ee > lim) { ee = lim; capped = true; }
    const er = (o.matchPct / 100) * Math.min(ee, pay * o.matchCap / 100);
    if (o.contrib < o.matchCap && o.matchPct > 0) missedMatch = true;
    for (let m = 0; m < 12; m++) bal = bal * (1 + mr) + (ee + er) / 12;
    empTot += ee; erTot += er;
    sched.push({ age: age + 1, salary: sal, ee: ee, er: er, balance: bal });
    sal *= 1 + o.growth / 100;
  }
  const real = bal / Math.pow(1 + o.infl / 100, years);
  const growthAmt = bal - o.balance - empTot - erTot;
  return { years: years, balance: bal, real: real, empTot: empTot, erTot: erTot, growthAmt: growthAmt, capped: capped, missedMatch: missedMatch, sched: sched, firstEe: sched[0] ? sched[0].ee : 0, firstEr: sched[0] ? sched[0].er : 0 };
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
  const o = { age: num('age'), retAge: num('retAge'), salary: num('salary'), balance: num('balance'), contrib: num('contrib'), growth: num('growth'), matchPct: num('matchPct'), matchCap: num('matchCap'), ret: num('ret'), infl: num('infl') };
  if (!(o.salary > 0) || o.retAge <= o.age) { showResults(false); return; }
  const r = compute401k(o);
  $('resultLabel').textContent = 'Estimated 401(k) Balance at Age ' + o.retAge;
  $('resultValueDisplay').textContent = money(r.balance);
  $('resultNote').textContent = 'About ' + money(r.real) + ' in today\'s dollars';
  const w = $('warnBox'); const msgs = [];
  if (r.capped) msgs.push('Your contribution exceeds the 2026 IRS limit in some years, so it was capped at ' + money(limitFor(o.age)) + ' (limit shown for your current age).');
  if (r.missedMatch) msgs.push('You contribute less than the match cap. Raising your contribution to ' + o.matchCap + '% captures the full employer match.');
  if (msgs.length) { w.style.display = 'block'; w.textContent = msgs.join(' '); } else w.style.display = 'none';
  const rows = [['Years until retirement', r.years + ''], ['First-year contribution (you)', money(r.firstEe)], ['First-year employer match', money(r.firstEr)],
    ['Starting balance', money(o.balance)], ['Total you contribute', money(r.empTot)], ['Total employer match', money(r.erTot)], ['Investment growth', money(r.growthAmt)],
    ['SUB:Balance at retirement', money(r.balance)], ['SUB:In today\'s dollars', money(r.real)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([o.balance, r.empTot, r.erTot, Math.max(0, r.growthAmt)]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Starting balance', 'Your contributions', 'Employer match', 'Investment growth'], datasets: [{ data: data, backgroundColor: ['hsl(215, 15%, 70%)', 'hsl(245, 75%, 60%)', 'hsl(150, 55%, 42%)', 'hsl(35, 90%, 55%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['salary', 'balance', 'contrib', 'matchPct', 'matchCap'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { compute401k };
