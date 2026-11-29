from calc_builder import text, num, select, pair
FORM = (
 text('eq', 'Equation or Expression', 'x^2 - 5x + 6 = 0', 'Use x as the variable. Examples: 2x + 6 = 14, x^2 - 5x + 6 = 0, (x+1)^2(x-3), x^3 - 6x^2 + 11x - 6 = 0, 2^x = 16', 'e.g. x^2 - 5x + 6 = 0')
 + pair(select('mode', 'What to Do', [('solve', 'Solve for x', True), ('factor', 'Factor', False), ('expand', 'Expand / simplify', False), ('eval', 'Evaluate at x', False)], 'Solve equations, factor or expand polynomials, or evaluate an expression.'),
        num('xv', 'Value of x (for Evaluate)', 2, 'Used only in Evaluate mode.', -100000, 100000, 0.5))
)
NOTE = 'Solves linear, quadratic and higher-degree polynomial equations exactly (with complex roots) and other equations numerically for x between −100 and 100. Use ^ for powers and * or side-by-side terms for multiplication.'
BODY = '''<h2>About the Algebra Calculator</h2>
      <p>This algebra calculator solves equations in one variable, factors and expands polynomials, and evaluates expressions at a chosen value of x. It handles <strong>linear equations, quadratic equations, higher-degree polynomials</strong> (including complex solutions) and many non-polynomial equations such as 2<sup>x</sup> = 16 or cos x = x. For linear and quadratic equations it shows the steps, and a graph marks where the function crosses the x-axis. Updated November 27, 2026.</p>

      <h2>How to Solve a Linear Equation</h2>
      <p>A linear equation has the form <code>ax + b = 0</code>. Isolate x by moving constants to the other side and dividing: <code>x = −b ÷ a</code>.</p>
      <div class="example">
        <p><strong>Example:</strong> 2x + 6 = 14.</p>
        <p>Subtract 6 from both sides: 2x = 8. Divide by 2: <strong>x = 4</strong>.</p>
      </div>

      <h2>How to Solve a Quadratic Equation</h2>
      <p>For <code>ax² + bx + c = 0</code>, use the quadratic formula:</p>
      <p><code>x = (−b ± √(b² − 4ac)) ÷ 2a</code></p>
      <p>The <strong>discriminant</strong> D = b² − 4ac tells you the type of solutions:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Discriminant</th><th>Solutions</th><th>Graph</th></tr></thead>
        <tbody>
          <tr><td>D &gt; 0</td><td>Two different real roots</td><td>Crosses the x-axis twice</td></tr>
          <tr><td>D = 0</td><td>One repeated real root</td><td>Touches the x-axis once</td></tr>
          <tr><td>D &lt; 0</td><td>Two complex roots</td><td>Does not cross the x-axis</td></tr>
        </tbody></table></div>
      <div class="example">
        <p><strong>Example:</strong> x<sup>2</sup> − 5x + 6 = 0.</p>
        <p>Here a = 1, b = −5, c = 6, so D = 25 − 24 = 1. Then x = (5 ± 1) ÷ 2, giving <strong>x = 2 and x = 3</strong>, and the factored form is (x − 2)(x − 3).</p>
      </div>
      <div class="example">
        <p><strong>Complex roots:</strong> x<sup>2</sup> + 2x + 5 = 0.</p>
        <p>D = 4 − 20 = −16, so x = (−2 ± 4i) ÷ 2 = <strong>−1 ± 2i</strong>.</p>
      </div>

      <h2>Factoring and Expanding</h2>
      <ul>
        <li><strong>Expand:</strong> multiply out brackets. (x + 1)<sup>2</sup>(x − 3) expands to <strong>x<sup>3</sup> − x<sup>2</sup> − 5x − 3</strong>.</li>
        <li><strong>Factor:</strong> write a polynomial as a product. Roots r give factors (x − r), so x<sup>2</sup> − 5x + 6 = (x − 2)(x − 3).</li>
        <li><strong>Special patterns:</strong> a<sup>2</sup> − b<sup>2</sup> = (a − b)(a + b) and (a ± b)<sup>2</sup> = a<sup>2</sup> ± 2ab + b<sup>2</sup>.</li>
      </ul>

      <h2>Higher-Degree and Other Equations</h2>
      <p>Cubic and quartic equations are solved by finding all roots numerically, and real and complex solutions are listed. For equations with exponentials, logarithms or trigonometric functions, the calculator searches for real solutions between −100 and 100 and lists each root it finds. Equations that have infinitely many solutions (identities) or no solution are reported as such.</p>
      <h2>Properties of Equality</h2>
      <p>Whatever you do to one side of an equation you must do to the other. You can add or subtract the same number, multiply or divide by the same non-zero number, and expand or factor expressions. Check each answer by substituting it back in.</p>
      <p>Differentiate your result with the <a href="derivative-calculator.html">derivative calculator</a> to find critical points, integrate it with the <a href="integral-calculator.html">integral calculator</a>, or plot several equations at once in the <a href="graphing-calculator.html">graphing calculator</a>. For percentages see the <a href="percent-calculator.html">percentage calculator</a>.</p>'''
