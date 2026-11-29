// Student Loan Forgiveness Calculator (Repayment Assistance Plan, from July 1, 2026)
// Sources: Public Law 119-21 (RAP formula, $50 dependent reduction, $10 minimum, interest waiver, $50 principal match, 30-year forgiveness); Tiered Standard Plan terms.
let state = { chart: null };

function rapPayment(agi, dependents) {
  const rate = Math.min(10, Math.max(0, Math.floor((agi - 1) / 10000)));   // 1% per $10,000 band, cap 10%
  return Math.max(10, agi * rate / 100 / 12 - 50 * dependents);
}
function standardTerm(bal) { return bal < 25000 ? 10 : bal < 50000 ? 15 : bal < 100000 ? 20 : 25; }

function simulateRap(o) {
  let bal = o.balance, paid = 0, waived = 0, matched = 0, months = 0, balances = [bal], firstPay = rapPayment(o.agi, o.dependents);
  const r = o.rate / 100 / 12, limit = o.pslf ? 120 : 360;
  let pslfForgiven = 0;
  for (let m = 1; m <= limit && bal > 0.005; m++) {
    const agi = o.agi * Math.pow(1 + o.growth / 100, Math.floor((m - 1) / 12));
    let pay = rapPayment(agi, o.dependents);
    const interest = bal * r;
    if (pay >= bal + interest) pay = bal + interest;
    let p = 0, match = 0;
    if (pay >= interest) p = pay - interest; else waived += interest - pay;
    if (pay < bal + interest) { match = Math.max(0, Math.min(50, pay) - p); match = Math.min(match, bal - p); }
    bal = Math.max(0, bal - p - match);
    paid += pay; matched += match; months = m;
    if (m % 12 === 0) balances.push(bal);
  }
  if (months % 12 !== 0) balances.push(bal);
  const forgiven = bal > 0.005 ? bal : 0;
  return { paid: paid, waived: waived, matched: matched, months: months, forgiven: forgiven, balances: balances, firstPay: firstPay, paidOff: forgiven === 0 };
}
function simulateStandard(balance, rate) {
  const n = standardTerm(balance) * 12, r = rate / 100 / 12;
  const pay = r === 0 ? balance / n : balance * r / (1 - Math.pow(1 + r, -n));
  const balances = [balance]; let bal = balance;
  for (let m = 1; m <= n; m++) { bal = bal * (1 + r) - pay; if (m % 12 === 0) balances.push(Math.max(0, bal)); }
  return { pay: pay, total: pay * n, interest: pay * n - balance, years: n / 12, balances: balances };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) { if (!isFinite(v)) return '–'; d = d === undefined ? 2 : d;
  return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function val(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }
function yrs(m) { return (m / 12).toFixed(1) + ' years'; }

function calculate() {
  const balance = parseFloat($('balance').value), agi = parseFloat($('agi').value);
  if (!(balance > 0) || !(agi >= 0)) { showResults(false); return; }
  const o = { balance: balance, rate: val('rate'), agi: agi, growth: val('growth'), dependents: Math.floor(val('dependents')), pslf: $('pslf').value === '1' };
  const rap = simulateRap(o), std = simulateStandard(balance, o.rate);
  $('resultLabel').textContent = 'RAP Monthly Payment (First Year)';
  $('resultValueDisplay').textContent = money(rap.firstPay, 2);
  $('resultNote').textContent = rap.paidOff ? 'Paid off in about ' + yrs(rap.months) + ' · total paid ' + money(rap.paid, 0)
    : money(rap.forgiven, 0) + ' forgiven after ' + (o.pslf ? '120 PSLF payments (tax-free)' : '30 years (taxable)');
  const warn = $('warnBox');
  if (!o.pslf && rap.forgiven > 0) { warn.style.display = 'block'; warn.textContent = 'Forgiveness after 2025 is generally treated as taxable income. A ' + money(rap.forgiven, 0) + ' forgiven balance could add a large tax bill in the year it is forgiven.'; }
  else if (o.pslf) { warn.style.display = 'block'; warn.textContent = 'PSLF requires full-time work for a qualifying employer and 120 qualifying payments. Forgiveness is federal tax-free.'; }
  else warn.style.display = 'none';
  const rows = [
    ['Loan balance and rate', money(balance, 0) + ' at ' + o.rate + '%'],
    ['Year 1 RAP payment', money(rap.firstPay)],
    ['Total paid under RAP', money(rap.paid, 0)],
    ['Unpaid interest waived', money(rap.waived, 0)],
    ['Principal match received', money(rap.matched, 0)],
    ['SUB:' + (rap.paidOff ? 'RAP payoff time' : 'Balance forgiven'), rap.paidOff ? yrs(rap.months) : money(rap.forgiven, 0)],
    ['Tiered Standard Plan payment (' + std.years + ' years)', money(std.pay)],
    ['Total paid, Standard Plan', money(std.total, 0)],
    ['Interest paid, Standard Plan', money(std.interest, 0)],
    ['SUB:RAP vs Standard (total paid)', (rap.paid <= std.total ? 'RAP is ' + money(std.total - rap.paid, 0) + ' lower' : 'RAP is ' + money(rap.paid - std.total, 0) + ' higher')]
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart(rap.balances, std.balances);
}
function drawChart(a, b) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(a, b); }, 200); return; }
  const n = Math.max(a.length, b.length), labels = [];
  for (let i = 0; i < n; i++) labels.push('Year ' + i);
  const pad = function (x) { const y = x.slice(); while (y.length < n) y.push(0); return y; };
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'line',
    data: { labels: labels, datasets: [
      { label: 'RAP balance', data: pad(a), borderColor: 'hsl(215, 70%, 40%)', backgroundColor: 'hsla(215, 70%, 40%, .1)', tension: .2, pointRadius: 0, fill: true },
      { label: 'Standard Plan balance', data: pad(b), borderColor: 'hsl(150, 55%, 42%)', tension: .2, pointRadius: 0 }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.dataset.label + ': ' + money(c.raw, 0); } } } }, scales: { y: { ticks: { callback: function (v) { return '$' + v.toLocaleString(); } } } } } });
}
function clearForm() { ['balance', 'rate', 'agi', 'growth', 'dependents'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { rapPayment, simulateRap, simulateStandard, standardTerm };
