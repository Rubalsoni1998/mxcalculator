from calc_builder import num, select, pair
FORM = (
 '<div class="form-group"><label class="form-label" for="names">Names or Entries (one per line)</label>'
 '<textarea id="names" rows="9" spellcheck="false" placeholder="Type or paste names, one per line">Alex\nJordan\nTaylor\nMorgan\nCasey\nRiley\nJamie\nAvery</textarea></div>'
 + pair(num('count', 'Number of Winners', 1, 'How many different names to pick.', 1, 100, 1),
        select('remove', 'After Picking', [('keep', 'Keep winners on the list', True), ('remove', 'Remove winners from the list', False)], 'Remove winners to draw again without repeats, for example for raffles or taking turns.'))
)
NOTE = 'Names stay in your browser and are never uploaded. Picks use your device\'s cryptographically secure random number generator, so every entry has an equal chance. Add a name twice to give it two entries.'
BODY = '''<h2>About the Random Name Picker</h2>
      <p>This random name picker, also called a name wheel or <strong>spin the wheel</strong> tool, chooses one or more winners from a list in a fair and unbiased way. Paste or type your names, press <strong>Spin</strong> and watch the wheel stop on a winner. Use it for classroom cold-calling, giveaways and raffles, choosing who goes first, assigning chores, picking a restaurant, drawing a Secret Santa or deciding anything fairly. Updated November 27, 2026.</p>

      <h2>How to Use the Name Picker</h2>
      <ol>
        <li>Type or paste your names in the box, one per line. Commas also work.</li>
        <li>Choose how many winners you need.</li>
        <li>Choose whether winners should stay on the list or be removed after each draw.</li>
        <li>Press <strong>Spin the Wheel</strong>. The winners are shown beneath the wheel.</li>
      </ol>

      <h2>Is the Random Pick Really Fair?</h2>
      <p>Yes. The picker uses the browser's cryptographically secure random number generator (<code>crypto.getRandomValues</code>) rather than a simple pseudo-random formula. It also uses rejection sampling so that no entry is favored by rounding. The wheel animation is only for show: the winner is chosen first, and the wheel then lands on that name. Every entry has the same chance.</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Entries</th><th>Winners</th><th>Chance for each entry</th></tr></thead>
        <tbody>
          <tr><td>8</td><td>1</td><td>12.5%</td></tr>
          <tr><td>20</td><td>1</td><td>5%</td></tr>
          <tr><td>20</td><td>3</td><td>15%</td></tr>
          <tr><td>100</td><td>5</td><td>5%</td></tr>
        </tbody></table></div>
      <p><code>Chance of being picked = winners ÷ entries</code> (when winners are drawn without repeats). Listing a name twice doubles its chance.</p>

      <h2>Ways to Use a Random Name Picker</h2>
      <ul>
        <li><strong>Classrooms:</strong> call on students fairly, pick group leaders or choose presentation order.</li>
        <li><strong>Giveaways and raffles:</strong> draw a winner from comment authors or ticket holders and record the result.</li>
        <li><strong>Teams and games:</strong> decide who goes first, pick captains or assign roles.</li>
        <li><strong>Home and office:</strong> choose who does the dishes, who presents at the meeting or where to eat lunch.</li>
        <li><strong>Gift exchange:</strong> run the draw one name at a time with "remove winners" on to pair people without repeats.</li>
      </ul>

      <h2>Running a Fair Giveaway</h2>
      <p>If you draw a winner for a prize, share your rules in advance, include everyone who qualifies, and screenshot or screen-record the draw. Follow the rules of the platform you use and the laws where you live: in the United States a promotion that requires a purchase to enter, awards a prize and depends on chance can be treated as an illegal lottery, which is why free entry options are common. This tool does not provide legal advice.</p>
      <p>Need numbers instead of names? Try the <a href="random-number-generator.html">random number generator</a>, or settle a two-way decision with the <a href="coin-flip.html">coin flip</a>.</p>'''