FAQS = [
 ('How do I solve an equation for x?', 'Get x by itself using inverse operations: add or subtract the same value on both sides, then multiply or divide. For quadratics, use factoring or the quadratic formula. Enter your equation here to see the solution.'),
 ('What is the quadratic formula?', 'For ax² + bx + c = 0, x = (−b ± √(b² − 4ac)) ÷ (2a). It gives the solutions of every quadratic equation, including complex ones when the discriminant is negative.'),
 ('What does the discriminant tell me?', 'The discriminant b² − 4ac shows the number and type of solutions: positive means two real roots, zero means one repeated root, and negative means two complex roots.'),
 ('How do I factor a polynomial?', 'Find its roots, then write a factor (x − r) for each root and include the leading coefficient. For example, a quadratic with roots 2 and 3 factors as (x − 2)(x − 3).'),
 ('Can this calculator solve equations with no real solution?', 'Yes. It reports complex solutions for polynomials, such as x² + 1 = 0 giving x = ±i, and states when an equation has no solution.'),
 ('What if an equation is true for every x?', 'That is called an identity. For example, 2(x + 1) = 2x + 2 is true for all x, and the calculator reports infinitely many solutions.'),
 ('How are non-polynomial equations solved?', 'The calculator scans for sign changes of the function between −100 and 100 and refines each root, which finds real solutions of equations such as cos x = x or 2^x = 16.'),
 ('Does it solve systems of equations?', 'This version solves one equation in one variable x. For two unknowns, substitute one equation into the other first.'),
]
SPEC = dict(
 meta_title='Algebra Calculator: Solve, Factor & Expand',
 desc='Free algebra calculator: solve linear, quadratic and polynomial equations with steps, factor or expand expressions, and graph the roots and solutions.',
 h1='Algebra Calculator', sub='Solve equations, factor and expand polynomials, with steps and a graph',
 banner='Type an equation like x^2 - 5x + 6 = 0 to solve for x, or choose factor, expand or evaluate.',
 card_title='Equation', placeholder='Enter an equation', chart_title='Graph and Solutions',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('derivative-calculator','Derivative Calculator'),('integral-calculator','Integral Calculator'),('graphing-calculator','Graphing Calculator'),('scientific-calculator','Scientific Calculator'),('percent-calculator','Percentage Calculator'),('fraction-calculator','Fraction Calculator')],
 sources=[('OpenStax Algebra and Trigonometry','https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-introduction-to-prerequisites'),('Khan Academy: Algebra 1','https://www.khanacademy.org/math/algebra'),('NIST Digital Library of Mathematical Functions','https://dlmf.nist.gov/')],
 disclaimer='Educational tool. Numerical solutions are approximate and limited to real values between −100 and 100 for non-polynomial equations. Verify important results by substituting them back into the equation.',
 footer_tag='Math Tool', home_label='Algebra Calculator', home_after='scientific-calculator',
 kw='algebra calculator solve equation quadratic formula factor polynomial expand roots discriminant solve for x', hub='everyday-calculators', hub_after='scientific-calculator',
)
JS = r'''// Algebra Calculator: solve, factor, expand, evaluate (one variable x)
let state = { chart: null };
/*MATHLIB*/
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
'''
