// Down Payment Calculator
let state = { chart: null };
function pmt(L, rate, years) { const i = rate / 1200, n = years * 12; return L <= 0 ? 0 : i === 0 ? L / n : L * i / (1 - Math.pow(1 + i, -n)); }
function computeDown(o) {
  const down = o.price * o.downPct / 100, loan = Math.max(0, o.price - down);
  const pi = pmt(loan, o.rate, o.term);
  const pmi = o.downPct < 20 ? loan * o.pmiRate / 100 / 12 : 0;
  const tax = o.price * o.taxRate / 100 / 12, ins = o.insurance / 12;
  const closing = o.price * o.closing / 100;
  const total = pi + pmi + tax + ins + o.hoa;
  const months = o.term * 12, interest = pi * months - loan;
  return { down: down, loan: loan, pi: pi, pmi: pmi, tax: tax, ins: ins, hoa: o.hoa, total: total, closing: closing, cash: down + closing, interest: interest };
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
  const o = { price: num('price'), downPct: Math.min(100, num('downPct')), rate: num('rate'), term: parseInt($('term').value, 10), taxRate: num('taxRate'), insurance: num('insurance'), hoa: num('hoa'), closing: num('closing'), pmiRate: num('pmiRate') };
  if (!(o.price > 0)) { showResults(false); return; }
  const x = computeDown(o);
  $('resultLabel').textContent = 'Down Payment (' + o.downPct + '%)';
  $('resultValueDisplay').textContent = money(x.down, 0);
  $('resultNote').textContent = 'Cash needed at closing: ' + money(x.cash, 0) + ' · Monthly payment: ' + money(x.total);
  const w = $('warnBox');
  if (o.downPct < 20 && o.downPct < 100) { w.style.display = 'block'; w.textContent = 'With less than 20% down you will likely pay PMI (about ' + money(x.pmi) + ' a month here). Putting down ' + money(o.price * 0.2, 0) + ' would remove it.'; } else w.style.display = 'none';
  const rows = [['Home price', money(o.price, 0)], ['Down payment', money(x.down, 0)], ['Loan amount', money(x.loan, 0)], ['Closing costs (' + o.closing + '%)', money(x.closing, 0)], ['SUB:Cash needed to close', money(x.cash, 0)],
    ['Principal and interest', money(x.pi)], ['PMI', money(x.pmi)], ['Property tax', money(x.tax)], ['Home insurance', money(x.ins)], ['HOA', money(x.hoa)], ['SUB:Total monthly payment', money(x.total)], ['Total interest over the loan', money(x.interest, 0)]];
  $('breakdownTableBody').innerHTML = rows.map(function (q) { return q[0].indexOf('SUB:') === 0 ? '<tr class="sub-row"><td>' + q[0].slice(4) + '</td><td>' + q[1] + '</td></tr>' : '<tr><td class="muted">' + q[0] + '</td><td>' + q[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([x.pi, x.pmi, x.tax, x.ins, x.hoa]);
}
function drawChart(data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut', data: { labels: ['Principal and interest', 'PMI', 'Property tax', 'Insurance', 'HOA'], datasets: [{ data: data, backgroundColor: ['hsl(245, 75%, 60%)', 'hsl(0, 70%, 62%)', 'hsl(35, 90%, 55%)', 'hsl(150, 55%, 42%)', 'hsl(215, 15%, 70%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw); } } } } } });
}
function clearForm() { ['price', 'downPct', 'rate', 'taxRate', 'insurance', 'hoa', 'closing', 'pmiRate'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeDown, pmt };
