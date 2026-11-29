from calc_builder import money, num, select, pair
def sig(id, label, a, b, tip):
    return select(id, label, [('none', 'Not sure / skip', True), ('boy', a, False), ('girl', b, False)], tip)
FORM = (
 pair(num('age', 'Mother\'s Age at Conception', 29, 'Your age in years when the baby was conceived.', 14, 55, 1),
      num('year', 'Year of Conception', 2026, 'The calendar year the baby was conceived.', 2000, 2100, 1))
 + pair(sig('heart', 'Baby\'s Heart Rate', 'Under 140 bpm', '140 bpm or higher', 'A folk tale says a faster heartbeat means a girl. Research found no link.'),
        sig('carry', 'How You Carry', 'Low, in the belly', 'High, in the chest', 'A folk tale says carrying high means a girl and low means a boy. It is not reliable.'))
 + pair(sig('sick', 'Morning Sickness', 'Mild or none', 'Severe', 'A folk tale says severe sickness means a girl. Studies show a weak association at best.'),
        sig('crave', 'Cravings', 'Salty, sour or meat', 'Sweet', 'A folk tale says sweet cravings mean a girl and salty ones a boy.'))
)
NOTE = 'For fun only. The real chance of a boy or girl is about 51% to 49%, and none of these methods predict better than a coin flip. Only a prenatal blood test (NIPT) or an ultrasound can tell you the sex.'
BODY = '''<h2>About the Baby Gender Predictor</h2>
      <p>This baby gender predictor is a <strong>just-for-fun</strong> tool. It combines the Mayan gender method with a score from popular old wives' tales: your baby's heart rate, how you carry, morning sickness and cravings. Enter your details to see whether the folk signs point to a boy or a girl. Be aware that <strong>none of these methods has been proven</strong> to work. In the real world, about 51% of babies born in the United States are boys, and a guess from any folk method is right about half of the time. Updated November 27, 2026.</p>

      <h2>How This Predictor Works</h2>
      <h3>1. The Mayan gender method</h3>
      <p>Add the mother's age at conception to the year of conception. If the total is <strong>even, the prediction is a girl</strong>; if it is <strong>odd, the prediction is a boy</strong>.</p>
      <div class="example">
        <p><strong>Example:</strong> A mother aged 29 who conceives in 2026.</p>
        <p>29 + 2026 = 2055, which is odd, so the Mayan method predicts a <strong>boy</strong>.</p>
      </div>
      <h3>2. Old wives' tales score</h3>
      <p>Each sign you choose adds one point for a boy or a girl:</p>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Folk sign</th><th>Said to mean a boy</th><th>Said to mean a girl</th></tr></thead>
        <tbody>
          <tr><td>Baby's heart rate</td><td>Under 140 beats per minute</td><td>140 beats per minute or higher</td></tr>
          <tr><td>How you carry</td><td>Low and out front</td><td>High and wide</td></tr>
          <tr><td>Morning sickness</td><td>Mild or none</td><td>Severe</td></tr>
          <tr><td>Cravings</td><td>Salty, sour or meat</td><td>Sweet</td></tr>
        </tbody></table></div>
      <p>The side with more points gets the "fun prediction". A tie is "too close to call".</p>

      <h2>What the Science Says</h2>
      <ul>
        <li><strong>The real odds:</strong> About 105 boys are born for every 100 girls, so roughly 51% of births are boys.</li>
        <li><strong>Heart rate:</strong> Studies that compared fetal heart rate with sex found no useful difference before birth.</li>
        <li><strong>Carrying high or low:</strong> It reflects your muscle tone, body shape and whether this is your first pregnancy, not baby's sex.</li>
        <li><strong>Chinese and Mayan charts:</strong> They have no scientific support. Printed versions of the Chinese gender chart even disagree with each other.</li>
      </ul>

      <h2>Ways to Find Out for Real</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Method</th><th>When</th><th>How reliable</th></tr></thead>
        <tbody>
          <tr><td>Cell-free DNA blood test (NIPT)</td><td>From about 10 weeks</td><td>More than 99% accurate for sex</td></tr>
          <tr><td>Anatomy ultrasound</td><td>About 18 to 22 weeks</td><td>Usually clear, depends on baby's position</td></tr>
          <tr><td>Amniocentesis or CVS</td><td>10 to 20 weeks</td><td>Accurate, offered only when medically needed</td></tr>
        </tbody></table></div>
      <p>Sex can be reported by NIPT whether or not you want to know, so tell your provider if you want to keep it a surprise. Plan your pregnancy timeline with the <a href="due-date-calculator.html">due date calculator</a>, and see when conception likely happened with the <a href="conception-calculator.html">conception calculator</a>.</p>'''
