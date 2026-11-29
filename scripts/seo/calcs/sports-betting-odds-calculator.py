from calc_builder import money, num, select, pair, text
def leg(i, v):
    return text(f'l{i}', f'Leg {i} Odds', v, 'Odds for this pick. Leave blank to skip. Use the format chosen above: American (-110, +150), decimal (1.91, 2.50) or fractional (10/11, 3/2).', 'blank = skip')
FORM = (
 pair(select('fmt', 'Odds Format', [('us', 'American (-110, +150)', True), ('dec', 'Decimal (1.91, 2.50)', False), ('frac', 'Fractional (10/11, 3/2)', False)], 'The format you will enter below.'),
      money('stake', 'Stake (Bet Amount)', 100, 'How much you plan to wager.', 10))
 + pair(leg(1, '-110'), leg(2, '+150')) + pair(leg(3, ''), leg(4, '')) + pair(leg(5, ''), leg(6, ''))
 + text('opp', 'Opposite-Side Odds for Leg 1 (optional)', '-110', 'Enter the odds on the other side of leg 1, for example the other team or the under, to see the sportsbook margin (vig) and the no-vig fair probability.', 'e.g. -110')
)
NOTE = 'One leg is a straight bet and two or more legs make a parlay. Legs are treated as independent, so same-game parlays with related legs may differ. For information only. Must be 21+ in most states. Problem gambling help: 1-800-GAMBLER.'
BODY = '''<h2>About the Sports Betting Odds Calculator</h2>
      <p>This sports betting odds calculator converts <strong>American, decimal and fractional odds</strong>, shows the <strong>implied probability</strong> behind them and works out the payout and profit on a straight bet or <strong>parlay</strong> of up to six legs. If you enter the odds on the opposite side of a bet, it also shows the sportsbook's <strong>margin (vig or juice)</strong> and the fair no-vig probability. It is an information tool: it does not predict outcomes or recommend bets. Updated November 27, 2026.</p>

      <h2>How Betting Odds Work</h2>
      <h3>American odds</h3>
      <ul>
        <li><strong>Negative odds (favorites):</strong> the amount you must bet to win $100. At −110 you bet $110 to win $100.</li>
        <li><strong>Positive odds (underdogs):</strong> the profit on a $100 bet. At +150 a $100 bet wins $150.</li>
      </ul>
      <p><code>Decimal odds = 1 + 100 ÷ |odds| (negative)</code> and <code>Decimal odds = 1 + odds ÷ 100 (positive)</code></p>
      <p><code>Implied probability = 1 ÷ decimal odds</code> and <code>Payout = stake × decimal odds</code> (profit = payout − stake).</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>American</th><th>Decimal</th><th>Fractional</th><th>Implied probability</th></tr></thead>
        <tbody>
          <tr><td>−200</td><td>1.50</td><td>1/2</td><td>66.67%</td></tr>
          <tr><td>−150</td><td>1.67</td><td>2/3</td><td>60.00%</td></tr>
          <tr><td>−110</td><td>1.91</td><td>10/11</td><td>52.38%</td></tr>
          <tr><td>+100</td><td>2.00</td><td>1/1</td><td>50.00%</td></tr>
          <tr><td>+150</td><td>2.50</td><td>3/2</td><td>40.00%</td></tr>
          <tr><td>+300</td><td>4.00</td><td>3/1</td><td>25.00%</td></tr>
        </tbody></table></div>

      <h2>How a Parlay Works</h2>
      <p>A parlay combines several bets into one. <strong>Every leg must win</strong> for the parlay to pay, and the decimal odds of the legs are multiplied together.</p>
      <div class="example">
        <p><strong>Example:</strong> A $100 parlay on a −110 leg and a +150 leg.</p>
        <p>Decimal odds are 1.9091 × 2.50 = 4.7727. The payout is <strong>$477.27</strong> and the profit is $377.27, which is about +377 in American odds. The implied probability that both legs win is 1 ÷ 4.7727 = <strong>20.95%</strong>.</p>
      </div>
      <p>Adding legs raises the payout but lowers the chance of winning quickly. Three −110 legs pay about +596, and the combined implied probability is only about 14.4%. Legs that are related, such as same-game parlays, are not independent, so books price them differently.</p>

      <h2>Understanding the Vig (Juice)</h2>
      <p>Sportsbooks build a margin into their odds. If both sides of a bet are −110, the implied probabilities are 52.38% + 52.38% = 104.76%. The extra 4.76% is the <strong>hold</strong>, and the no-vig probability of each side is 50%. To break even at −110 you must win about <strong>52.4%</strong> of your bets. Enter the opposite-side odds above to see the hold for any market.</p>

      <h2>Sports Betting Taxes in 2026</h2>
      <ul>
        <li>Gambling winnings are taxable income at the federal level and often at the state level.</li>
        <li>Sportsbooks report certain wins on Form W-2G, generally when winnings are $600 or more and at least 300 times the wager. The 2026 increase to $2,000 applies to slots, bingo, keno and similar games.</li>
        <li><strong>New in 2026:</strong> you can deduct only <strong>90% of gambling losses</strong>, and only up to your winnings, and only if you itemize. A bettor who wins $10,000 and loses $10,000 can deduct $9,000 and report $1,000 of taxable income.</li>
      </ul>
      <p>See the effect on your tax bill with the <a href="tax-calculator.html">federal income tax calculator</a>, work out chances with the <a href="percent-calculator.html">percentage calculator</a>, and compare to a fair draw with the <a href="coin-flip.html">coin flip</a> tool.</p>
      <h2>Responsible Gambling</h2>
      <p>Only bet what you can afford to lose, set limits and take breaks. You must be of legal age and in a state where sports betting is legal, which is 21 or older in most states. If gambling is causing problems for you or someone you know, call or text <strong>1-800-GAMBLER</strong>, the National Problem Gambling Helpline, which is free and available 24 hours a day.</p>'''
