from calc_builder import text, num, select, pair
def fn(i, v):
    return text(f'f{i}', f'Function {i}: y =', v, 'Use x as the variable, ^ for powers. Leave blank to hide. Examples: x^2, sin(x), 1/x, ln(x), abs(x), e^(-x^2), sqrt(x)', f'e.g. {v or "blank"}')
FORM = (
 fn(1, 'x^2 - 4') + fn(2, 'sin(x)*3') + fn(3, '')
 + pair(num('xmin', 'x minimum', -10, 'Left edge of the graph.', -100000, 100000, 1), num('xmax', 'x maximum', 10, 'Right edge of the graph.', -100000, 100000, 1))
 + pair(num('ymin', 'y minimum (optional)', '', 'Leave both y fields blank for an automatic range.', -1e9, 1e9, 1), num('ymax', 'y maximum (optional)', '', 'Leave both y fields blank for an automatic range.', -1e9, 1e9, 1))
)
NOTE = 'Plots up to three functions y = f(x) at once. Leave a function blank to hide it. Hover or tap the graph to read coordinates. Use ^ for powers, e for Euler\'s number and pi for π.'
BODY = '''<h2>About the Graphing Calculator</h2>
      <p>This online graphing calculator plots up to <strong>three functions at the same time</strong> and reports each one's y-intercept, x-intercepts (roots) and the highest and lowest values on the visible range. Type functions such as x^2 − 4, sin(x) or 1/x, set the window with x and y limits, and read exact coordinates by hovering or tapping. It is useful for algebra, trigonometry, pre-calculus and calculus homework, and for seeing where two curves intersect. Updated November 27, 2026.</p>

      <h2>How to Use the Graphing Calculator</h2>
      <ol>
        <li>Enter a function in the first box using x as the variable, for example <code>x^2 - 4</code>.</li>
        <li>Add up to two more functions to compare them on the same axes.</li>
        <li>Set the x range (the default is −10 to 10). Leave the y range blank for an automatic fit, or enter limits to zoom.</li>
        <li>Read intercepts and extreme values in the results, and find intersections by looking where curves cross.</li>
      </ol>

      <h2>Common Functions and Their Graphs</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Type</th><th>Example</th><th>Shape</th></tr></thead>
        <tbody>
          <tr><td>Linear</td><td>2x + 1</td><td>Straight line with slope 2</td></tr>
          <tr><td>Quadratic</td><td>x^2 - 4</td><td>Parabola opening up, roots at x = ±2</td></tr>
          <tr><td>Cubic</td><td>x^3 - 3x</td><td>S-shaped curve with up to 3 roots</td></tr>
          <tr><td>Absolute value</td><td>abs(x)</td><td>V shape with vertex at the origin</td></tr>
          <tr><td>Square root</td><td>sqrt(x)</td><td>Starts at the origin, rises slowly</td></tr>
          <tr><td>Reciprocal</td><td>1/x</td><td>Hyperbola with asymptotes at both axes</td></tr>
          <tr><td>Exponential</td><td>2^x</td><td>Grows fast, crosses y-axis at 1</td></tr>
          <tr><td>Logarithm</td><td>ln(x)</td><td>Grows slowly, defined for x &gt; 0</td></tr>
          <tr><td>Sine and cosine</td><td>sin(x), cos(x)</td><td>Waves between −1 and 1 with period 2π</td></tr>
        </tbody></table></div>

      <h2>Reading a Graph</h2>
      <ul>
        <li><strong>y-intercept:</strong> where the curve crosses the y-axis, the value f(0).</li>
        <li><strong>x-intercepts (roots):</strong> where the curve crosses the x-axis, the solutions of f(x) = 0.</li>
        <li><strong>Maximum and minimum:</strong> the highest and lowest points of the curve on the window.</li>
        <li><strong>Intersection points:</strong> where two curves meet, the solutions of f(x) = g(x).</li>
        <li><strong>Asymptotes:</strong> lines a curve approaches but does not reach, such as x = 0 for 1/x. The graph breaks at these points.</li>
      </ul>

      <h2>Transformations</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Change</th><th>Effect on the graph of f(x)</th></tr></thead>
        <tbody>
          <tr><td>f(x) + k</td><td>Shifts up by k</td></tr>
          <tr><td>f(x − h)</td><td>Shifts right by h</td></tr>
          <tr><td>a·f(x)</td><td>Stretches vertically by a (flips if a is negative)</td></tr>
          <tr><td>f(bx)</td><td>Compresses horizontally by b</td></tr>
        </tbody></table></div>
      <p>Try plotting x^2, (x - 2)^2 and (x - 2)^2 + 3 together to watch each shift. Find where graphs cross zero with the <a href="algebra-calculator.html">algebra calculator</a>, study slopes with the <a href="derivative-calculator.html">derivative calculator</a> and measure area with the <a href="integral-calculator.html">integral calculator</a>.</p>'''
