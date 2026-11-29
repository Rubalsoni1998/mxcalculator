from calc_builder import text, num, select, pair
FORM = (
 text('fx', 'Function f(x)', 'x^2*sin(x)', 'Use x as the variable. Examples: x^3+2x, sin(2x), e^(3x), ln(x^2+1), sqrt(x), (x^2+1)^3, x*cos(x)', 'e.g. x^2*sin(x)')
 + pair(select('order', 'Derivative Order', [('1', '1st derivative f\'(x)', True), ('2', '2nd derivative f\'\'(x)', False), ('3', '3rd derivative', False), ('4', '4th derivative', False)], 'How many times to differentiate.'),
        num('x0', 'Evaluate at x = (optional)', 2, 'Gives the slope and tangent line at this point.', -1000, 1000, 0.5))
)
NOTE = 'Type multiplication as * or by writing terms together (2x, 3sin(x)). Use ^ for powers, e for Euler\'s number, pi for π. Supports sin, cos, tan, sec, csc, cot, asin, acos, atan, sinh, cosh, tanh, exp, ln, log, sqrt, abs.'
BODY = '''<h2>About the Derivative Calculator</h2>
      <p>This derivative calculator finds the derivative of a function of x and shows the <strong>main differentiation rule</strong> used, higher-order derivatives, the slope at a chosen point and the equation of the <strong>tangent line</strong>. It handles polynomials, products, quotients, powers, exponentials, logarithms, trigonometric and inverse trigonometric functions using the sum, product, quotient and chain rules. The graph shows the function and its derivative together so you can see how slope relates to shape. Updated November 27, 2026.</p>

      <h2>Basic Differentiation Rules</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Rule</th><th>Formula</th><th>Example</th></tr></thead>
        <tbody>
          <tr><td>Constant</td><td>d/dx [c] = 0</td><td>d/dx [7] = 0</td></tr>
          <tr><td>Power</td><td>d/dx [x<sup>n</sup>] = n·x<sup>n−1</sup></td><td>d/dx [x<sup>5</sup>] = 5x<sup>4</sup></td></tr>
          <tr><td>Constant multiple</td><td>d/dx [c·f] = c·f′</td><td>d/dx [3x<sup>2</sup>] = 6x</td></tr>
          <tr><td>Sum and difference</td><td>d/dx [f ± g] = f′ ± g′</td><td>d/dx [x<sup>3</sup> + x] = 3x<sup>2</sup> + 1</td></tr>
          <tr><td>Product</td><td>d/dx [f·g] = f′g + fg′</td><td>d/dx [x·sin x] = sin x + x cos x</td></tr>
          <tr><td>Quotient</td><td>d/dx [f/g] = (f′g − fg′)/g<sup>2</sup></td><td>d/dx [sin x / x] = (x cos x − sin x)/x<sup>2</sup></td></tr>
          <tr><td>Chain</td><td>d/dx [f(g(x))] = f′(g(x))·g′(x)</td><td>d/dx [(x<sup>2</sup>+1)<sup>3</sup>] = 6x(x<sup>2</sup>+1)<sup>2</sup></td></tr>
        </tbody></table></div>

      <h2>Common Derivatives</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>f(x)</th><th>f′(x)</th><th>f(x)</th><th>f′(x)</th></tr></thead>
        <tbody>
          <tr><td>sin x</td><td>cos x</td><td>e<sup>x</sup></td><td>e<sup>x</sup></td></tr>
          <tr><td>cos x</td><td>−sin x</td><td>a<sup>x</sup></td><td>a<sup>x</sup> ln a</td></tr>
          <tr><td>tan x</td><td>sec<sup>2</sup> x</td><td>ln x</td><td>1/x</td></tr>
          <tr><td>arctan x</td><td>1/(1 + x<sup>2</sup>)</td><td>√x</td><td>1/(2√x)</td></tr>
          <tr><td>arcsin x</td><td>1/√(1 − x<sup>2</sup>)</td><td>log x (base 10)</td><td>1/(x ln 10)</td></tr>
        </tbody></table></div>

      <h2>Worked Examples</h2>
      <div class="example">
        <p><strong>Polynomial:</strong> f(x) = 3x<sup>4</sup> − 2x<sup>2</sup> + 7.</p>
        <p>Apply the power rule to each term: f′(x) = <strong>12x<sup>3</sup> − 4x</strong>. The constant 7 disappears.</p>
      </div>
      <div class="example">
        <p><strong>Chain rule:</strong> f(x) = (x<sup>2</sup> + 1)<sup>3</sup>.</p>
        <p>The outer power gives 3(x<sup>2</sup> + 1)<sup>2</sup> and the inner function adds 2x, so f′(x) = <strong>6x(x<sup>2</sup> + 1)<sup>2</sup></strong>.</p>
      </div>
      <div class="example">
        <p><strong>Tangent line:</strong> f(x) = x<sup>2</sup> at x = 3.</p>
        <p>f′(x) = 2x, so the slope at 3 is 6 and f(3) = 9. The tangent line is y = 6(x − 3) + 9 = <strong>6x − 9</strong>.</p>
      </div>

      <h2>What a Derivative Tells You</h2>
      <ul>
        <li><strong>Slope:</strong> f′(a) is the slope of the tangent line at x = a, the instantaneous rate of change.</li>
        <li><strong>Increasing or decreasing:</strong> The function rises where f′ is positive and falls where it is negative.</li>
        <li><strong>Maxima and minima:</strong> A local maximum or minimum can occur where f′(x) = 0.</li>
        <li><strong>Concavity:</strong> The second derivative f″ is positive where the graph curves up and negative where it curves down.</li>
        <li><strong>Motion:</strong> If f is position, f′ is velocity and f″ is acceleration.</li>
      </ul>
      <p>For the reverse operation use the <a href="integral-calculator.html">integral calculator</a>, solve for critical points with the <a href="algebra-calculator.html">algebra calculator</a> and plot your function with the <a href="graphing-calculator.html">graphing calculator</a>.</p>'''
