from calc_builder import text, num, select, pair
FORM = (
 text('fx', 'Function f(x)', 'x*sin(x^2)', 'Use x as the variable. Examples: x^2+3x, sin(2x), e^(3x), 1/x, x*cos(x), x*e^x, ln(x), 1/(1+x^2)', 'e.g. x*sin(x^2)')
 + select('mode', 'Type', [('def', 'Definite integral (area between bounds)', True), ('indef', 'Indefinite integral (antiderivative)', False)], 'A definite integral gives a number. An indefinite integral gives a function plus C.')
 + pair(num('lo', 'Lower Bound a', 0, 'Start of the interval (definite only).', -1000, 1000, 0.5), num('hi', 'Upper Bound b', 2, 'End of the interval (definite only).', -1000, 1000, 0.5))
)
NOTE = 'Finds exact antiderivatives using standard rules, integration by parts and u-substitution. If no closed form is found, a definite integral is still computed numerically. Use ^ for powers, e for Euler\'s number and pi for π.'
BODY = '''<h2>About the Integral Calculator</h2>
      <p>This integral calculator finds the <strong>antiderivative</strong> of a function of x and, for a definite integral, the exact or numerical <strong>area under the curve</strong> between two bounds. It applies the power rule, standard trigonometric, exponential and logarithmic integrals, <strong>integration by parts</strong> and <strong>u-substitution</strong>. The graph shades the area being computed. When no closed form is found, a definite integral is still evaluated with adaptive numerical integration. Updated November 27, 2026.</p>

      <h2>Basic Integration Rules</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Function</th><th>Integral (+ C)</th></tr></thead>
        <tbody>
          <tr><td>k (constant)</td><td>kx</td></tr>
          <tr><td>x<sup>n</sup>, n ≠ −1</td><td>x<sup>n+1</sup>/(n+1)</td></tr>
          <tr><td>1/x</td><td>ln|x|</td></tr>
          <tr><td>e<sup>x</sup></td><td>e<sup>x</sup></td></tr>
          <tr><td>a<sup>x</sup></td><td>a<sup>x</sup>/ln a</td></tr>
          <tr><td>sin x</td><td>−cos x</td></tr>
          <tr><td>cos x</td><td>sin x</td></tr>
          <tr><td>sec<sup>2</sup> x</td><td>tan x</td></tr>
          <tr><td>1/(1 + x<sup>2</sup>)</td><td>arctan x</td></tr>
          <tr><td>ln x</td><td>x ln x − x</td></tr>
        </tbody></table></div>

      <h2>Techniques Used</h2>
      <ul>
        <li><strong>Linearity:</strong> ∫(f + g) = ∫f + ∫g and constants come out of the integral.</li>
        <li><strong>Linear substitution:</strong> ∫f(ax + b) dx = F(ax + b)/a, which handles sin(2x), e<sup>3x</sup> and (2x + 1)<sup>3</sup>.</li>
        <li><strong>u-substitution:</strong> Finds an inner function u whose derivative also appears, as in ∫x·sin(x<sup>2</sup>) dx.</li>
        <li><strong>Integration by parts:</strong> ∫u dv = uv − ∫v du, used for products such as x·e<sup>x</sup> and x<sup>2</sup>·sin x.</li>
      </ul>

      <h2>Worked Examples</h2>
      <div class="example">
        <p><strong>Polynomial:</strong> ∫(3x<sup>2</sup> + 2x + 1) dx.</p>
        <p>Raise each power by one and divide: <strong>x<sup>3</sup> + x<sup>2</sup> + x + C</strong>.</p>
      </div>
      <div class="example">
        <p><strong>u-substitution:</strong> ∫x·sin(x<sup>2</sup>) dx.</p>
        <p>Let u = x<sup>2</sup>, so du = 2x dx. The integral becomes ½∫sin u du = <strong>−½cos(x<sup>2</sup>) + C</strong>.</p>
      </div>
      <div class="example">
        <p><strong>By parts:</strong> ∫x·e<sup>x</sup> dx.</p>
        <p>With u = x and dv = e<sup>x</sup> dx, the result is <strong>x·e<sup>x</sup> − e<sup>x</sup> + C</strong>.</p>
      </div>
      <div class="example">
        <p><strong>Definite integral:</strong> ∫<sub>0</sub><sup>π</sup> sin x dx.</p>
        <p>The antiderivative is −cos x, so the area is −cos π − (−cos 0) = 1 + 1 = <strong>2</strong>.</p>
      </div>

      <h2>Definite vs Indefinite Integrals</h2>
      <p>An <strong>indefinite integral</strong> is a family of functions F(x) + C whose derivative is f(x). A <strong>definite integral</strong> from a to b equals F(b) − F(a) by the Fundamental Theorem of Calculus and measures signed area: regions above the x-axis count as positive and regions below count as negative. Compare the area with the slope view in the <a href="derivative-calculator.html">derivative calculator</a>, solve for bounds using the <a href="algebra-calculator.html">algebra calculator</a>, or plot the curve in the <a href="graphing-calculator.html">graphing calculator</a>.</p>
      <h2>Why an Integral May Have No Closed Form</h2>
      <p>Some functions, such as e<sup>−x²</sup> or sin(x)/x, have antiderivatives that cannot be written with elementary functions. In those cases this calculator reports that no closed form was found and, for a definite integral, gives a numerical value instead.</p>'''
