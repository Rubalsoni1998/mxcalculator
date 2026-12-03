// Credit Card Payoff Calculator
let state = { chart: null };
function simulate(bal, apr, pay) {
  const i = apr / 1200; let months = 0, interest = 0, b = bal;
  if (pay <= b * i && b > 0) return { never: true };
  while (b > 0.005 && months < 1200) { const int = b * i; interest += int; b = b + int - pay; months++; if (b < 0) b = 0; }
  return { never: false, months: months, interest: interest, total: bal + interest };
}
function payFor(bal, apr, n) { const i = apr / 1200; return i === 0 ? bal / n : bal * i / (1 - Math.pow(1 + i, -n)); }
function computeCard(o) {
  const bal = Math.max(0, o.balance - o.extra);
  const pay = o.mode === 'months' ? payFor(bal, o.apr, o.target) : o.payment;
  const r = simulate(bal, o.apr, pay);
  const ref = o.mode === 'pay' ? simulate(bal, o.apr, Math.max(pay / 2, 0)) : null;
  return { bal: bal, pay: pay, r: r, ref: ref, firstInterest: bal * o.apr / 1200 };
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
function when(m) { const d = new Date(); d.setMonth(d.getMonth() + m); return d.toLocaleDateString('en-US', { month: 'long', year: 'numeric' }); }
function dur(m) { const y = Math.floor(m / 12), r = m % 12; return (y ? y + ' yr ' : '') + (r || !y ? r + ' mo' : ''); }
function calculate() {
  const o = { balance: num('balance'), apr: num('apr'), mode: $('mode').value, payment: num('payment'), target: Math.max(1, Math.round(num('target'))), extra: num('extra') };
  if (!(o.balance > 0)) { showResults(false); return; }
  const x = computeCard(o), w = $('warnBox');
  if (x.bal <= 0) { $('resultLabel').textContent = 'Paid off'; $('resultValueDisplay').textContent = money(0); $('resultNote').textContent = 'Your extra payment covers the full balance.'; w.style.display = 'none'; $('breakdownTableBody').innerHTML = ''; showResults(true); return; }
  if (x.r.never) { showResults(false); return; }
  $('resultLabel').textContent = o.mode === 'months' ? 'Monthly Payment Needed' : 'Time to Pay Off';
  $('resultValueDisplay').textContent = o.mode === 'months' ? money(x.pay) : dur(x.r.months);
  $('resultNote').textContent = 'Debt-free by ' + when(x.r.months) + ' · Total interest ' + money(x.r.interest);
  if (o.mode === 'pay' && x.firstInterest >= o.payment) { w.style.display = 'block'; w.textContent = 'Your payment does not cover the first month\'s interest (' + money(x.firstInterest) + '), so the balance would never be paid off. Increase the payment.'; showResults(false); return; }
  w.style.display = 'none';
  const rows = [['Starting balance', money(x.bal)], ['Interest rate (APR)', o.apr + '%'], ['Monthly payment', money(x.pay)], ['Interest in month one', money(x.firstInterest)],
    ['Months to pay off', x.r.months + ''], ['SUB:Total interest', money(x.r.interest)], ['SUB:Total paid', money(x.r.total)]];
  if (x.ref && !x.ref.never) rows.push(['Interest if you paid half as much', money(x.ref.interest)], ['Interest saved vs. half payment', money(x.ref.interest - x.r.interest)]);
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.bal, x.r.interest]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(0, 70%, 62%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['balance', 'apr', 'payment', 'extra'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeCard, simulate, payFor };