FAQS = [
 ('How accurate is a baby gender predictor?', 'Folk methods and online predictors are right about half the time, the same as guessing. Only a prenatal blood test (NIPT) or an ultrasound can reliably show the sex.'),
 ('How does the Mayan gender prediction work?', 'Add the mother\'s age at conception to the year of conception. An even total predicts a girl and an odd total predicts a boy. It is a traditional game with no scientific basis.'),
 ('Does a high or low baby heart rate predict gender?', 'No. A folk tale says 140 bpm or more means a girl, but studies show fetal heart rate does not differ meaningfully by sex.'),
 ('Does carrying high or low show if it is a boy or girl?', 'No. How you carry depends on your muscle tone, your height, your uterus position and whether you have had children before.'),
 ('When can I find out the baby\'s sex?', 'A cell-free DNA blood test can show it from about 10 weeks. An ultrasound usually shows it at the anatomy scan around 18 to 22 weeks.'),
 ('What are the odds of having a boy or girl?', 'About 51% boy and 49% girl in the United States, roughly 105 boys born for every 100 girls.'),
 ('Why do the Chinese gender charts give different answers?', 'Several versions are in use online and they do not match for many ages and months. That is one more sign it should be treated as entertainment.'),
 ('Does this calculator store my information?', 'No. The calculation runs in your browser and nothing you enter is sent anywhere.'),
]
SPEC = dict(
 meta_title='Baby Gender Predictor: Boy or Girl? (Just for Fun)',
 desc='Fun baby gender predictor using the Mayan method and old wives tales. Get a boy or girl guess, plus the real odds and accurate ways to find out.',
 h1='Baby Gender Predictor', sub='Boy or girl? A fun guess from the Mayan method and folk signs',
 banner='Enter your age at conception, the year and any folk signs you have noticed. This is for fun and is not a medical test.',
 card_title='Your Details', placeholder='Enter your details', chart_title='Boy vs Girl Signs',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('due-date-calculator','Due Date Calculator'),('conception-calculator','Conception Calculator'),('pregnancy-calculator','Pregnancy Calculator'),('ovulation-calculator','Ovulation Calculator'),('baby-growth-percentile-calculator','Baby Growth Percentile Calculator'),('pregnancy-weight-gain-calculator','Pregnancy Weight Gain Calculator')],
 sources=[('CDC National Vital Statistics: Births','https://www.cdc.gov/nchs/products/nvsr.htm'),('ACOG: Prenatal genetic screening tests','https://www.acog.org/womens-health/faqs/prenatal-genetic-screening-tests'),('March of Dimes: Pregnancy','https://www.marchofdimes.org/pregnancy'),('NIH MedlinePlus: Prenatal testing','https://medlineplus.gov/prenataltesting.html')],
 disclaimer='For entertainment only. This tool does not determine your baby sex and is not medical advice. Ask your healthcare provider about NIPT or ultrasound.',
 footer_tag='Baby Tool', home_label='Baby Gender Predictor', home_after='pregnancy-weight-gain-calculator',
 kw='baby gender predictor boy or girl mayan gender chart old wives tales chinese gender prediction fun', hub='health-and-fitness-calculators', hub_after='pregnancy-weight-gain-calculator',
)
JS = r'''// Baby Gender Predictor (entertainment): Mayan method + folk-sign score. No scientific basis.
let state = { chart: null };
function computeGender(o) {
  const mayan = (o.age + o.year) % 2 === 0 ? 'girl' : 'boy';
  let boy = mayan === 'boy' ? 1 : 0, girl = mayan === 'girl' ? 1 : 0;
  ['heart', 'carry', 'sick', 'crave'].forEach(function (k) { if (o[k] === 'boy') boy++; else if (o[k] === 'girl') girl++; });
  const result = boy > girl ? 'boy' : girl > boy ? 'girl' : 'tie';
  return { mayan: mayan, boy: boy, girl: girl, result: result, sum: o.age + o.year };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function calculate() {
  const age = parseInt($('age').value, 10), year = parseInt($('year').value, 10);
  if (!(age > 0) || !(year > 1900)) { showResults(false); return; }
  const o = { age: age, year: year, heart: $('heart').value, carry: $('carry').value, sick: $('sick').value, crave: $('crave').value };
  const r = computeGender(o);
  $('resultLabel').textContent = 'Fun Prediction';
  $('resultValueDisplay').textContent = r.result === 'boy' ? 'It\'s a Boy! 💙' : r.result === 'girl' ? 'It\'s a Girl! 💗' : 'Too Close to Call';
  $('resultNote').textContent = r.boy + ' boy sign' + (r.boy === 1 ? '' : 's') + ' · ' + r.girl + ' girl sign' + (r.girl === 1 ? '' : 's');
  const warn = $('warnBox'); warn.style.display = 'block';
  warn.textContent = 'Just for fun: the true odds are about 51% boy and 49% girl, and these methods are no better than a coin flip. A blood test (NIPT) or ultrasound can tell you for sure.';
  const rows = [
    ['Age at conception + year', o.age + ' + ' + o.year + ' = ' + r.sum + (r.sum % 2 === 0 ? ' (even)' : ' (odd)')],
    ['Mayan method says', r.mayan === 'boy' ? 'Boy' : 'Girl'],
    ['Heart rate sign', o.heart === 'none' ? 'Skipped' : (o.heart === 'boy' ? 'Boy' : 'Girl')],
    ['Carrying sign', o.carry === 'none' ? 'Skipped' : (o.carry === 'boy' ? 'Boy' : 'Girl')],
    ['Morning sickness sign', o.sick === 'none' ? 'Skipped' : (o.sick === 'boy' ? 'Boy' : 'Girl')],
    ['Cravings sign', o.crave === 'none' ? 'Skipped' : (o.crave === 'boy' ? 'Boy' : 'Girl')],
    ['SUB:Total', r.boy + ' boy · ' + r.girl + ' girl']
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart(r.boy, r.girl);
}
function drawChart(b, g) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(b, g); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'bar',
    data: { labels: ['Boy signs', 'Girl signs'], datasets: [{ data: [b, g], backgroundColor: ['hsl(205, 80%, 55%)', 'hsl(330, 75%, 65%)'], borderRadius: 6 }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, ticks: { stepSize: 1 }, suggestedMax: 5 } } } });
}
function clearForm() { ['age', 'year'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeGender };
'''
