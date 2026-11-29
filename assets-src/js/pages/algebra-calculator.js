// Algebra Calculator: solve, factor, expand, evaluate (one variable x)
let state = { chart: null };
// ===== Shared math engine: parser, simplifier, differentiation, integration, polynomials, roots =====
const FNS = ['asin', 'acos', 'atan', 'sinh', 'cosh', 'tanh', 'sqrt', 'cbrt', 'sin', 'cos', 'tan', 'sec', 'csc', 'cot', 'exp', 'abs', 'ln', 'log'];
function tokenize(src) {
  const s = src.replace(/\s+/g, '').replace(/[−–]/g, '-').replace(/[×·]/g, '*').replace(/÷/g, '/').replace(/\*\*/g, '^').replace(/π/g, 'pi'), out = [];
  let i = 0;
  while (i < s.length) {
    const c = s[i];
    let m = /^(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?/.exec(s.slice(i));
    if (m) { out.push({ k: 'num', v: parseFloat(m[0]) }); i += m[0].length; continue; }
    m = /^[A-Za-z]+/.exec(s.slice(i));
    if (m) {
      let w = m[0].toLowerCase(); i += m[0].length;
      while (w.length) {
        const f = FNS.find(function (n) { return w.indexOf(n) === 0; });
        if (f) { out.push({ k: 'fn', v: f }); w = w.slice(f.length); }
        else if (w.indexOf('pi') === 0) { out.push({ k: 'num', v: Math.PI, c: 'pi' }); w = w.slice(2); }
        else { out.push({ k: 'id', v: w[0] }); w = w.slice(1); }
      }
      continue;
    }
    if ('+-*/^(),='.indexOf(c) >= 0) { out.push({ k: 'op', v: c }); i++; continue; }
    throw new Error('Unexpected character "' + c + '"');
  }
  return out;
}
const N = function (v) { return { t: 'num', v: v }; }, V = function (n) { return { t: 'var', n: n }; };
const B = function (o, a, b) { return { t: 'op', o: o, a: a, b: b }; }, NEG = function (a) { return { t: 'neg', a: a }; }, F = function (n, a) { return { t: 'fn', n: n, a: a }; };
function parse(src) {
  const T = tokenize(src); let p = 0;
  const peek = function () { return T[p]; }, isOp = function (v) { return T[p] && T[p].k === 'op' && T[p].v === v; };
  function expr() { let l = term(); while (isOp('+') || isOp('-')) { const o = T[p++].v; l = B(o, l, term()); } return l; }
  function term() {
    let l = unary();
    for (;;) {
      if (isOp('*') || isOp('/')) { const o = T[p++].v; l = B(o, l, unary()); }
      else if (T[p] && (T[p].k === 'num' || T[p].k === 'id' || T[p].k === 'fn' || (T[p].k === 'op' && T[p].v === '('))) l = B('*', l, unary());
      else return l;
    }
  }
  function unary() { if (isOp('-')) { p++; return NEG(unary()); } if (isOp('+')) { p++; return unary(); } return power(); }
  function power() { const b = primary(); if (isOp('^')) { p++; const ex = unary(); if (b.t === 'num' && b.c === 'e') return F('exp', ex); return B('^', b, ex); } return b; }
  function primary() {
    const t = T[p++];
    if (!t) throw new Error('Expression ended unexpectedly');
    if (t.k === 'num') return N(t.v);
    if (t.k === 'id') { if (t.v === 'e') return { t: 'num', v: Math.E, c: 'e' }; return V(t.v); }
    if (t.k === 'fn') {
      if (isOp('(')) { p++; const a = expr(); if (!isOp(')')) throw new Error('Missing )'); p++; if (isOp('^')) { p++; return B('^', F(t.v, a), unary()); } return F(t.v, a); }
      const a = power(); return F(t.v, a);
    }
    if (t.k === 'op' && t.v === '(') { const a = expr(); if (!isOp(')')) throw new Error('Missing )'); p++; return a; }
    throw new Error('Unexpected "' + t.v + '"');
  }
  const r = expr();
  if (p < T.length) throw new Error('Unexpected "' + T[p].v + '"');
  return r;
}
function evalN(n, x) {
  switch (n.t) {
    case 'num': return n.v;
    case 'var': if (n.n === 'x') return x; throw new Error('Unknown symbol "' + n.n + '". Use x as the variable.');
    case 'neg': return -evalN(n.a, x);
    case 'op': { const a = evalN(n.a, x), b = evalN(n.b, x); return n.o === '+' ? a + b : n.o === '-' ? a - b : n.o === '*' ? a * b : n.o === '/' ? a / b : (a < 0 && Math.abs(b) < 1 && b !== 0 && Math.abs(1 / b - Math.round(1 / b)) < 1e-9 && Math.round(1 / b) % 2 !== 0 ? -Math.pow(-a, b) : Math.pow(a, b)); }
    case 'fn': { const a = evalN(n.a, x); switch (n.n) {
      case 'sin': return Math.sin(a); case 'cos': return Math.cos(a); case 'tan': return Math.tan(a); case 'sec': return 1 / Math.cos(a); case 'csc': return 1 / Math.sin(a); case 'cot': return 1 / Math.tan(a);
      case 'asin': return Math.asin(a); case 'acos': return Math.acos(a); case 'atan': return Math.atan(a); case 'sinh': return Math.sinh(a); case 'cosh': return Math.cosh(a); case 'tanh': return Math.tanh(a);
      case 'exp': return Math.exp(a); case 'ln': return Math.log(a); case 'log': return Math.log10(a); case 'sqrt': return Math.sqrt(a); case 'cbrt': return Math.cbrt(a); case 'abs': return Math.abs(a); } }
  }
  throw new Error('Cannot evaluate');
}
function hasX(n) { return n.t === 'var' ? n.n === 'x' : n.t === 'num' ? false : n.t === 'neg' || n.t === 'fn' ? hasX(n.a) : hasX(n.a) || hasX(n.b); }
// ---- printing ----
function frac(v) { if (Number.isInteger(v)) return null; for (let q = 2; q <= 120; q++) { const p = Math.round(v * q); if (Math.abs(p / q - v) < 1e-9) return [p, q]; } return null; }
function numStr(v) { if (Number.isInteger(v)) return String(v); const f = frac(v); if (f) return f[0] + '/' + f[1]; return String(parseFloat(v.toFixed(6))); }
function prec(n) { return n.t === 'op' ? (n.o === '+' || n.o === '-' ? 1 : n.o === '*' || n.o === '/' ? 2 : 4) : n.t === 'neg' ? 3 : n.t === 'num' && (v => v < 0 || frac(v))(n.v) ? 3 : 5; }
function str(n) {
  switch (n.t) {
    case 'num': return n.c === 'pi' ? 'π' : n.c === 'e' ? 'e' : numStr(n.v);
    case 'var': return n.n;
    case 'neg': return '-' + par(n.a, 2);
    case 'fn': if (n.n === 'exp') return 'e^' + (n.a.t === 'var' || (n.a.t === 'num' && n.a.v >= 0 && Number.isInteger(n.a.v)) ? str(n.a) : '(' + str(n.a) + ')'); if (n.n === 'abs') return '|' + str(n.a) + '|'; return n.n + '(' + str(n.a) + ')';
    case 'op': {
      const o = n.o;
      if (o === '+') return str(n.a) + ' + ' + str(n.b);
      if (o === '-') return str(n.a) + ' - ' + par(n.b, 2);
      if (o === '/') return par(n.a, 2) + '/' + par(n.b, 4);
      if (o === '^') return par(n.a, 5) + '^' + par(n.b, 5);
      if (n.a.t === 'num') {
        const f = frac(n.a.v), rs = par(n.b, 2);
        if (f) { const p = f[0]; return (p === 1 ? '' : p === -1 ? '-' : p + (/^\d/.test(rs) ? '*' : '')) + rs + '/' + f[1]; }
        return (n.a.v === -1 ? '-' : numStr(n.a.v) + (/^\d/.test(rs) ? '*' : '')) + rs;
      }
      return par(n.a, 2) + '*' + par(n.b, 3);
    }
  }
}
function par(n, p) { const s = str(n); return prec(n) < p ? '(' + s + ')' : s; }
// ---- simplification ----
function same(a, b) { return str(a) === str(b); }
function termParts(n) { if (n.t === 'neg') { const r = termParts(n.a); return [-r[0], r[1]]; } if (n.t === 'num') return [n.v, null]; if (n.t === 'op' && n.o === '*' && n.a.t === 'num') return [n.a.v, n.b]; return [1, n]; }
function flatten(n, sign, out) { if (n.t === 'op' && n.o === '+') { flatten(n.a, sign, out); flatten(n.b, sign, out); } else if (n.t === 'op' && n.o === '-') { flatten(n.a, sign, out); flatten(n.b, -sign, out); } else if (n.t === 'neg') flatten(n.a, -sign, out); else out.push([sign, n]); }
function collect(n) {
  const items = []; flatten(n, 1, items);
  const order = [], map = {}; let konst = 0;
  items.forEach(function (it) { const pr = termParts(it[1]), c = it[0] * pr[0]; if (!pr[1]) { konst += c; return; } const k = str(pr[1]); if (!(k in map)) { map[k] = { c: 0, n: pr[1] }; order.push(k); } map[k].c += c; });
  let res = null;
  order.forEach(function (k) { const c = map[k].c; if (Math.abs(c) < 1e-12) return; const t = c === 1 ? map[k].n : c === -1 ? NEG(map[k].n) : B('*', N(Math.abs(c)), map[k].n); const neg = c < 0 && c !== -1;
    if (res === null) res = neg ? NEG(t) : t; else res = (c < 0) ? B('-', res, c === -1 ? map[k].n : t) : B('+', res, t); });
  if (Math.abs(konst) > 1e-12) { if (res === null) res = N(konst); else res = konst < 0 ? B('-', res, N(-konst)) : B('+', res, N(konst)); }
  return res === null ? N(0) : res;
}
function factors(n, f, sign) {
  if (n.t === 'op' && n.o === '*') { factors(n.a, f, sign); factors(n.b, f, sign); }
  else if (n.t === 'op' && n.o === '/') { factors(n.a, f, sign); factors(n.b, f, -sign); }
  else if (n.t === 'num' && !n.c) f.coef *= sign > 0 ? n.v : 1 / n.v;
  else if (n.t === 'neg') { f.coef *= -1; factors(n.a, f, sign); }
  else { let base = n, e = 1; if (n.t === 'op' && n.o === '^' && n.b.t === 'num') { base = n.a; e = n.b.v; } const k = str(base); if (!f.m[k]) { f.m[k] = { b: base, e: 0 }; f.o.push(k); } f.m[k].e += sign * e; }
}
function cancelDiv(a, b) {
  const f = { coef: 1, m: {}, o: [] }; factors(a, f, 1); factors(b, f, -1);
  let num = null, den = null; f.o.forEach(function (k) { const e = f.m[k].e; if (Math.abs(e) < 1e-12) return; const base = f.m[k].b, t = Math.abs(e) === 1 ? base : B('^', base, N(Math.abs(e))); if (e > 0) num = num ? B('*', num, t) : t; else den = den ? B('*', den, t) : t; });
  let c = f.coef, p = c, q = 1; const fr = frac(Math.abs(c)); if (fr) { p = Math.sign(c) * fr[0]; q = fr[1]; }
  let top = num ? (p === 1 ? num : p === -1 ? NEG(num) : B('*', N(p), num)) : N(p); const bot = den ? (q === 1 ? den : B('*', N(q), den)) : N(q);
  return bot.t === 'num' && bot.v === 1 ? top : B('/', top, bot);
}
function simp1(n) {
  switch (n.t) {
    case 'num': case 'var': return n;
    case 'neg': { const a = simp1(n.a); if (a.t === 'num') return N(-a.v); if (a.t === 'neg') return a.a; return NEG(a); }
    case 'fn': { const a = simp1(n.a); if (a.t === 'num' && !a.c) { const v = evalN(F(n.n, a), 0); if (isFinite(v) && (Number.isInteger(v) || n.n === 'sqrt' && false)) return N(v); } if (n.n === 'exp' && a.t === 'fn' && a.n === 'ln') return a.a; if (n.n === 'ln' && a.t === 'fn' && a.n === 'exp') return a.a; if (n.n === 'ln' && a.t === 'num' && a.c === 'e') return N(1); return F(n.n, a); }
    case 'op': {
      const a = simp1(n.a), b = simp1(n.b), o = n.o;
      if (o === '+' || o === '-') return collect(B(o, a, b));
      if (a.t === 'num' && b.t === 'num' && !a.c && !b.c) { const v = evalN(B(o, a, b), 0); if (isFinite(v) && (o !== '/' || Number.isInteger(v) || frac(v)) && (o !== '^' || Number.isInteger(v) || frac(v))) return N(v); }
      if (o === '*') {
        if ((a.t === 'num' && a.v === 0) || (b.t === 'num' && b.v === 0)) return N(0);
        if (a.t === 'num' && a.v === 1) return b; if (b.t === 'num' && b.v === 1) return a;
        if (a.t === 'num' && a.v === -1) return NEG(b); if (b.t === 'num' && b.v === -1) return NEG(a);
        if (b.t === 'num' && a.t !== 'num') return simp1(B('*', b, a));
        if (a.t === 'neg') return NEG(simp1(B('*', a.a, b))); if (b.t === 'neg') return NEG(simp1(B('*', a, b.a)));
        if (a.t === 'num' && b.t === 'op' && b.o === '*' && b.a.t === 'num') return simp1(B('*', N(a.v * b.a.v), b.b));
        if (a.t === 'num' && b.t === 'op' && b.o === '/') return simp1(B('/', B('*', a, b.a), b.b));
        if (b.t === 'op' && b.o === '*' && b.a.t === 'num' && a.t !== 'num') return simp1(B('*', b.a, B('*', a, b.b)));
        if (a.t === 'op' && a.o === '*' && a.a.t === 'num') return simp1(B('*', a.a, B('*', a.b, b)));
        if (a.t === 'op' && a.o === '/' && a.a.t === 'num' && b.t !== 'num') return simp1(B('/', B('*', a.a, b), a.b));
        if (same(a, b)) return B('^', a, N(2));
        if (a.t === 'op' && a.o === '^' && same(a.a, b) && a.b.t === 'num') return simp1(B('^', b, N(a.b.v + 1)));
        if (b.t === 'op' && b.o === '^' && same(b.a, a) && b.b.t === 'num') return simp1(B('^', a, N(b.b.v + 1)));
        return B('*', a, b);
      }
      if (o === '/') {
        if (a.t === 'num' && a.v === 0) return N(0); if (b.t === 'num' && b.v === 1) return a; if (b.t === 'num' && b.v === -1) return NEG(a);
        if (same(a, b)) return N(1);
        if (!(a.t === 'num' && b.t === 'num') && (a.t === 'op' || b.t === 'op' || a.t === 'neg')) { const cd = cancelDiv(a, b); if (str(cd) !== str(B('/', a, b))) return cd; }
        if (a.t === 'neg') return NEG(simp1(B('/', a.a, b)));
        if (b.t === 'num' && a.t === 'op' && a.o === '*' && a.a.t === 'num') return simp1(B('*', N(a.a.v / b.v), a.b));
        if (b.t === 'num' && a.t !== 'num') return simp1(B('*', N(1 / b.v), a));
        return B('/', a, b);
      }
      if (o === '^') {
        if (b.t === 'num' && b.v === 1) return a; if (b.t === 'num' && b.v === 0) return N(1); if (a.t === 'num' && a.v === 1) return N(1);
        if (a.t === 'op' && a.o === '^' && a.b.t === 'num' && b.t === 'num') return simp1(B('^', a.a, N(a.b.v * b.v)));
        return B('^', a, b);
      }
    }
  }
  return n;
}
function simplify(n) { let s = str(n), cur = n; for (let i = 0; i < 8; i++) { cur = simp1(cur); const t = str(cur); if (t === s) break; s = t; } return cur; }
// ---- differentiation ----
function d(n) {
  switch (n.t) {
    case 'num': return N(0);
    case 'var': return N(n.n === 'x' ? 1 : 0);
    case 'neg': return NEG(d(n.a));
    case 'op': {
      const a = n.a, b = n.b, da = d(a), db = d(b);
      if (n.o === '+') return B('+', da, db); if (n.o === '-') return B('-', da, db);
      if (n.o === '*') return B('+', B('*', da, b), B('*', a, db));
      if (n.o === '/') return B('/', B('-', B('*', da, b), B('*', a, db)), B('^', b, N(2)));
      if (!hasX(b)) return B('*', B('*', b, B('^', a, B('-', b, N(1)))), da);
      if (!hasX(a)) return B('*', B('*', n, F('ln', a)), db);
      return B('*', n, B('+', B('*', db, F('ln', a)), B('/', B('*', b, da), a)));
    }
    case 'fn': {
      const a = n.a, da = d(a); let o;
      switch (n.n) {
        case 'sin': o = F('cos', a); break; case 'cos': o = NEG(F('sin', a)); break; case 'tan': o = B('^', F('sec', a), N(2)); break;
        case 'sec': o = B('*', F('sec', a), F('tan', a)); break; case 'csc': o = NEG(B('*', F('csc', a), F('cot', a))); break; case 'cot': o = NEG(B('^', F('csc', a), N(2))); break;
        case 'asin': o = B('/', N(1), F('sqrt', B('-', N(1), B('^', a, N(2))))); break; case 'acos': o = NEG(B('/', N(1), F('sqrt', B('-', N(1), B('^', a, N(2)))))); break;
        case 'atan': o = B('/', N(1), B('+', N(1), B('^', a, N(2)))); break;
        case 'sinh': o = F('cosh', a); break; case 'cosh': o = F('sinh', a); break; case 'tanh': o = B('-', N(1), B('^', F('tanh', a), N(2))); break;
        case 'exp': o = n; break; case 'ln': o = B('/', N(1), a); break; case 'log': o = B('/', N(1), B('*', a, N(Math.LN10))); break;
        case 'sqrt': o = B('/', N(1), B('*', N(2), n)); break; case 'cbrt': o = B('/', N(1), B('*', N(3), B('^', a, N(2 / 3)))); break;
        case 'abs': o = B('/', a, n); break;
      }
      return B('*', o, da);
    }
  }
}
function derivative(n, order) { let cur = n; for (let i = 0; i < (order || 1); i++) cur = simplify(d(cur)); return cur; }
// ---- polynomials ----
function gauss(A, b) { const n = b.length; for (let i = 0; i < n; i++) { let m = i; for (let r = i + 1; r < n; r++) if (Math.abs(A[r][i]) > Math.abs(A[m][i])) m = r; [A[i], A[m]] = [A[m], A[i]]; [b[i], b[m]] = [b[m], b[i]];
  for (let r = i + 1; r < n; r++) { const f = A[r][i] / A[i][i]; for (let c = i; c < n; c++) A[r][c] -= f * A[i][c]; b[r] -= f * b[i]; } }
  const x = new Array(n).fill(0); for (let i = n - 1; i >= 0; i--) { let s = b[i]; for (let c = i + 1; c < n; c++) s -= A[i][c] * x[c]; x[i] = s / A[i][i]; } return x; }
function snap(v) { const r = Math.round(v * 1e8) / 1e8; for (let q = 1; q <= 360; q++) { const p = Math.round(r * q); if (Math.abs(p / q - r) < 1e-7) return p / q; } return r; }
function polyCoeffs(n, maxDeg) {      // returns coefficient array (index = power) or null when not a polynomial in x
  maxDeg = maxDeg || 8; const xs = []; for (let i = 0; i <= maxDeg; i++) xs.push(i - 3);
  let ys; try { ys = xs.map(function (x) { return evalN(n, x); }); } catch (e) { return null; }
  if (ys.some(function (y) { return !isFinite(y); })) return null;
  const A = xs.map(function (x) { return xs.map(function (_, k) { return Math.pow(x, k); }); });
  const c = gauss(A, ys.slice()); const scale = Math.max(1, ...c.map(Math.abs));
  const co = c.map(function (v) { return Math.abs(v) < 1e-7 * scale ? 0 : snap(v); }); while (co.length > 1 && co[co.length - 1] === 0) co.pop();
  for (const t of [-7.3, -1.7, 0.37, 2.9, 5.1, 11.3]) { let ev; try { ev = evalN(n, t); } catch (e) { return null; } let pv = 0; for (let k = co.length - 1; k >= 0; k--) pv = pv * t + co[k]; if (!isFinite(ev) || Math.abs(ev - pv) > 1e-6 * Math.max(1, Math.abs(ev))) return null; }
  return co;
}
function polyStr(co) {
  let s = ''; for (let k = co.length - 1; k >= 0; k--) { const c = co[k]; if (c === 0 && co.length > 1) continue; const a = Math.abs(c), fa = frac(a), cs = fa ? fa[0] + '/' + fa[1] : numStr(a);
    let body = k === 0 ? cs : (a === 1 ? '' : (fa ? '(' + cs + ')' : cs)) + 'x' + (k > 1 ? '^' + k : '');
    s += (s === '' ? (c < 0 ? '-' : '') : (c < 0 ? ' - ' : ' + ')) + body; } return s || '0'; }
function polyEval(co, x) { let v = 0; for (let k = co.length - 1; k >= 0; k--) v = v * x + co[k]; return v; }
function polyRoots(co) {     // complex roots via Durand-Kerner; returns [{re, im}]
  const deg = co.length - 1; if (deg < 1) return []; const lead = co[deg], a = co.map(function (c) { return c / lead; });
  let r = []; for (let i = 0; i < deg; i++) { const ang = 2 * Math.PI * i / deg + 0.4, rad = 1 + Math.max(...a.slice(0, deg).map(Math.abs)); r.push([rad * Math.cos(ang), rad * Math.sin(ang)]); }
  const mul = function (p, q) { return [p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0]]; }, div = function (p, q) { const dd = q[0] * q[0] + q[1] * q[1]; return [(p[0] * q[0] + p[1] * q[1]) / dd, (p[1] * q[0] - p[0] * q[1]) / dd]; };
  for (let it = 0; it < 500; it++) { let mx = 0; for (let i = 0; i < deg; i++) { let pv = [1, 0]; for (let k = deg - 1; k >= 0; k--) { pv = mul(pv, r[i]); pv[0] += a[k]; }
      let den = [1, 0]; for (let j = 0; j < deg; j++) if (j !== i) den = mul(den, [r[i][0] - r[j][0], r[i][1] - r[j][1]]);
      const dl = div(pv, den); r[i] = [r[i][0] - dl[0], r[i][1] - dl[1]]; mx = Math.max(mx, Math.abs(dl[0]) + Math.abs(dl[1])); } if (mx < 1e-13) break; }
  return r.map(function (z) { return { re: Math.abs(z[0]) < 1e-9 ? 0 : z[0], im: Math.abs(z[1]) < 1e-7 ? 0 : z[1] }; });
}
function numRoots(n, lo, hi) {     // real roots of any f(x) by scanning for sign changes
  const out = [], steps = 40000, h = (hi - lo) / steps; let px = lo, py; try { py = evalN(n, px); } catch (e) { py = NaN; }
  for (let i = 1; i <= steps; i++) { const x = lo + i * h; let y; try { y = evalN(n, x); } catch (e) { y = NaN; }
    if (isFinite(py) && isFinite(y) && py * y <= 0 && Math.abs(py - y) < 1e6) { let a = px, b = x, fa = py; for (let k = 0; k < 80; k++) { const m = (a + b) / 2, fm = evalN(n, m); if (fa * fm <= 0) b = m; else { a = m; fa = fm; } }
      const r = (a + b) / 2; if (Math.abs(evalN(n, r)) < 1e-6 && !out.some(function (q) { return Math.abs(q - r) < 1e-6; })) out.push(r); }
    px = x; py = y; }
  return out;
}
// ---- integration ----
function linear(arg) { if (!hasX(arg)) return null; const dd = simplify(d(arg)); if (dd.t !== 'num' || dd.v === 0) return null; return { a: dd.v, b: evalN(arg, 0) }; }
function frc(a) { return B('/', N(1), N(a)); }
function scaleBy(a, e) { return a === 1 ? e : B('*', frc(a), e); }
let integDepth = 0;
function repl(n, test, rep) { if (test(n)) return rep; if (n.t === 'neg') return NEG(repl(n.a, test, rep)); if (n.t === 'fn') return F(n.n, repl(n.a, test, rep)); if (n.t === 'op') return B(n.o, repl(n.a, test, rep), repl(n.b, test, rep)); return n; }
function usub(n) {
  const cands = []; (function walk(m) { if (m.t === 'fn') { if (hasX(m.a) && m.a.t !== 'var') cands.push(m.a); walk(m.a); } else if (m.t === 'op') { if (m.o === '^' && hasX(m.a) && m.a.t !== 'var' && !hasX(m.b)) cands.push(m.a); walk(m.a); walk(m.b); } else if (m.t === 'neg') walk(m.a); })(n);
  const seen = {};
  for (const u of cands) { const k = str(u); if (seen[k]) continue; seen[k] = 1; const du = simplify(d(u)); if (du.t === 'num' && du.v === 0) continue;
    let q = simplify(B('/', n, du)); q = repl(q, function (m) { return same(m, u); }, V('#')); if (hasX(q)) continue;
    const r = integ(repl(q, function (m) { return m.t === 'var' && m.n === '#'; }, V('x'))); if (!r) continue; return repl(r, function (m) { return m.t === 'var' && m.n === 'x'; }, u); }
  return null;
}
function integ(n) { if (integDepth > 3) return null; integDepth++; try { return integ0(n) || usub(n); } finally { integDepth--; } }
function integ0(n) {      // antiderivative AST or null
  if (!hasX(n)) return B('*', n, V('x'));
  if (n.t === 'neg') { const r = integ(n.a); return r && NEG(r); }
  if (n.t === 'op' && (n.o === '+' || n.o === '-')) { const l = integ(n.a), r = integ(n.b); return l && r ? B(n.o, l, r) : null; }
  if (n.t === 'op' && n.o === '*' && !hasX(n.a)) { const r = integ(n.b); return r && B('*', n.a, r); }
  if (n.t === 'op' && n.o === '*' && !hasX(n.b)) { const r = integ(n.a); return r && B('*', n.b, r); }
  if (n.t === 'op' && n.o === '/' && !hasX(n.b)) { const r = integ(n.a); return r && B('/', r, n.b); }
  if (n.t === 'var') return B('/', B('^', V('x'), N(2)), N(2));
  if (n.t === 'op' && n.o === '^' && !hasX(n.b)) { const l = linear(n.a); if (l) { if (n.b.t === 'num' && n.b.v === -1) return scaleBy(l.a, F('ln', F('abs', n.a))); if (n.b.t === 'num') return scaleBy(l.a, B('/', B('^', n.a, N(n.b.v + 1)), N(n.b.v + 1))); } }
  const co = polyCoeffs(n, 8);
  if (co && co.length > 1) { let r = null; for (let k = co.length - 1; k >= 0; k--) { const c = co[k]; if (c === 0) continue; const t = B('*', N(c / (k + 1)), B('^', V('x'), N(k + 1))); r = r ? B('+', r, t) : t; } return r; }
  if (n.t === 'op' && n.o === '^' && !hasX(n.a) && n.a.t === 'num') { const l = linear(n.b); if (l) return scaleBy(l.a, B('/', n, F('ln', n.a))); }
  if (n.t === 'op' && n.o === '/' && n.a.t === 'num' && hasX(n.b)) { const l = linear(n.b); if (l) return B('*', N(n.a.v), scaleBy(l.a, F('ln', F('abs', n.b)))); const q = polyCoeffs(n.b, 4);
    if (q && q.length === 3 && q[1] === 0 && q[0] > 0 && q[2] > 0) { const s = Math.sqrt(q[0] / q[2]); return B('*', N(n.a.v / Math.sqrt(q[0] * q[2])), F('atan', B('/', V('x'), N(s)))); } }
  if (n.t === 'fn') { const l = linear(n.a); if (l) { let r = null; switch (n.n) {
      case 'sin': r = NEG(F('cos', n.a)); break; case 'cos': r = F('sin', n.a); break; case 'exp': r = n; break; case 'tan': r = NEG(F('ln', F('abs', F('cos', n.a)))); break; case 'cot': r = F('ln', F('abs', F('sin', n.a))); break;
      case 'sec': r = F('ln', F('abs', B('+', F('sec', n.a), F('tan', n.a)))); break; case 'csc': r = NEG(F('ln', F('abs', B('+', F('csc', n.a), F('cot', n.a))))); break;
      case 'sinh': r = F('cosh', n.a); break; case 'cosh': r = F('sinh', n.a); break;
      case 'sqrt': r = B('*', N(2 / 3), B('^', n.a, N(1.5))); break; case 'ln': r = B('-', B('*', n.a, F('ln', n.a)), n.a); break; }
      if (r) return scaleBy(l.a, r); } }
  if (n.t === 'op' && n.o === '^' && n.b.t === 'num' && n.b.v === 2 && n.a.t === 'fn') { const l = linear(n.a.a); if (l) { const u = n.a.a;
      if (n.a.n === 'sin') return scaleBy(l.a, B('-', B('/', u, N(2)), B('/', F('sin', B('*', N(2), u)), N(4))));
      if (n.a.n === 'cos') return scaleBy(l.a, B('+', B('/', u, N(2)), B('/', F('sin', B('*', N(2), u)), N(4))));
      if (n.a.n === 'sec') return scaleBy(l.a, F('tan', u)); if (n.a.n === 'csc') return scaleBy(l.a, NEG(F('cot', u))); } }
  // polynomial * exp/sin/cos(linear): integration by parts
  if (n.t === 'op' && n.o === '*') { const pf = [[n.a, n.b], [n.b, n.a]]; for (const pr of pf) { const P = polyCoeffs(pr[0], 6), g = pr[1];
      if (P && g.t === 'fn' && (g.n === 'exp' || g.n === 'sin' || g.n === 'cos')) { const l = linear(g.a); if (!l) continue; const a = l.a, u = g.a;
        const cyc = { exp: [F('exp', u), F('exp', u)], sin: [F('sin', u), F('cos', u)], cos: [F('cos', u), F('sin', u)] };
        // successive antiderivatives of g: G1, G2, ... computed numerically-symbolic via integ
        let Gs = [g], cur = g; for (let i = 0; i < P.length; i++) { const G = integ(cur); if (!G) { Gs = null; break; } Gs.push(G); cur = G; }
        if (!Gs) continue; const Pp = [pr[0]]; for (let i = 0; i < P.length; i++) Pp.push(simplify(d(Pp[i])));
        let res = null; for (let i = 0; i < P.length; i++) { const t = B('*', Pp[i], Gs[i + 1]), sg = i % 2 === 0; res = res ? (sg ? B('+', res, t) : B('-', res, t)) : t; } return res; } } }
  return null;
}
function adaptiveSimpson(f, a, b, tol) {
  const S = function (a, b, fa, fm, fb) { return (b - a) / 6 * (fa + 4 * fm + fb); };
  function rec(a, b, fa, fm, fb, whole, t, depth) { const m = (a + b) / 2, lm = (a + m) / 2, rm = (m + b) / 2, flm = f(lm), frm = f(rm), L = S(a, m, fa, flm, fm), R = S(m, b, fm, frm, fb);
    if (depth <= 0 || Math.abs(L + R - whole) <= 15 * t) return L + R + (L + R - whole) / 15; return rec(a, m, fa, flm, fm, L, t / 2, depth - 1) + rec(m, b, fm, frm, fb, R, t / 2, depth - 1); }
  const fa = f(a), fb = f(b), fm = f((a + b) / 2); return rec(a, b, fa, fm, fb, S(a, b, fa, fm, fb), tol, 40);
}
function fmtVal(v) { if (!isFinite(v)) return String(v); const r = parseFloat(v.toPrecision(10)); return Number.isInteger(r) ? String(r) : (frac(r) ? numStr(r) + ' ≈ ' + parseFloat(r.toFixed(6)) : String(parseFloat(r.toFixed(8)))); }
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
function showResultsUI(on) { document.getElementById('resultsPlaceholder').style.display = on ? 'none' : 'flex'; document.getElementById('resultsContent').style.display = on ? 'block' : 'none'; }
function fillTable(rows) { document.getElementById('breakdownTableBody').innerHTML = rows.map(function (x) { if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + esc(x[0].slice(4)) + '</td><td>' + esc(x[1]) + '</td></tr>'; return '<tr><td class="muted">' + esc(x[0]) + '</td><td>' + esc(x[1]) + '</td></tr>'; }).join(''); }
// ---- plotting helpers (Chart.js scatter lines) ----
const PLOT_COLORS = ['hsl(215, 70%, 40%)', 'hsl(0, 70%, 55%)', 'hsl(150, 55%, 38%)', 'hsl(35, 90%, 50%)'];
function sampleFn(node, a, b, n) {
  const pts = []; let prev = null;
  for (let i = 0; i <= n; i++) { const x = a + (b - a) * i / n; let y; try { y = evalN(node, x); } catch (e) { y = NaN; }
    if (!isFinite(y) || Math.abs(y) > 1e5 || (prev !== null && Math.abs(y - prev) > 2e3)) { pts.push({ x: x, y: null }); prev = null; } else { pts.push({ x: x, y: y }); prev = y; } }
  return pts;
}
function lineSet(label, node, a, b, color, fill) { return { label: label, data: sampleFn(node, a, b, 700), showLine: true, pointRadius: 0, borderWidth: 2, borderColor: color, backgroundColor: fill ? color.replace('hsl(', 'hsla(').replace(')', ', .22)') : color, fill: fill ? 'origin' : false, tension: 0, spanGaps: false }; }
function pointSet(label, pts, color) { return { label: label, data: pts, showLine: false, pointRadius: 5, pointBackgroundColor: color, borderColor: color }; }
function autoYRange(sets) {
  const ys = []; sets.forEach(function (s) { if (s.showLine) s.data.forEach(function (p) { if (p.y !== null) ys.push(p.y); }); });
  if (!ys.length) return [-5, 5]; ys.sort(function (p, q) { return p - q; });
  let lo = ys[Math.floor(ys.length * 0.02)], hi = ys[Math.ceil(ys.length * 0.98) - 1]; if (hi - lo < 1e-9) { lo -= 1; hi += 1; }
  const pad = (hi - lo) * 0.12; return [lo - pad, hi + pad];
}
function renderChart(st, sets, xmin, xmax, ymin, ymax) {
  if (typeof Chart === 'undefined') { setTimeout(function () { renderChart(st, sets, xmin, xmax, ymin, ymax); }, 200); return; }
  const yr = (isFinite(ymin) && isFinite(ymax) && ymax > ymin) ? [ymin, ymax] : autoYRange(sets);
  const axes = [{ label: '', data: [{ x: xmin, y: 0 }, { x: xmax, y: 0 }], showLine: true, pointRadius: 0, borderWidth: 1, borderColor: 'hsla(215, 15%, 50%, .6)', borderDash: [4, 4] }, { label: '', data: [{ x: 0, y: yr[0] }, { x: 0, y: yr[1] }], showLine: true, pointRadius: 0, borderWidth: 1, borderColor: 'hsla(215, 15%, 50%, .6)', borderDash: [4, 4] }];
  const ctx = document.getElementById('mainChart').getContext('2d'); if (st.chart) st.chart.destroy();
  st.chart = new Chart(ctx, { type: 'scatter', data: { datasets: axes.concat(sets) },
    options: { responsive: true, maintainAspectRatio: false, animation: false, parsing: false,
      plugins: { legend: { position: 'bottom', labels: { filter: function (it) { return it.text !== ''; } } }, tooltip: { filter: function (it) { return it.dataset.label !== ''; }, callbacks: { label: function (c) { return (c.dataset.label ? c.dataset.label + ': ' : '') + '(' + parseFloat(c.parsed.x.toFixed(4)) + ', ' + parseFloat(c.parsed.y.toFixed(4)) + ')'; } } } },
      scales: { x: { type: 'linear', min: xmin, max: xmax }, y: { type: 'linear', min: yr[0], max: yr[1] } } } });
}
function showError(msg) { showResultsUI(true); document.getElementById('resultLabel').textContent = 'Check your input'; document.getElementById('resultValueDisplay').textContent = '—'; document.getElementById('resultNote').textContent = ''; const w = document.getElementById('warnBox'); w.style.display = 'block'; w.textContent = msg; fillTable([]); }
function setHero(label, value, note) { const h = document.getElementById('resultValueDisplay'); h.style.fontSize = value.length > 26 ? '1.15rem' : value.length > 14 ? '1.5rem' : ''; h.style.wordBreak = 'break-word'; document.getElementById('resultLabel').textContent = label; h.textContent = value; document.getElementById('resultNote').textContent = note || ''; }
function setWarn(msg) { const w = document.getElementById('warnBox'); if (msg) { w.style.display = 'block'; w.textContent = msg; } else w.style.display = 'none'; }
function bindLive(fn) { document.addEventListener('DOMContentLoaded', function () { fn(); document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', fn); el.addEventListener('change', fn); }); }); }

function $(id) { return document.getElementById(id); }
function rootStr(z) {
  if (Math.abs(z.im) < 1e-9) return numStr(parseFloat(snapTol(z.re).toFixed(8)));
  const re = snapTol(z.re), im = Math.abs(z.im) > 0 ? snapTol(Math.abs(z.im)) : 0;
  return (Math.abs(re) < 1e-9 ? '' : numStr(parseFloat(re.toFixed(6))) + ' ') + (Math.abs(re) < 1e-9 ? (z.im < 0 ? '-' : '') : (z.im < 0 ? '- ' : '+ ')) + (Math.abs(im - 1) < 1e-9 ? '' : numStr(parseFloat(im.toFixed(6)))) + 'i';
}
function snapTol(v) { for (let q = 1; q <= 240; q++) { const p = Math.round(v * q); if (Math.abs(p / q - v) < 1e-7) return p / q; } return v; }
function splitEq(src) { const i = src.indexOf('='); if (i < 0) return [src, '0']; return [src.slice(0, i), src.slice(i + 1)]; }
function factorString(co) {
  const deg = co.length - 1; if (deg < 1) return polyStr(co);
  const roots = polyRoots(co).sort(function (p, q) { return p.re - q.re || p.im - q.im; }); let lead = co[deg]; const facs = [], used = new Array(roots.length).fill(false);
  const cmp = function (z) { return { re: snapTol(z.re), im: z.im }; };
  roots.forEach(function (z, i) { if (used[i]) return; used[i] = true;
    if (Math.abs(z.im) < 1e-7) { const r = snapTol(z.re), fr = frac(r); let mult = 1; roots.forEach(function (w, j) { if (!used[j] && Math.abs(w.im) < 1e-7 && Math.abs(w.re - z.re) < 1e-5) { used[j] = true; mult++; } });
      let f; if (fr) { lead /= Math.pow(fr[1], mult); f = fr[1] === 1 ? '(x' + (fr[0] === 0 ? '' : (fr[0] > 0 ? ' - ' : ' + ') + Math.abs(fr[0])) + ')' : '(' + fr[1] + 'x' + (fr[0] > 0 ? ' - ' : ' + ') + Math.abs(fr[0]) + ')'; if (fr[1] === 1 && r === 0) f = 'x'; }
      else f = '(x' + (r > 0 ? ' - ' : ' + ') + numStr(parseFloat(Math.abs(r).toFixed(4))) + ')';
      facs.push(f + (mult > 1 ? '^' + mult : '')); }
    else { let k = -1; roots.forEach(function (w, j) { if (!used[j] && k < 0 && Math.abs(w.re - z.re) < 1e-5 && Math.abs(w.im + z.im) < 1e-5) k = j; }); if (k >= 0) used[k] = true;
      const b = -2 * z.re, c = z.re * z.re + z.im * z.im; facs.push('(x^2' + (Math.abs(b) < 1e-9 ? '' : (b < 0 ? ' - ' : ' + ') + numStr(parseFloat(Math.abs(snapTol(b)).toFixed(4))) + 'x') + ' + ' + numStr(parseFloat(snapTol(c).toFixed(4))) + ')'); } });
  const ls = Math.abs(lead - 1) < 1e-9 ? '' : (Math.abs(lead + 1) < 1e-9 ? '-' : numStr(parseFloat(snapTol(lead).toFixed(6))));
  return ls + facs.join('');
}
function calculate() {
  const src = $('eq').value.trim(); if (!src) { showResultsUI(false); return; }
  const mode = $('mode').value; let f, left, right, hasEq = src.indexOf('=') >= 0;
  try { const p = splitEq(src); left = parse(p[0]); right = parse(p[1] || '0'); f = simplify(B('-', left, right)); if (mode === 'eval' || mode === 'expand' || mode === 'factor') { if (!hasEq) f = simplify(left); }
    evalN(f, 1); } catch (e) { showError(e.message); return; }
  const rows = []; let realRoots = [], warn = '';
  const co = polyCoeffs(f, 8);
  if (mode === 'eval') {
    const xv = parseFloat($('xv').value); if (!isFinite(xv)) { showError('Enter a value for x.'); return; }
    const v = evalN(f, xv); setHero('Value at x = ' + numStr(xv), fmtVal(v), str(simplify(f)));
    rows.push(['Expression', str(simplify(f))], ['SUB:Value at x = ' + numStr(xv), fmtVal(v)]); setWarn(isFinite(v) ? '' : 'The expression is undefined at this x.'); fillTable(rows); showResultsUI(true);
    renderChart(state, [lineSet('f(x)', f, xv - 10, xv + 10, PLOT_COLORS[0]), pointSet('x = ' + numStr(xv), isFinite(v) ? [{ x: xv, y: v }] : [], PLOT_COLORS[1])], xv - 10, xv + 10); return;
  }
  if (mode === 'expand') {
    if (!co) { showError('Expand works for polynomials in x, such as (x+1)^2*(x-3).'); return; }
    setHero('Expanded form', polyStr(co), 'Degree ' + (co.length - 1) + ' polynomial'); rows.push(['Input', str(simplify(f))], ['SUB:Expanded', polyStr(co)]); setWarn(''); fillTable(rows); showResultsUI(true);
    renderChart(state, [lineSet('f(x)', f, -10, 10, PLOT_COLORS[0])], -10, 10); return;
  }
  if (mode === 'factor') {
    if (!co || co.length < 2) { showError('Factor works for polynomials in x of degree 1 or higher.'); return; }
    const fs = factorString(co); setHero('Factored form', fs, 'Expanded: ' + polyStr(co)); rows.push(['Expanded', polyStr(co)], ['SUB:Factored', fs]);
    polyRoots(co).filter(function (z) { return Math.abs(z.im) < 1e-7; }).forEach(function (z) { realRoots.push(z.re); }); setWarn(''); fillTable(rows); showResultsUI(true);
  } else {
    rows.push(['Equation', (hasEq ? str(simplify(left)) + ' = ' + str(simplify(right)) : str(simplify(left)) + ' = 0')]);
    let text;
    if (co && co.length === 1) { text = Math.abs(co[0]) < 1e-9 ? 'Infinitely many solutions' : 'No solution'; rows.push(['SUB:Result', text]); setHero('Solution', text, 'The equation is ' + (Math.abs(co[0]) < 1e-9 ? 'always true (an identity).' : 'never true.')); }
    else if (co) {
      const deg = co.length - 1; rows.push(['Standard form', polyStr(co) + ' = 0']);
      if (deg === 1) { const x = -co[0] / co[1]; realRoots = [x]; rows.push(['Step 1: a and b', 'a = ' + numStr(co[1]) + ', b = ' + numStr(co[0])], ['Step 2: x = −b / a', 'x = ' + numStr(parseFloat(snapTol(x).toFixed(8)))]); text = 'x = ' + numStr(parseFloat(snapTol(x).toFixed(8))); }
      else if (deg === 2) { const a = co[2], b = co[1], c = co[0], D = b * b - 4 * a * c; rows.push(['Step 1: a, b, c', 'a = ' + numStr(a) + ', b = ' + numStr(b) + ', c = ' + numStr(c)], ['Step 2: discriminant b² − 4ac', numStr(D) + (D > 0 ? ' (two real roots)' : D === 0 ? ' (one repeated root)' : ' (two complex roots)')]);
        const r = polyRoots(co); r.sort(function (p, q) { return p.re - q.re || p.im - q.im; }); const uniq = D === 0 ? [r[0]] : r; realRoots = uniq.filter(function (z) { return Math.abs(z.im) < 1e-9; }).map(function (z) { return z.re; });
        rows.push(['Step 3: x = (−b ± √D) / 2a', uniq.map(function (z) { return 'x = ' + rootStr(z); }).join(', ')]); text = uniq.map(function (z) { return 'x = ' + rootStr(z); }).join(', '); }
      else { const r = polyRoots(co); r.sort(function (p, q) { return p.re - q.re || p.im - q.im; }); realRoots = r.filter(function (z) { return Math.abs(z.im) < 1e-7; }).map(function (z) { return z.re; });
        rows.push(['Degree', String(deg) + ' (' + deg + ' roots counting complex)']); text = r.map(function (z) { return 'x = ' + rootStr(z); }).join(', '); }
      rows.push(['SUB:Solutions', text]); setHero('Solutions', text, 'Standard form: ' + polyStr(co) + ' = 0');
    } else {
      realRoots = numRoots(f, -100, 100); text = realRoots.length ? realRoots.map(function (v) { return 'x ≈ ' + parseFloat(snapTol(v).toFixed(6)); }).join(', ') : 'No real solution found in [-100, 100]';
      rows.push(['SUB:Real solutions (numerical)', text]); setHero('Solutions', text, 'Found numerically between −100 and 100'); warn = 'This is not a polynomial equation, so solutions were found numerically.';
    }
    setWarn(warn); fillTable(rows); showResultsUI(true);
  }
  let a = -10, b = 10; if (realRoots.length) { a = Math.min(-5, Math.min.apply(null, realRoots) - 4); b = Math.max(5, Math.max.apply(null, realRoots) + 4); }
  renderChart(state, [lineSet('f(x) = left − right', f, a, b, PLOT_COLORS[0]), pointSet('Solutions', realRoots.filter(isFinite).map(function (r) { return { x: r, y: 0 }; }), PLOT_COLORS[1])], a, b);
}
bindLive(calculate);
function clearForm() { $('eq').value = ''; showResultsUI(false); }
if (typeof module !== 'undefined') module.exports = { calculate };
