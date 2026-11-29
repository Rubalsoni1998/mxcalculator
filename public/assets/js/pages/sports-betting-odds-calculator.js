// Sports Betting Odds and Parlay Calculator
let state = { chart: null };
function toDecimal(txt, fmt) {
  const s = String(txt || '').trim().replace(/−/g, '-'); if (!s) return null;
  if (fmt === 'us') { const n = parseFloat(s.replace('+', '')); if (!isFinite(n) || Math.abs(n) < 100) return NaN; return n > 0 ? 1 + n / 100 : 1 + 100 / Math.abs(n); }
  if (fmt === 'dec') { const n = parseFloat(s); return isFinite(n) && n > 1 ? n : NaN; }
  const m = /^(\d+(?:\.\d+)?)\s*[\/-]\s*(\d+(?:\.\d+)?)$/.exec(s); if (m && parseFloat(m[2]) > 0) return 1 + parseFloat(m[1]) / parseFloat(m[2]);
  const n = parseFloat(s); return isFinite(n) && n > 0 ? 1 + n : NaN;
}
function toAmerican(dec) { if (!isFinite(dec) || dec <= 1) return '–'; const v = dec >= 2 ? (dec - 1) * 100 : -100 / (dec - 1); return (v > 0 ? '+' : '−') + Math.round(Math.abs(v)); }
function toFraction(dec) { const x = dec - 1; for (let q = 1; q <= 100; q++) { const p = Math.round(x * q); if (p > 0 && Math.abs(p / q - x) < 0.005 / q + 1e-9 && Math.abs(p / q - x) < 0.0051) return p + '/' + q; } return x.toFixed(2) + '/1'; }
function computeBets(decs, stake) {
  const comb = decs.reduce(function (a, b) { return a * b; }, 1), payout = stake * comb;
  return { dec: comb, payout: payout, profit: payout - stake, prob: 1 / comb };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v) { return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function pct(p) { return (p * 100).toFixed(2) + '%'; }
function calculate() {
  const stake = parseFloat($('stake').value), fmt = $('fmt').value; if (!(stake > 0)) { showResults(false); return; }
  const decs = [], rows = []; let bad = null;
  for (let i = 1; i <= 6; i++) { const d = toDecimal($('l' + i).value, fmt); if (d === null) continue; if (isNaN(d)) { bad = 'Leg ' + i + ' odds are not valid for the chosen format.'; break; } decs.push(d); }
  if (bad) { showResults(true); $('resultLabel').textContent = 'Check your odds'; $('resultValueDisplay').textContent = '—'; $('resultNote').textContent = ''; $('warnBox').style.display = 'block'; $('warnBox').textContent = bad; $('breakdownTableBody').innerHTML = ''; return; }
  if (!decs.length) { showResults(false); return; }
  const r = computeBets(decs, stake), warn = $('warnBox');
  $('resultLabel').textContent = decs.length > 1 ? 'Parlay Payout (If All Legs Win)' : 'Total Payout (If the Bet Wins)';
  $('resultValueDisplay').textContent = money(r.payout);
  $('resultNote').textContent = 'Profit ' + money(r.profit) + ' · ' + toAmerican(r.dec) + ' (' + r.dec.toFixed(3) + ' decimal)';
  warn.style.display = 'block'; warn.textContent = decs.length > 1 ? 'A parlay loses if any leg loses. Combined implied win probability is ' + pct(r.prob) + '.' : 'Break-even win rate for these odds is ' + pct(r.prob) + '. Gambling involves risk: 1-800-GAMBLER.';
  decs.forEach(function (d, i) { rows.push(['Leg ' + (i + 1), toAmerican(d) + ' · ' + d.toFixed(3) + ' · ' + toFraction(d) + ' · ' + pct(1 / d)]); });
  rows.push(['SUB:' + (decs.length > 1 ? 'Parlay' : 'Bet') + ' odds', toAmerican(r.dec) + ' · ' + r.dec.toFixed(3) + ' decimal'], ['Stake', money(stake)], ['SUB:Profit if it wins', money(r.profit)], ['Total payout', money(r.payout)], ['Implied win probability (break-even rate)', pct(r.prob)]);
  const oppd = toDecimal($('opp').value, fmt === 'us' ? 'us' : fmt);
  if (oppd !== null && !isNaN(oppd) && decs.length) { const p1 = 1 / decs[0], p2 = 1 / oppd, hold = p1 + p2 - 1, fair = p1 / (p1 + p2);
    rows.push(['SUB:Sportsbook margin (leg 1)', pct(hold) + ' hold (' + pct(p1) + ' + ' + pct(p2) + ' = ' + pct(p1 + p2) + ')']); rows.push(['No-vig fair probability of leg 1', pct(fair)], ['No-vig fair odds of leg 1', toAmerican(1 / fair) + ' · ' + (1 / fair).toFixed(3) + ' decimal']); }
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  const labels = decs.map(function (d, i) { return 'Leg ' + (i + 1); }), data = decs.map(function (d) { return 1 / d * 100; });
  if (decs.length > 1) { labels.push('All legs'); data.push(r.prob * 100); }
  drawChart(labels, data);
}
function drawChart(labels, data) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(labels, data); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'bar', data: { labels: labels, datasets: [{ data: data, backgroundColor: data.map(function (_, i) { return i === data.length - 1 && data.length > 2 ? 'hsl(0, 70%, 60%)' : 'hsl(215, 70%, 45%)'; }), borderRadius: 6 }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false }, tooltip: { callbacks: { label: function (c) { return c.raw.toFixed(2) + '% implied probability'; } } } }, scales: { y: { min: 0, max: 100, ticks: { callback: function (v) { return v + '%'; } } } } } });
}
function clearForm() { ['l1', 'l2', 'l3', 'l4', 'l5', 'l6', 'opp', 'stake'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { toDecimal, toAmerican, toFraction, computeBets };