FAQS = [
 ('How do I find the derivative of a function?', 'Identify the structure of the function and apply the matching rule: the power rule for powers, the product rule for products, the quotient rule for fractions and the chain rule for functions inside other functions. Then simplify. This calculator does it automatically.'),
 ('What is the derivative of x squared?', 'The derivative of x squared is 2x, by the power rule: bring the exponent 2 down and reduce the exponent by one.'),
 ('What is the derivative of e to the x?', 'The derivative of e^x is e^x. The function is its own derivative, and with a chain, d/dx of e^(2x) is 2e^(2x).'),
 ('What is the derivative of sin x and cos x?', 'The derivative of sin x is cos x, and the derivative of cos x is negative sin x.'),
 ('What is the second derivative used for?', 'The second derivative measures how the slope changes. It tells you where a graph is concave up or down and helps classify maxima and minima. In physics, it gives acceleration from position.'),
 ('How do I find the equation of a tangent line?', 'Find f(a) and the slope f′(a), then write y = f′(a)(x − a) + f(a). Enter a value for x in the calculator to get the tangent line.'),
 ('What does it mean when the derivative is zero?', 'The tangent line is horizontal at that point. It may be a local maximum, local minimum or a flat inflection point, and you check the second derivative or the sign change of f′ to tell which.'),
 ('Can this calculator show steps?', 'It shows the main rule used for your function and the derivative at each order. For long problems, apply the same rule to each part and combine them.'),
]
SPEC = dict(
 meta_title='Derivative Calculator with Steps & Tangent Line',
 desc='Free derivative calculator: find 1st to 4th derivatives, the slope at a point and the tangent line. Handles product, quotient and chain rules, with graph.',
 h1='Derivative Calculator', sub='Differentiate any function of x, with slope, tangent line and graph',
 banner='Type a function of x to get its derivative, the rule used, the slope at a point and a graph of f and its derivative.',
 card_title='Function', placeholder='Enter a function f(x)', chart_title='Graph of f(x) and its Derivative',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('integral-calculator','Integral Calculator'),('algebra-calculator','Algebra Calculator'),('graphing-calculator','Graphing Calculator'),('scientific-calculator','Scientific Calculator'),('percent-change-calculator','Percent Change Calculator'),('triangle-calculator','Triangle Calculator')],
 sources=[('OpenStax Calculus Volume 1: Derivatives','https://openstax.org/books/calculus-volume-1/pages/3-introduction'),('MIT OpenCourseWare 18.01 Single Variable Calculus','https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/'),('NIST Digital Library of Mathematical Functions','https://dlmf.nist.gov/')],
 disclaimer='Symbolic results come from built-in rules and may be shown in an equivalent but unsimplified form. Check important work by hand or with a computer algebra system.',
 footer_tag='Math Tool', home_label='Derivative Calculator', home_after='scientific-calculator',
 kw='derivative calculator differentiation product rule quotient rule chain rule tangent line calculus', hub='everyday-calculators', hub_after='scientific-calculator',
)
JS = r'''// Derivative Calculator
let state = { chart: null };
/*MATHLIB*/
function $(id) { return document.getElementById(id); }
function ruleOf(n) {
  if (!hasX(n)) return 'Constant rule';
  if (n.t === 'var') return 'Power rule (d/dx x = 1)';
  if (n.t === 'neg') return 'Constant multiple rule';
  if (n.t === 'op') {
    if (n.o === '+' || n.o === '-') return 'Sum/difference rule, then differentiate each term';
    if (n.o === '*') return hasX(n.a) && hasX(n.b) ? 'Product rule' : 'Constant multiple rule';
    if (n.o === '/') return hasX(n.b) ? 'Quotient rule' : 'Constant multiple rule';
    if (hasX(n.b) && hasX(n.a)) return 'Logarithmic differentiation'; if (hasX(n.b)) return 'Exponential rule with chain rule';
    return n.a.t === 'var' ? 'Power rule' : 'Power rule with chain rule';
  }
  return n.a.t === 'var' ? 'Derivative of ' + n.n + '(x)' : 'Chain rule with derivative of ' + n.n;
}
function calculate() {
  const src = $('fx').value.trim(); if (!src) { showResultsUI(false); return; }
  let f; try { f = parse(src); if (!hasX(f)) { setHero('Derivative', '0', 'A constant has slope zero.'); showResultsUI(true); fillTable([['f(x)', str(f)], ['SUB:f\'(x)', '0']]); setWarn(''); renderChart(state, [lineSet('f(x)', f, -5, 5, PLOT_COLORS[0])], -5, 5); return; } evalN(f, 1); } catch (e) { showError(e.message); return; }
  const order = parseInt($('order').value, 10) || 1, x0 = parseFloat($('x0').value), ders = [];
  let cur = f; for (let k = 1; k <= order; k++) { cur = simplify(d(cur)); ders.push(cur); }
  const prime = order === 1 ? "′" : order === 2 ? '″' : order === 3 ? '‴' : '⁽' + order + '⁾';
  setHero('f' + prime + '(x)', str(cur), 'Main rule: ' + ruleOf(simplify(f)));
  const rows = [['f(x)', str(simplify(f))]];
  ders.forEach(function (dv, i) { rows.push([i === ders.length - 1 ? 'SUB:Derivative of order ' + (i + 1) : 'Derivative of order ' + (i + 1), str(dv)]); });
  let warn = '';
  if (isFinite(x0)) {
    let fv, dv, ok = true; try { fv = evalN(f, x0); dv = evalN(ders[0], x0); } catch (e) { ok = false; }
    if (ok && isFinite(fv) && isFinite(dv)) { const h = 1e-5, num = (evalN(f, x0 + h) - evalN(f, x0 - h)) / (2 * h);
      rows.push(['f(' + numStr(x0) + ')', fmtVal(fv)], ['f\'(' + numStr(x0) + ') slope', fmtVal(dv)], ['SUB:Tangent line at x = ' + numStr(x0), 'y = ' + (function () { const m = dv, b = fv - dv * x0; return (Math.abs(m) < 1e-12 ? '' : (Math.abs(m - 1) < 1e-12 ? '' : numStr(parseFloat(m.toFixed(6)))) + 'x') + (Math.abs(m) < 1e-12 ? numStr(parseFloat(b.toFixed(6))) : (Math.abs(b) < 1e-12 ? '' : (b < 0 ? ' - ' : ' + ') + numStr(parseFloat(Math.abs(b).toFixed(6))))); })()],
        ['Numerical check (central difference)', fmtVal(num)]);
    } else warn = 'The function or its derivative is not defined at x = ' + x0 + '.';
  }
  setWarn(warn); fillTable(rows); showResultsUI(true);
  const c = isFinite(x0) ? x0 : 0, a = c - 5, b = c + 5;
  renderChart(state, [lineSet('f(x)', f, a, b, PLOT_COLORS[0]), lineSet('f' + prime + '(x)', ders[order - 1], a, b, PLOT_COLORS[1])], a, b);
}
bindLive(calculate);
function clearForm() { $('fx').value = ''; showResultsUI(false); }
if (typeof module !== 'undefined') module.exports = { calculate };
'''