FAQS = [
 ('What is an integral?', 'An integral adds up infinitely many small pieces. The indefinite integral reverses differentiation, and the definite integral measures the net area between a curve and the x-axis over an interval.'),
 ('What does + C mean in an indefinite integral?', 'C is the constant of integration. Because the derivative of any constant is zero, an antiderivative is only defined up to an added constant.'),
 ('How do I do u-substitution?', 'Choose an inner function u whose derivative du also appears in the integrand, rewrite the integral in terms of u, integrate, then replace u with the original expression.'),
 ('When do I use integration by parts?', 'Use it for products of different types of functions, such as x·e^x, x·sin x or ln x. The formula is the integral of u dv equals uv minus the integral of v du.'),
 ('What does a negative definite integral mean?', 'It means the net signed area is below the x-axis. Area above the axis counts positive, area below counts negative, and the integral adds them together.'),
 ('What is the integral of 1/x?', 'The integral of 1/x is ln|x| + C.'),
 ('What if the calculator cannot find an antiderivative?', 'Some integrals have no elementary closed form. For a definite integral, the calculator still returns a numerical value using adaptive Simpson integration.'),
 ('How accurate is the numerical integration?', 'It uses adaptive Simpson integration with a tight tolerance and is accurate to many decimal places for smooth functions. Functions with singularities inside the interval may not be reliable.'),
]
SPEC = dict(
 meta_title='Integral Calculator: Antiderivative & Area',
 desc='Free integral calculator for definite and indefinite integrals. Uses u-substitution and integration by parts, shows the area under the curve and a graph.',
 h1='Integral Calculator', sub='Antiderivatives and area under the curve, with u-substitution and by-parts',
 banner='Enter a function of x to find its antiderivative or the exact or numerical area between two bounds.',
 card_title='Function & Bounds', placeholder='Enter a function f(x)', chart_title='Graph and Shaded Area',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('derivative-calculator','Derivative Calculator'),('algebra-calculator','Algebra Calculator'),('graphing-calculator','Graphing Calculator'),('scientific-calculator','Scientific Calculator'),('triangle-calculator','Triangle Calculator'),('standard-deviation-calculator','Standard Deviation Calculator')],
 sources=[('OpenStax Calculus Volume 2: Integration','https://openstax.org/books/calculus-volume-2/pages/1-introduction'),('MIT OpenCourseWare 18.01 Single Variable Calculus','https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/'),('NIST Digital Library of Mathematical Functions','https://dlmf.nist.gov/')],
 disclaimer='Symbolic results use built-in rules and may differ from other tools by a constant or an equivalent form. Check important work by hand or with a computer algebra system.',
 footer_tag='Math Tool', home_label='Integral Calculator', home_after='scientific-calculator',
 kw='integral calculator antiderivative definite integral area under curve u-substitution integration by parts calculus', hub='everyday-calculators', hub_after='scientific-calculator',
)
JS = r'''// Integral Calculator
let state = { chart: null };
/*MATHLIB*/
function $(id) { return document.getElementById(id); }
function calculate() {
  const src = $('fx').value.trim(); if (!src) { showResultsUI(false); return; }
  let f; try { f = parse(src); evalN(f, 1); } catch (e) { showError(e.message); return; }
  const mode = $('mode').value, a = parseFloat($('lo').value), b = parseFloat($('hi').value);
  integDepth = 0; let F0 = null; try { F0 = integ(f); if (F0) F0 = simplify(F0); } catch (e) { F0 = null; }
  const fn = function (x) { try { return evalN(f, x); } catch (e) { return NaN; } };
  const rows = [['f(x)', str(simplify(f))]]; let range = [-5, 5];
  if (mode === 'indef') {
    if (!F0) { setHero('Antiderivative', 'No closed form found', 'Try a definite integral for a numerical answer.'); setWarn('This integral is not in the built-in rules or has no elementary antiderivative.'); fillTable(rows); showResultsUI(true); renderChart(state, [lineSet('f(x)', f, -5, 5, PLOT_COLORS[0])], -5, 5); return; }
    setHero('∫ f(x) dx', str(F0) + ' + C', 'Check: the derivative of this result gives back f(x).'); setWarn('');
    rows.push(['SUB:Antiderivative F(x)', str(F0) + ' + C']); rows.push(['Derivative of F(x)', str(derivative(F0, 1))]);
    fillTable(rows); showResultsUI(true); renderChart(state, [lineSet('f(x)', f, -5, 5, PLOT_COLORS[0]), lineSet('F(x) (C = 0)', F0, -5, 5, PLOT_COLORS[1])], -5, 5); return;
  }
  if (!isFinite(a) || !isFinite(b)) { showError('Enter both bounds a and b.'); return; }
  let num, warn = ''; try { num = adaptiveSimpson(fn, a, b, 1e-10); } catch (e) { num = NaN; }
  let exact = null; if (F0) { try { const v = evalN(F0, b) - evalN(F0, a); if (isFinite(v) && Math.abs(v - num) <= 1e-5 * Math.max(1, Math.abs(num))) exact = v; } catch (e) {} }
  if (!isFinite(num)) { showError('The function is not defined on this interval, or the integral diverges.'); return; }
  const value = exact !== null ? exact : num;
  setHero('∫ from ' + numStr(a) + ' to ' + numStr(b), fmtVal(value), F0 && exact !== null ? 'Exact value from the antiderivative' : 'Numerical value (no closed form found)');
  if (F0 && exact === null) warn = 'The antiderivative may be discontinuous on this interval, so the numerical value is shown.';
  setWarn(warn);
  if (F0) rows.push(['Antiderivative F(x)', str(F0)]);
  rows.push(['F(' + numStr(b) + ') − F(' + numStr(a) + ')', exact !== null ? fmtVal(exact) : '—'], ['SUB:Definite integral', fmtVal(value)], ['Numerical check (adaptive Simpson)', fmtVal(num)]);
  if (a > b) rows.push(['Note', 'Bounds are reversed, so the sign is flipped']);
  fillTable(rows); showResultsUI(true);
  const lo = Math.min(a, b), hi = Math.max(a, b), m = Math.max(1, (hi - lo) * 0.25);
  renderChart(state, [lineSet('f(x)', f, lo - m, hi + m, PLOT_COLORS[0]), lineSet('Area', f, lo, hi, PLOT_COLORS[2], true)], lo - m, hi + m);
}
bindLive(calculate);
function clearForm() { $('fx').value = ''; showResultsUI(false); }
if (typeof module !== 'undefined') module.exports = { calculate };
'''
