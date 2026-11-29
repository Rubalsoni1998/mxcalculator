// Crypto Profit Calculator (US federal tax, tax year 2026)
// Sources: IRS Rev. Proc. 2025-32 (brackets, 0/15/20% thresholds), IRC 1411 (3.8% NIIT). Crypto is property for tax purposes.
let state = { chart: null };
const ORD_LIMITS = { single: [12400, 50400, 105700, 201775, 256225, 640600], mfj: [24800, 100800, 211400, 403550, 512450, 768700], mfs: [12400, 50400, 105700, 201775, 256225, 384350], hoh: [17700, 67450, 105700, 201750, 256200, 640600] };
const ORD_RATES = [.10, .12, .22, .24, .32, .35, .37];
const LTCG = { single: [49450, 545500], mfj: [98900, 613700], mfs: [49450, 306850], hoh: [66200, 579600] };
const NIIT_THRESHOLD = { single: 200000, mfj: 250000, mfs: 125000, hoh: 200000 };

function ordTax(inc, status) {
  const lim = ORD_LIMITS[status]; let tax = 0, prev = 0;
  for (let i = 0; i < lim.length; i++) { if (inc > lim[i]) { tax += (lim[i] - prev) * ORD_RATES[i]; prev = lim[i]; } else return tax + (inc - prev) * ORD_RATES[i]; }
  return tax + (inc - prev) * ORD_RATES[6];
}
function ltTax(other, gain, status) {      // gain stacked on top of other taxable income
  const z = LTCG[status][0], f = LTCG[status][1], top = other + gain;
  const in0 = Math.max(0, Math.min(top, z) - other);
  const in15 = Math.max(0, Math.min(top, f) - Math.max(other, z));
  const in20 = Math.max(0, top - Math.max(other, f));
  return in15 * .15 + in20 * .20;
}
function computeCrypto(o) {
  const feeR = o.fees / 100;
  const coins = o.buyPrice > 0 ? o.invest * (1 - feeR) / o.buyPrice : 0;
  const gross = coins * o.sellPrice, sellFee = gross * feeR, proceeds = gross - sellFee;
  const gain = proceeds - o.invest;
  const roi = o.invest > 0 ? gain / o.invest * 100 : 0;
  let tax = 0, niit = 0;
  if (gain > 0) {
    tax = o.holding === 'long' ? ltTax(o.otherIncome, gain, o.status) : ordTax(o.otherIncome + gain, o.status) - ordTax(o.otherIncome, o.status);
    niit = Math.min(gain, Math.max(0, o.otherIncome + gain - NIIT_THRESHOLD[o.status])) * .038;
  }
  const breakEven = (1 - feeR) > 0 && coins > 0 ? o.invest / (coins * (1 - feeR)) : 0;
  return { coins: coins, gross: gross, sellFee: sellFee, proceeds: proceeds, gain: gain, roi: roi, tax: tax, niit: niit, after: gain - tax - niit, breakEven: breakEven, buyFee: o.invest * feeR };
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

function calculate() {
  const invest = parseFloat($('invest').value), buy = parseFloat($('buyPrice').value), sell = parseFloat($('sellPrice').value);
  if (!(invest > 0) || !(buy > 0) || !(sell >= 0)) { showResults(false); return; }
  const o = { invest: invest, buyPrice: buy, sellPrice: sell, fees: Math.min(10, val('fees')), holding: $('holding').value, status: $('filingStatus').value, otherIncome: val('otherIncome') };
  const r = computeCrypto(o);
  $('resultLabel').textContent = r.gain >= 0 ? 'Profit After Fees (Before Tax)' : 'Loss After Fees';
  $('resultValueDisplay').textContent = (r.gain < 0 ? '−' : '') + money(Math.abs(r.gain), 2);
  $('resultNote').textContent = 'ROI ' + r.roi.toFixed(2) + '%' + (r.gain > 0 ? ' · after-tax profit ' + money(r.after, 2) : '');
  const warn = $('warnBox');
  if (r.gain < 0) { warn.style.display = 'block'; warn.textContent = 'A capital loss can offset other gains, and up to $3,000 a year of net losses can offset ordinary income. Unused losses carry forward.'; }
  else if (o.holding === 'short') { warn.style.display = 'block'; warn.textContent = 'Short-term gains are taxed as ordinary income. Holding for more than one year could cut the federal tax to ' + money(ltTax(o.otherIncome, r.gain, o.status) + r.niit, 0) + '.'; }
  else warn.style.display = 'none';
  const rows = [
    ['Coins bought', r.coins.toLocaleString('en-US', { maximumFractionDigits: 8 })], ['Purchase fee', money(r.buyFee)],
    ['Gross sale value', money(r.gross)], ['Sale fee', '− ' + money(r.sellFee)], ['Net proceeds', money(r.proceeds)], ['Cost basis (amount invested)', money(o.invest)],
    ['SUB:Gain or loss', (r.gain < 0 ? '− ' : '') + money(Math.abs(r.gain))], ['Return on investment', r.roi.toFixed(2) + '%'],
    ['Federal income tax on gain (' + (o.holding === 'long' ? 'long-term' : 'short-term') + ')', money(r.tax)], ['Net Investment Income Tax (3.8%)', money(r.niit)],
    ['SUB:After-tax profit', money(r.after)], ['Break-even sell price per coin', money(r.breakEven)]
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart(o.invest, Math.max(0, r.after), r.tax + r.niit, r.sellFee, r.gain < 0 ? Math.abs(r.gain) : 0);
}
function drawChart(cost, after, tax, fee, loss) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(cost, after, tax, fee, loss); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut',
    data: { labels: ['Your original investment', 'After-tax profit', 'Tax', 'Sale fee'], datasets: [{ data: [Math.max(0, cost - loss), after, tax, fee], backgroundColor: ['hsl(215, 15%, 70%)', 'hsl(150, 55%, 42%)', 'hsl(0, 70%, 62%)', 'hsl(35, 90%, 55%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw, 0); } } } } } });
}
function clearForm() { ['invest', 'buyPrice', 'sellPrice', 'fees', 'otherIncome'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeCrypto };
