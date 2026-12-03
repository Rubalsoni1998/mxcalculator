// Student Loan Calculator
let state = { chart: null };
function pmt(L, rate, years) { const i = rate / 1200, n = years * 12; return L <= 0 ? 0 : i === 0 ? L / n : L * i / (1 - Math.pow(1 + i, -n)); }
function payoff(bal, rate, pay) {
  const i = rate / 1200; let b = bal, m = 0, interest = 0;
  while (b > 0.005 && m < 1200) { const int = b * i; interest += int; b = b + int - pay; m++; if (pay <= int) return null; }
  return { months: m, interest: interest };
}
function computeStudent(o) {
  const bal = Math.max(0, o.balance - o.lump), base = pmt(bal, o.rate, o.term);
  const std = payoff(bal, o.rate, base), fast = payoff(bal, o.rate, base + o.extra);
  return { bal: bal, pay: base, std: std, fast: fast, stdInterest: base * o.term * 12 - bal };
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
function dur(m) { const y = Math.floor(m / 12), r = m % 12; return (y ? y + ' yr ' : '') + (r || !y ? r + ' mo' : ''); }
function calculate() {
  const o = { balance: num('balance'), rate: num('rate'), term: parseInt($('term').value, 10), extra: num('extra'), lump: num('lump') };
  if (!(o.balance > 0)) { showResults(false); return; }
  const x = computeStudent(o);
  $('warnBox').style.display = 'none';
  if (x.bal <= 0) { $('resultLabel').textContent = 'Paid off'; $('resultValueDisplay').textContent = money(0); $('resultNote').textContent = 'Your lump sum covers the full balance.'; $('breakdownTableBody').innerHTML = ''; showResults(true); return; }
  $('resultLabel').textContent = 'Monthly Payment';
  $('resultValueDisplay').textContent = money(x.pay);
  $('resultNote').textContent = 'Total interest ' + money(x.stdInterest) + ' over ' + o.term + ' years';
  const rows = [['Loan balance', money(x.bal)], ['Interest rate', o.rate + '%'], ['Term', o.term + ' years'], ['SUB:Monthly payment', money(x.pay)], ['SUB:Total interest (standard)', money(x.stdInterest)], ['Total paid (standard)', money(x.bal + x.stdInterest)]];
  if (o.extra > 0 && x.fast) rows.push(['With extra: monthly payment', money(x.pay + o.extra)], ['With extra: payoff time', dur(x.fast.months)], ['With extra: total interest', money(x.fast.interest)], ['SUB:Interest saved', money(x.stdInterest - x.fast.interest)], ['SUB:Time saved', dur(Math.max(0, o.term * 12 - x.fast.months))]);
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.bal, x.stdInterest]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal', 'Interest'], datasets: [{ data: data, backgroundColor: ['hsl(245, 60%, 80%)', 'hsl(245, 75%, 60%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['balance', 'rate', 'extra', 'lump'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeStudent, pmt, payoff };