FAQS = [
 ('How do I graph a function online?', 'Type the function using x as the variable, for example x^2 - 4, and the graph appears instantly. Add up to three functions, then change the x and y limits to zoom.'),
 ('How do I find where two graphs intersect?', 'Plot both functions and look for the points where the curves cross, then hover over the crossing to read its coordinates. For an exact answer, set the two expressions equal and solve with the algebra calculator.'),
 ('How do I find the x-intercepts of a function?', 'X-intercepts are the points where y = 0. The results list the roots found in your visible range, and you can solve exactly with the algebra calculator.'),
 ('What does a gap in the graph mean?', 'A gap means the function is undefined or jumps there, for example at the asymptote of 1/x or tan(x), or at negative x for ln(x) and sqrt(x).'),
 ('How do I type exponents and fractions?', 'Use ^ for powers (x^2), / for division (1/x), sqrt(x) for square roots, e^x or exp(x) for exponentials and ln(x) for natural logarithms.'),
 ('Can I graph trigonometric functions?', 'Yes. Use sin(x), cos(x), tan(x) and their inverses. Angles are in radians, so sin(pi) is 0.'),
 ('How do I zoom in or out?', 'Change the x minimum, x maximum, y minimum and y maximum fields. A smaller range zooms in and a larger range zooms out.'),
 ('Is this graphing calculator free?', 'Yes. It runs in your browser with no sign-up and works on phones, tablets and computers.'),
]
SPEC = dict(
 meta_title='Graphing Calculator: Plot Functions Online',
 desc='Free online graphing calculator. Plot up to 3 functions at once, find intercepts and extreme values, zoom the window and read coordinates. Works on phones.',
 h1='Graphing Calculator', sub='Plot up to three functions and find intercepts instantly',
 banner='Enter up to three functions of x to plot them together and see intercepts and extreme values.',
 card_title='Functions & Window', placeholder='Enter a function to graph', chart_title='Graph',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('algebra-calculator','Algebra Calculator'),('derivative-calculator','Derivative Calculator'),('integral-calculator','Integral Calculator'),('scientific-calculator','Scientific Calculator'),('triangle-calculator','Triangle Calculator'),('standard-deviation-calculator','Standard Deviation Calculator')],
 sources=[('OpenStax Algebra and Trigonometry: Functions and graphs','https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-introduction-to-functions'),('Khan Academy: Algebra and functions','https://www.khanacademy.org/math/algebra'),('NIST Digital Library of Mathematical Functions','https://dlmf.nist.gov/')],
 disclaimer='Educational tool. Graphs are drawn from sampled points and may not show sharp features, asymptotes or very fast oscillations perfectly. Intercepts and extremes are numerical estimates for the visible window.',
 footer_tag='Math Tool', home_label='Graphing Calculator', home_after='scientific-calculator',
 kw='graphing calculator online plot function graph equations desmos alternative intercepts parabola sine', hub='everyday-calculators', hub_after='scientific-calculator',
)
JS = r'''// Graphing Calculator: up to three functions of x
let state = { chart: null };
/*MATHLIB*/
function $(id) { return document.getElementById(id); }
function clean(s) { return s.replace(/^\s*(y|f\(x\))\s*=\s*/i, '').trim(); }
function calculate() {
  const xmin = parseFloat($('xmin').value), xmax = parseFloat($('xmax').value);
  if (!isFinite(xmin) || !isFinite(xmax) || xmax <= xmin) { showError('Enter an x minimum that is smaller than the x maximum.'); return; }
  const fns = []; for (let i = 1; i <= 3; i++) { const s = clean($('f' + i).value); if (!s) continue; try { const nd = parse(s); evalN(nd, 1); fns.push({ i: i, src: s, node: nd }); } catch (e) { showError('Function ' + i + ': ' + e.message); return; } }
  if (!fns.length) { showResultsUI(false); return; }
  const sets = [], rows = [];
  fns.forEach(function (f, k) {
    const col = PLOT_COLORS[k], set = lineSet('y = ' + str(simplify(f.node)), f.node, xmin, xmax, col); sets.push(set);
    const ys = set.data.filter(function (p) { return p.y !== null; }).map(function (p) { return p.y; });
    let y0; try { y0 = evalN(f.node, 0); } catch (e) { y0 = NaN; }
    const roots = numRoots(f.node, xmin, xmax).slice(0, 6);
    rows.push(['SUB:y = ' + str(simplify(f.node)), '']);
    rows.push(['y-intercept', isFinite(y0) ? fmtVal(y0) : 'none (undefined at x = 0)'], ['x-intercepts', roots.length ? roots.map(function (r) { return parseFloat(snapTolG(r).toFixed(5)); }).join(', ') : 'none in window']);
    if (ys.length) rows.push(['Lowest value in window', parseFloat(Math.min.apply(null, ys).toFixed(5)).toString()], ['Highest value in window', parseFloat(Math.max.apply(null, ys).toFixed(5)).toString()]);
  });
  if (fns.length >= 2) { const a = fns[0], b = fns[1], g = simplify(B('-', a.node, b.node)), xs = numRoots(g, xmin, xmax).slice(0, 5);
    rows.push(['SUB:Intersections of functions 1 and 2', xs.length ? xs.map(function (x) { let y; try { y = evalN(a.node, x); } catch (e) { y = NaN; } return '(' + parseFloat(snapTolG(x).toFixed(4)) + ', ' + parseFloat(y.toFixed(4)) + ')'; }).join('  ') : 'none in window']);
    xs.forEach(function (x) { let y; try { y = evalN(a.node, x); } catch (e) { y = NaN; } if (isFinite(y)) { sets.push(pointSet('', [{ x: x, y: y }], '#444')); } }); }
  setHero(fns.length + (fns.length === 1 ? ' function plotted' : ' functions plotted'), 'x from ' + numStr(xmin) + ' to ' + numStr(xmax), 'Hover or tap the graph to read coordinates'); setWarn(''); fillTable(rows); showResultsUI(true);
  renderChart(state, sets, xmin, xmax, parseFloat($('ymin').value), parseFloat($('ymax').value));
}
function snapTolG(v) { for (let q = 1; q <= 120; q++) { const p = Math.round(v * q); if (Math.abs(p / q - v) < 1e-7) return p / q; } return v; }
bindLive(calculate);
function clearForm() { ['f1', 'f2', 'f3', 'ymin', 'ymax'].forEach(function (id) { $(id).value = ''; }); showResultsUI(false); }
if (typeof module !== 'undefined') module.exports = { calculate };
'''