FAQS = [
 ('How does the random name picker work?', 'It takes your list, uses a secure random number generator to select an entry, and then spins the wheel to land on that winner. Every entry has the same chance of being chosen.'),
 ('Is the name wheel truly random and fair?', 'Yes. It uses the browser cryptographic random generator with rejection sampling to avoid bias. The wheel animation only displays a result that was already chosen at random.'),
 ('Can I pick more than one winner?', 'Yes. Set the number of winners and the picker selects that many different entries at random.'),
 ('How do I avoid picking the same name twice?', 'Choose "Remove winners from the list" so that each winner is taken off the list after being picked. You can then spin again for the next prize or turn.'),
 ('How many names can I enter?', 'You can enter hundreds of names. The wheel shows labels for up to 30 entries to stay readable, and the winner list always shows the full result.'),
 ('Can I give one person a better chance?', 'Yes. Enter their name more than once. Each line is one entry, so a name that appears twice has double the chance.'),
 ('Are my names saved or shared?', 'No. Everything runs in your browser and your list is not uploaded or stored.'),
 ('Can I use it for a giveaway?', 'Yes, but follow your platform rules and local laws, publish your rules in advance, and keep a record of the draw. This tool does not provide legal advice.'),
]
SPEC = dict(
 meta_title='Random Name Picker: Spin the Wheel to Pick a Winner',
 desc='Free random name picker and spin the wheel. Paste names, pick one or many winners fairly, remove winners after each draw. Great for giveaways and classes.',
 h1='Random Name Picker', sub='Spin the wheel to pick a fair random winner',
 banner='Type or paste your list of names, then spin the wheel to pick one or more winners at random.',
 card_title='Your List', placeholder='Press Spin to pick a winner', chart_title='Name Wheel',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('random-number-generator','Random Number Generator'),('coin-flip','Coin Flip'),('word-counter','Word Counter'),('countdown-calculator','Countdown Timer'),('percent-calculator','Percentage Calculator'),('age-calculator','Age Calculator')],
 sources=[('MDN Web Docs: Crypto.getRandomValues()','https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues'),('W3C Web Cryptography API','https://www.w3.org/TR/WebCryptoAPI/'),('FTC: Prizes, sweepstakes and lotteries','https://consumer.ftc.gov/articles/prize-scams'),('NIST: Random number generation','https://csrc.nist.gov/projects/random-bit-generation')],
 disclaimer='For fun and general decisions. If you run a giveaway or raffle, you are responsible for following platform rules and local laws. This is not legal advice.',
 footer_tag='Everyday Tool', home_label='Random Name Picker (Wheel)', home_after='random-number-generator',
 kw='random name picker wheel spin the wheel giveaway winner raffle random selector classroom', hub='everyday-calculators', hub_after='random-number-generator',
 btn='Spin the Wheel', clear='Reset',
)
JS = r'''// Random Name Picker (spin the wheel). Secure randomness via crypto.getRandomValues with rejection sampling.
let state = { angle: 0, anim: null };
function rnd(n) {
  if (n <= 0) return 0;
  const g = (typeof crypto !== 'undefined' && crypto.getRandomValues) ? crypto : null;
  if (!g) return Math.floor(Math.random() * n);
  const max = Math.floor(4294967296 / n) * n, a = new Uint32Array(1);
  do { g.getRandomValues(a); } while (a[0] >= max);
  return a[0] % n;
}
function parseNames(text) { return text.split(/\r?\n|,/).map(function (s) { return s.trim(); }).filter(function (s) { return s.length; }); }
function pickWinners(names, k) {
  const pool = names.map(function (n, i) { return i; }), out = [];
  for (let i = 0; i < k && pool.length; i++) { const j = rnd(pool.length); out.push(pool.splice(j, 1)[0]); }
  return out;
}
function $(id) { return document.getElementById(id); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
function drawWheel(names, angle) {
  const c = $('mainChart'), box = c.parentElement, dpr = window.devicePixelRatio || 1, w = Math.max(240, box.clientWidth || 300), h = Math.max(240, box.clientHeight || 300), s = Math.min(w, h);
  if (c.width !== Math.round(w * dpr)) { c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); c.style.width = w + 'px'; c.style.height = h + 'px'; }
  const ctx = c.getContext('2d'); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, w, h);
  const cx = w / 2, cy = h / 2 + 6, r = s / 2 - 22, n = names.length, a = 2 * Math.PI / n;
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(angle);
  for (let i = 0; i < n; i++) {
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r, i * a, (i + 1) * a); ctx.closePath(); ctx.fillStyle = 'hsl(' + Math.round(i * 360 / n) + ', 65%, ' + (i % 2 ? '58%' : '50%') + ')'; ctx.fill();
    if (n <= 30) { ctx.save(); ctx.rotate((i + 0.5) * a); ctx.textAlign = 'right'; ctx.fillStyle = '#fff'; ctx.font = '600 ' + Math.max(10, Math.min(16, r * a * 0.55)) + 'px system-ui, sans-serif';
      let t = names[i]; if (t.length > 16) t = t.slice(0, 15) + '…'; ctx.fillText(t, r - 12, Math.max(4, Math.min(16, r * a * 0.55)) * 0.35); ctx.restore(); }
  }
  ctx.restore();
  ctx.beginPath(); ctx.arc(cx, cy, 14, 0, 2 * Math.PI); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx - 12, cy - r - 14); ctx.lineTo(cx + 12, cy - r - 14); ctx.lineTo(cx, cy - r + 8); ctx.closePath(); ctx.fillStyle = '#1f2937'; ctx.fill();
}
function calculate() {
  let names = parseNames($('names').value);
  if (names.length < 2) { showResults(true); $('resultLabel').textContent = 'Add more names'; $('resultValueDisplay').textContent = '—'; $('resultNote').textContent = ''; $('warnBox').style.display = 'block'; $('warnBox').textContent = 'Enter at least two names, one per line.'; $('breakdownTableBody').innerHTML = ''; return; }
  const k = Math.max(1, Math.min(names.length, parseInt($('count').value, 10) || 1)), picks = pickWinners(names, k), first = picks[0], n = names.length, a = 2 * Math.PI / n;
  $('warnBox').style.display = 'none'; showResults(true);
  $('resultLabel').textContent = k > 1 ? 'Winners' : 'Winner'; $('resultValueDisplay').textContent = 'Spinning…'; $('resultNote').textContent = '';
  $('breakdownTableBody').innerHTML = '';
  const final = -Math.PI / 2 - (first + 0.5 + (rnd(60) - 30) / 100) * a, start = state.angle % (2 * Math.PI), spins = 5 * 2 * Math.PI;
  let target = final; while (target > start) target -= 2 * Math.PI; target -= spins;
  const dur = 3600, t0 = performance.now(); if (state.anim) cancelAnimationFrame(state.anim);
  function frame(now) {
    const p = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - p, 4); state.angle = start + (target - start) * e; drawWheel(names, state.angle);
    if (p < 1) state.anim = requestAnimationFrame(frame); else finish();
  }
  function finish() {
    const winners = picks.map(function (i) { return names[i]; });
    $('resultValueDisplay').textContent = winners[0]; $('resultValueDisplay').style.fontSize = winners[0].length > 18 ? '1.4rem' : '';
    $('resultNote').textContent = k > 1 ? k + ' winners picked from ' + n + ' entries' : 'Picked from ' + n + ' entries · each had a ' + (100 / n).toFixed(n > 20 ? 2 : 1) + '% chance';
    let rows = winners.map(function (w, i) { return '<tr' + (i === 0 ? ' class="sub-row"' : '') + '><td>' + (k > 1 ? 'Winner ' + (i + 1) : 'Winner') + '</td><td>' + esc(w) + '</td></tr>'; }).join('');
    rows += '<tr><td class="muted">Entries in the draw</td><td>' + n + '</td></tr><tr><td class="muted">Chance for each entry</td><td>' + (k / n * 100).toFixed(2) + '%</td></tr>';
    $('breakdownTableBody').innerHTML = rows;
    if ($('remove').value === 'remove') { const gone = {}; picks.forEach(function (i) { gone[i] = 1; }); $('names').value = names.filter(function (x, i) { return !gone[i]; }).join('\n'); $('resultNote').textContent += ' · removed from the list'; names = names.filter(function (x, i) { return !gone[i]; }); if (names.length >= 2) drawWheel(names, 0); }
  }
  state.anim = requestAnimationFrame(frame);
}
function clearForm() { $('names').value = ''; showResults(false); }
if (typeof module !== 'undefined') module.exports = { rnd, parseNames, pickWinners };
'''
