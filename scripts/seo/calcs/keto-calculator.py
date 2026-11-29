from calc_builder import money, num, select, pair
FORM = (
 pair(select('sex', 'Sex', [('male', 'Male', True), ('female', 'Female', False)], 'Used in the Mifflin-St Jeor equation and lean mass estimate.'),
      num('age', 'Age (years)', 35, 'Your age in years.', 15, 100, 1))
 + pair(num('feet', 'Height (ft)', 5, 'Feet part of your height.', 3, 7, 1), num('inches', 'Height (in)', 9, 'Inches part of your height.', 0, 11, 1))
 + pair(num('weight', 'Weight (lbs)', 180, 'Your current weight in pounds.', 70, 700, 1),
        num('bodyfat', 'Body Fat % (optional)', '', 'If you know it, your protein is based on lean mass. If blank, lean mass is estimated.', 3, 60, 0.5))
 + select('activity', 'Activity Level', [('1.2', 'Sedentary (little or no exercise)', False), ('1.375', 'Light (1-3 days a week)', True), ('1.55', 'Moderate (3-5 days a week)', False), ('1.725', 'Very active (6-7 days a week)', False), ('1.9', 'Extra active (hard training or physical job)', False)], 'Used to estimate total daily energy expenditure.')
 + pair(select('goal', 'Goal', [('0.80', 'Lose weight (20% deficit)', True), ('0.90', 'Lose slowly (10% deficit)', False), ('1.00', 'Maintain weight', False), ('1.10', 'Gain muscle (10% surplus)', False)], 'Calorie target relative to maintenance.'),
        select('carbs', 'Net Carb Limit', [('20', 'Strict keto: 20 g', True), ('30', 'Standard keto: 30 g', False), ('50', 'Liberal keto: 50 g', False)], 'Net carbs = total carbs minus fiber. 20 to 50 g a day is the usual range to stay in ketosis.'))
 + select('protein', 'Protein Level', [('1.2', 'Moderate: 1.2 g per kg of lean mass', False), ('1.6', 'Higher: 1.6 g per kg of lean mass', True), ('2.0', 'High: 2.0 g per kg of lean mass', False)], 'Protein supports muscle. Very high protein is not needed on keto.')
)
NOTE = 'Uses the Mifflin-St Jeor equation for calories, a Boer lean mass estimate when body fat is blank, and sets fat to fill the remaining calories. Not medical advice. Talk to a doctor before starting keto if you have diabetes, kidney, liver or pancreatic disease, or take medication.'
BODY = '''<h2>About the Keto Calculator</h2>
      <p>This keto calculator turns your age, height, weight, activity and goal into a daily plan: <strong>calories, net carbs, protein and fat in grams</strong>. A ketogenic diet is very low in carbohydrate and high in fat, which pushes the body to burn fat and make ketones for fuel. Research reviews describe a keto diet as roughly 20 to 50 grams of carbohydrate a day, or under about 10% of calories, with moderate protein and 60% to 75% of calories from fat. Updated November 27, 2026.</p>

      <h2>How Keto Macros Are Calculated</h2>
      <ol>
        <li><strong>BMR:</strong> The Mifflin-St Jeor equation estimates calories burned at rest. <code>Men: 10 × kg + 6.25 × cm − 5 × age + 5</code> and <code>Women: 10 × kg + 6.25 × cm − 5 × age − 161</code>.</li>
        <li><strong>TDEE:</strong> Multiply BMR by an activity factor from 1.2 (sedentary) to 1.9 (extra active).</li>
        <li><strong>Goal calories:</strong> Reduce by 10% to 20% to lose weight, or add 10% to build muscle.</li>
        <li><strong>Carbs:</strong> Set to your net carb limit, 20, 30 or 50 grams.</li>
        <li><strong>Protein:</strong> Lean body mass multiplied by 1.2, 1.6 or 2.0 grams per kilogram. Lean mass uses your body fat percentage, or the Boer formula if you leave it blank.</li>
        <li><strong>Fat:</strong> Whatever calories remain, divided by 9 calories per gram.</li>
      </ol>
      <div class="example">
        <p><strong>Example:</strong> A 35-year-old man, 5 ft 9 in, 180 lb, lightly active, losing weight with 20 g net carbs and 1.6 g/kg protein.</p>
        <p>BMR is about 1,742 calories and TDEE about 2,395. A 20% deficit gives a target of roughly <strong>1,916 calories</strong>. Carbs are 20 g (80 calories), protein is about 97 g (388 calories, from an estimated 61 kg of lean mass) and the remaining ~1,448 calories come from about <strong>161 g of fat</strong>. That works out to about 4% carbs, 20% protein and 76% fat.</p>
      </div>

      <h2>Typical Keto Macro Ranges</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Type of ketogenic diet</th><th>Carbs</th><th>Protein</th><th>Fat</th></tr></thead>
        <tbody>
          <tr><td>Standard (very low-carb) keto</td><td>5% to 10% (20 to 50 g)</td><td>20% to 35%</td><td>55% to 75%</td></tr>
          <tr><td>Modified Atkins</td><td>About 5% (10 to 20 g)</td><td>About 30%</td><td>About 65%</td></tr>
          <tr><td>Classic ketogenic (medical)</td><td>About 4%</td><td>About 6%</td><td>About 90%</td></tr>
        </tbody></table></div>
      <p>The classic 4:1 ratio is a medical diet used for epilepsy under supervision, not for general weight loss.</p>

      <h2>Net Carbs Explained</h2>
      <p>Net carbs are the digestible carbohydrates in a food: <code>net carbs = total carbs − fiber (− half of sugar alcohols)</code>. A cup of broccoli with 6 g total carbs and 2.4 g fiber has about 3.6 g net carbs. Count net carbs, not total, when tracking keto, and weigh foods for accuracy.</p>

      <h2>Keto-Friendly Foods</h2>
      <ul>
        <li><strong>Protein:</strong> eggs, fish, poultry, beef, pork, tofu.</li>
        <li><strong>Fats:</strong> olive oil, avocado, butter, nuts and seeds, full-fat dairy.</li>
        <li><strong>Vegetables:</strong> leafy greens, broccoli, cauliflower, zucchini, peppers.</li>
        <li><strong>Limit or avoid:</strong> bread, pasta, rice, potatoes, sugar, most fruit, beans and sweet drinks.</li>
      </ul>

      <h2>Who Should Be Careful</h2>
      <p>Keto is not right for everyone. It is not advised for people with pancreatitis, liver failure or certain fat metabolism disorders, and people with type 1 or type 2 diabetes who take insulin or other glucose-lowering drugs can have low blood sugar or ketoacidosis. Pregnant or breastfeeding women and people with kidney disease should talk to a doctor first. Common early side effects (the "keto flu") include headache, fatigue and cramps, and drinking water and getting enough sodium helps.</p>
      <p>Compare with the <a href="macro-calculator.html">macro calculator</a>, find your daily burn with the <a href="tdee-calculator.html">TDEE calculator</a> and set a weight target with the <a href="weight-loss-calculator.html">weight loss calculator</a>.</p>'''