FAQS = [
 ('How do I convert American odds to decimal odds?', 'For positive odds, divide by 100 and add 1, so +150 is 2.50. For negative odds, divide 100 by the odds without the minus sign and add 1, so −110 is 1.91.'),
 ('What is implied probability in betting?', 'It is the chance of winning that the odds suggest, found as 1 divided by the decimal odds. At −110 it is 52.38%, and at +150 it is 40%.'),
 ('How is a parlay payout calculated?', 'Multiply the decimal odds of every leg together, then multiply by your stake. All legs must win, and one losing leg loses the whole parlay.'),
 ('What does the vig or juice mean?', 'It is the sportsbook margin built into the odds. Two −110 sides imply a total of 104.76%, so the hold is 4.76%. You must win about 52.4% of bets at −110 to break even.'),
 ('What are no-vig or fair odds?', 'No-vig odds remove the sportsbook margin by scaling both implied probabilities to add to 100%. At −110 on both sides the fair probability of each is 50%.'),
 ('Are gambling winnings taxable?', 'Yes. Gambling winnings are taxable income federally and in most states. From 2026 you can deduct only 90% of your gambling losses, up to your winnings, if you itemize.'),
 ('When does a sportsbook issue a W-2G?', 'Usually for sports bets when winnings are $600 or more and at least 300 times the wager. Some states and sportsbooks report at lower amounts, and you owe tax on winnings even without a form.'),
 ('Does this calculator tell me which bets to make?', 'No. It converts odds and does the math. It cannot predict results, and the sportsbook margin means that over time bettors lose on average.'),
]
SPEC = dict(
 meta_title='Sports Betting Odds & Parlay Calculator (2026)',
 desc='Convert American, decimal and fractional odds, find implied probability, parlay payout, and sportsbook vig. Free odds calculator with 2026 gambling tax rules.',
 h1='Sports Betting Odds & Parlay Calculator', sub='Odds converter, parlay payout, implied probability and vig',
 banner='Enter your stake and odds for up to six legs to see the payout, implied probability and parlay odds.',
 card_title='Bet Slip', placeholder='Enter your odds', chart_title='Win Probability by Leg',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('coin-flip','Coin Flip'),('percent-calculator','Percentage Calculator'),('tax-calculator','Federal Income Tax Calculator'),('lottery-tax-calculator','Lottery Tax Calculator'),('random-number-generator','Random Number Generator'),('percent-change-calculator','Percent Change Calculator')],
 sources=[('IRS: Topic 419 Gambling income and losses','https://www.irs.gov/taxtopics/tc419'),('IRS Instructions for Forms W-2G and 5754','https://www.irs.gov/instructions/iw2g'),('Public Law 119-21 (90% wagering loss limit)','https://www.congress.gov/bill/119th-congress/house-bill/1'),('National Council on Problem Gambling','https://www.ncpgambling.org/')],
 disclaimer='For information only. This calculator does not predict outcomes or recommend bets. Gambling involves risk and you must be of legal age in a jurisdiction where it is permitted. This is not tax or legal advice. Problem gambling help: 1-800-GAMBLER.',
 footer_tag='Sports Tool', home_label='Sports Betting Odds & Parlay Calculator', home_after='coin-flip',
 kw='sports betting odds calculator parlay payout implied probability american decimal fractional odds converter vig no-vig', hub='everyday-calculators', hub_after='coin-flip',
)
JS = r'''// Sports Betting Odds and Parlay Calculator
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
'''
