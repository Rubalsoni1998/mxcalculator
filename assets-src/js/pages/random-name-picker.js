// Random Name Picker (spin the wheel). Secure randomness via crypto.getRandomValues with rejection sampling.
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