FAQS = [
 ('How many carbs should I eat on keto?', 'Most people stay in ketosis at 20 to 50 grams of net carbs a day. Start at 20 grams and increase gradually to find the highest amount that keeps you in ketosis.'),
 ('How much protein should I eat on keto?', 'Moderate. A common range is 1.2 to 2.0 grams per kilogram of lean body mass, which keeps muscle without eating so much protein that it displaces fat in your plan.'),
 ('What percentage of calories should come from fat on keto?', 'About 55% to 75% of calories for a standard ketogenic diet, with fat filling the calories left after carbs and protein. In a weight-loss deficit, part of that fat comes from your body stores.'),
 ('What are net carbs?', 'Net carbs are total carbohydrates minus fiber and, for some products, half the sugar alcohols. They are the carbs that raise blood sugar and count toward your keto limit.'),
 ('How long does it take to get into ketosis?', 'Most people reach ketosis in two to four days of eating under 50 grams of carbs a day, although it varies with activity, metabolism and how much glycogen you have stored.'),
 ('Is keto safe?', 'Keto can be safe for many healthy adults in the short term, but it is not suitable for everyone. See a doctor first if you have diabetes, kidney, liver or pancreatic disease, are pregnant or breastfeeding, or take medication.'),
 ('Why is my keto calorie target so low?', 'Your target reflects your size, age, activity and goal. If the number looks very low, choose a smaller deficit or higher activity level. Do not eat below 1,200 calories a day without medical supervision.'),
 ('Does this calculator work for women?', 'Yes. Select your sex to use the correct Mifflin-St Jeor and lean mass formulas. Women who are pregnant or nursing should not use this plan without their doctor.'),
]
SPEC = dict(
 meta_title='Keto Calculator: Daily Macros & Calories',
 desc='Free keto calculator for daily calories, net carbs, protein and fat in grams. Uses Mifflin-St Jeor and lean mass for weight loss, maintenance or muscle gain.',
 h1='Keto Calculator', sub='Daily calories, net carbs, protein and fat for a ketogenic diet',
 banner='Enter your age, height, weight, activity and goal to get keto macros in grams: net carbs, protein and fat.',
 card_title='Your Details', placeholder='Enter your details', chart_title='Your Keto Calorie Split',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('macro-calculator','Macro Calculator'),('tdee-calculator','TDEE Calculator'),('bmr-calculator','BMR Calculator'),('weight-loss-calculator','Weight Loss Calculator'),('protein-calculator','Protein Calculator'),('carbohydrate-calculator','Carbohydrate Calculator')],
 sources=[('NIH StatPearls: Low-Carbohydrate Diet','https://www.ncbi.nlm.nih.gov/books/NBK537084/'),('NIH StatPearls: Ketogenic Diet','https://www.ncbi.nlm.nih.gov/books/NBK499830/'),('Mifflin et al., Am J Clin Nutr (1990)','https://pubmed.ncbi.nlm.nih.gov/2305711/'),('Dietary Guidelines for Americans','https://www.dietaryguidelines.gov/')],
 disclaimer='For general information only, not medical advice. Results are estimates. Talk to a doctor or registered dietitian before starting a ketogenic diet, especially if you have a medical condition or take medication.',
 footer_tag='Health Tool', home_label='Keto Calculator', home_after='macro-calculator',
 kw='keto diet macros net carbs ketosis ketogenic calories fat protein 20 grams weight loss', hub='health-and-fitness-calculators', hub_after='macro-calculator',
)
JS = r'''// Keto Calculator (Mifflin-St Jeor energy needs, Boer lean mass, very-low-carb macros)
// Sources: Mifflin et al. 1990; Boer 1984; NIH StatPearls (keto = 20-50 g net carbs/day, ~55-75% fat).
let state = { chart: null };
function computeKeto(o) {
  const kg = o.weightLb * 0.45359237, cm = (o.feet * 12 + o.inches) * 2.54;
  const bmr = 10 * kg + 6.25 * cm - 5 * o.age + (o.sex === 'male' ? 5 : -161);
  const tdee = bmr * o.activity;
  const calories = Math.round(tdee * o.goal);
  let lbm;
  if (o.bodyfat > 0) lbm = kg * (1 - o.bodyfat / 100);
  else { lbm = o.sex === 'male' ? 0.407 * kg + 0.267 * cm - 19.2 : 0.252 * kg + 0.473 * cm - 48.3; lbm = Math.min(kg * 0.95, Math.max(kg * 0.4, lbm)); }
  let protein = Math.round(lbm * o.protein), carbs = o.carbs;
  let fat = Math.round((calories - carbs * 4 - protein * 4) / 9);
  let adjusted = false;
  if (fat < 20) { protein = Math.max(0, Math.round((calories - carbs * 4 - 20 * 9) / 4)); fat = 20; adjusted = true; }
  const kc = { carbs: carbs * 4, protein: protein * 4, fat: fat * 9 };
  const total = kc.carbs + kc.protein + kc.fat;
  return { bmr: bmr, tdee: tdee, calories: calories, lbm: lbm, carbs: carbs, protein: protein, fat: fat, kc: kc, pct: { carbs: kc.carbs / total * 100, protein: kc.protein / total * 100, fat: kc.fat / total * 100 }, adjusted: adjusted };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function fmt(n) { return Math.round(n).toLocaleString('en-US'); }

function calculate() {
  const age = parseFloat($('age').value), weight = parseFloat($('weight').value), feet = parseFloat($('feet').value), inches = parseFloat($('inches').value) || 0;
  if (!(age > 0) || !(weight > 0) || !(feet > 0)) { showResults(false); return; }
  const o = { sex: $('sex').value, age: age, feet: feet, inches: inches, weightLb: weight, bodyfat: parseFloat($('bodyfat').value) || 0, activity: parseFloat($('activity').value), goal: parseFloat($('goal').value), carbs: parseFloat($('carbs').value), protein: parseFloat($('protein').value) };
  const r = computeKeto(o);
  $('resultLabel').textContent = 'Daily Calories on Keto';
  $('resultValueDisplay').textContent = fmt(r.calories) + ' kcal';
  $('resultNote').textContent = r.carbs + ' g net carbs · ' + r.protein + ' g protein · ' + r.fat + ' g fat';
  const warn = $('warnBox');
  if (r.calories < 1200) { warn.style.display = 'block'; warn.textContent = 'This target is below 1,200 calories, which is generally not recommended without medical supervision. Choose a smaller deficit.'; }
  else if (r.adjusted) { warn.style.display = 'block'; warn.textContent = 'Protein was lowered so that fat stays above 20 g. Consider a smaller deficit or a lower protein level.'; }
  else warn.style.display = 'none';
  const rows = [
    ['Basal metabolic rate (BMR)', fmt(r.bmr) + ' kcal'], ['Maintenance calories (TDEE)', fmt(r.tdee) + ' kcal'], ['Lean body mass used', (r.lbm * 2.20462).toFixed(0) + ' lb (' + r.lbm.toFixed(0) + ' kg)'],
    ['SUB:Daily calories', fmt(r.calories) + ' kcal'],
    ['Net carbs', r.carbs + ' g · ' + fmt(r.kc.carbs) + ' kcal · ' + r.pct.carbs.toFixed(0) + '%'],
    ['Protein', r.protein + ' g · ' + fmt(r.kc.protein) + ' kcal · ' + r.pct.protein.toFixed(0) + '%'],
    ['Fat', r.fat + ' g · ' + fmt(r.kc.fat) + ' kcal · ' + r.pct.fat.toFixed(0) + '%']
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart([r.kc.carbs, r.kc.protein, r.kc.fat]);
}
function drawChart(d) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(d); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut',
    data: { labels: ['Net carbs', 'Protein', 'Fat'], datasets: [{ data: d, backgroundColor: ['hsl(35, 90%, 55%)', 'hsl(215, 70%, 40%)', 'hsl(150, 55%, 42%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + Math.round(c.raw) + ' kcal'; } } } } } });
}
function clearForm() { ['age', 'feet', 'inches', 'weight', 'bodyfat'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeKeto };
'''
