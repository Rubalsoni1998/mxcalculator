# -*- coding: utf-8 -*-
"""Extra content for thin health calculators. Applied by apply_depth.py. Part B: health, pregnancy, fitness."""

DEPTH_B = {}

DEPTH_B["lean-body-mass-calculator"] = dict(
 sections="""<h2>Comparing the Three Formulas</h2>
<p>For a man who is 180 cm tall and weighs 80 kg, the formulas give different answers:</p>
<table><thead><tr><th>Formula</th><th>Lean body mass</th><th>Implied body fat</th></tr></thead><tbody>
<tr><td>Boer</td><td>61.4 kg</td><td>23.2%</td></tr>
<tr><td>James</td><td>62.7 kg</td><td>21.6%</td></tr>
<tr><td>Hume</td><td>57.8 kg</td><td>27.8%</td></tr></tbody></table>
<p>A spread of several kilograms is normal. The formulas use only height, weight and sex, so they cannot see your real body composition.</p>
<h2>Lean Mass Is Not the Same as Muscle</h2>
<p>Lean body mass includes muscle, bone, organs, skin and body water. It is everything except fat. Because water shifts day to day, lean mass readings can move by a kilogram or more without any change in muscle.</p>
<h2>Measuring It More Directly</h2>
<ul><li><strong>DEXA scan:</strong> a low-dose X-ray scan that is commonly treated as a reference method.</li><li><strong>Bioelectrical impedance scales:</strong> convenient, but readings depend on hydration, meals and exercise.</li><li><strong>Skinfold calipers:</strong> inexpensive, but accuracy depends on the person taking the measurement.</li></ul>
<h2>Mistakes to Avoid</h2>
<ul><li>Treating a formula estimate as a measurement.</li><li>Comparing results from different formulas week to week. Pick one and stay with it.</li><li>Chasing a number. Strength, waist size and how clothes fit are useful checks alongside it.</li></ul>""",
 faqs=[dict(q="How do I calculate lean body mass?", a="Subtract fat mass from total weight. If you do not know your body fat percentage, formulas like Boer estimate lean mass from height, weight and sex. For an 80 kg man who is 180 cm, Boer gives about 61.4 kg."),
       dict(q="Why do different formulas give different results?", a="Each formula was fitted to a different group of people, so they weight height and weight differently. The same person can see results several kilograms apart.")],
 sources=[])

DEPTH_B["pregnancy-calculator"] = dict(
 sections="""<h2>How Long Is a Full-Term Pregnancy?</h2>
<table><thead><tr><th>Term</th><th>Gestational age</th></tr></thead><tbody>
<tr><td>Early term</td><td>37 weeks 0 days to 38 weeks 6 days</td></tr>
<tr><td>Full term</td><td>39 weeks 0 days to 40 weeks 6 days</td></tr>
<tr><td>Late term</td><td>41 weeks 0 days to 41 weeks 6 days</td></tr>
<tr><td>Post-term</td><td>42 weeks 0 days and later</td></tr></tbody></table>
<p>A due date is an estimate. Only a small share of babies, roughly 4 in 100, arrive on the exact due date.</p>
<h2>Common Prenatal Timing</h2>
<table><thead><tr><th>Approximate time</th><th>What often happens</th></tr></thead><tbody>
<tr><td>11 to 14 weeks</td><td>First-trimester ultrasound and screening, if offered</td></tr>
<tr><td>18 to 22 weeks</td><td>Anatomy ultrasound</td></tr>
<tr><td>24 to 28 weeks</td><td>Glucose screening for gestational diabetes</td></tr>
<tr><td>36 to 37 weeks</td><td>Group B strep testing, in many practices</td></tr></tbody></table>
<p>Schedules vary by country and provider, so follow your own care team's plan.</p>
<h2>Mistakes When Dating a Pregnancy</h2>
<ul><li>Counting from conception instead of the first day of the last period, which makes the date about two weeks off.</li><li>Assuming a 28-day cycle. If your cycle is much longer or shorter, the estimate shifts.</li><li>Ignoring an early ultrasound. First-trimester scans are generally the most accurate way to date a pregnancy, and your provider may adjust the due date based on one.</li></ul>""",
 faqs=[dict(q="How is a due date calculated?", a="The standard method adds 280 days (40 weeks) to the first day of the last menstrual period. If your cycle is not 28 days, or an early ultrasound disagrees, your provider may adjust it."),
       dict(q="Why do I count weeks from my last period and not from conception?", a="The last period date is usually known and conception is not. Counting from it means you are considered about two weeks pregnant at the moment of conception.")],
 sources=[])

DEPTH_B["pregnancy-conception-calculator"] = dict(
 sections="""<h2>Another Worked Example: Working Back From a Due Date</h2>
<div class="example"><p>For a due date of June 1, 2027, the last period would have started about August 25, 2026 (280 days earlier), and conception would have been around September 8, 2026 (266 days earlier). Because sperm can survive for several days, the real conception day could fall within about a week of that date.</p></div>
<h2>IVF and Embryo Transfer Dates</h2>
<p>After IVF, dating uses the transfer date and the age of the embryo. For a day-5 blastocyst transfer, the due date is about 261 days after the transfer date, and for a day-3 embryo about 263 days.</p>
<h2>What Makes Conception Dates Uncertain</h2>
<ul><li>Sperm can survive for up to about five days, while an egg survives for 12 to 24 hours.</li><li>Ovulation timing varies from cycle to cycle, even in regular cycles.</li><li>Implantation happens roughly 6 to 12 days after ovulation, so a pregnancy test is usually reliable only from around the time of a missed period.</li></ul>
<h2>When Dates and Scans Disagree</h2>
<p>If a first-trimester ultrasound differs from the last-period date by more than about a week, providers typically use the scan date. Ask your provider which due date to follow.</p>""",
 faqs=[dict(q="Can a conception calculator tell me the exact day?", a="No. It gives a likely window based on cycle data or the due date. Sperm survival and ovulation variability mean the actual day can differ by several days."),
       dict(q="How is the due date calculated after IVF?", a="It counts from the embryo transfer date and the embryo's age. For a day-5 blastocyst the due date is about 261 days after transfer.")],
 sources=[])

DEPTH_B["period-calculator"] = dict(
 sections="""<h2>What Cycle Length Is Typical?</h2>
<table><thead><tr><th>Measure</th><th>Typical range</th></tr></thead><tbody>
<tr><td>Cycle length (adults)</td><td>21 to 35 days</td></tr>
<tr><td>Cycle length (teens)</td><td>21 to 45 days</td></tr>
<tr><td>Bleeding length</td><td>2 to 7 days</td></tr>
<tr><td>Cycle-to-cycle variation</td><td>A few days is common</td></tr></tbody></table>
<h2>Predicting From Several Cycles</h2>
<div class="example"><p>If your last four cycles were 28, 30, 29 and 31 days, the average is 29.5 days. The prediction is therefore best treated as a window of a few days around the average, not a single date.</p></div>
<h2>Common Mistakes</h2>
<ul><li>Counting the cycle from the end of bleeding. A cycle starts on the first day of full flow.</li><li>Predicting from one cycle only. Use at least three to six cycles.</li><li>Using the prediction for contraception. Cycle dates cannot reliably prevent pregnancy.</li></ul>
<h2>Signs to Mention to a Clinician</h2>
<ul><li>Missing three or more periods in a row when not pregnant.</li><li>Soaking through a pad or tampon every hour for several hours, or passing large clots.</li><li>Bleeding between periods or after sex, or periods that suddenly become much more painful.</li></ul>""",
 faqs=[dict(q="How many days is a normal menstrual cycle?", a="For most adults a cycle is 21 to 35 days, counted from the first day of one period to the first day of the next. Teens often have somewhat longer cycles."),
       dict(q="Why is my period late?", a="Stress, travel, illness, weight changes, hormonal conditions and pregnancy can all delay a period. If you have missed several periods or are worried, speak with a clinician.")],
 sources=[])

DEPTH_B["ovulation-calculator"] = dict(
 sections="""<h2>Ovulation Day by Cycle Length</h2>
<table><thead><tr><th>Cycle length</th><th>Estimated ovulation</th><th>Fertile window</th></tr></thead><tbody>
<tr><td>24 days</td><td>Day 10</td><td>Days 5 to 10</td></tr>
<tr><td>26 days</td><td>Day 12</td><td>Days 7 to 12</td></tr>
<tr><td>28 days</td><td>Day 14</td><td>Days 9 to 14</td></tr>
<tr><td>30 days</td><td>Day 16</td><td>Days 11 to 16</td></tr>
<tr><td>32 days</td><td>Day 18</td><td>Days 13 to 18</td></tr>
<tr><td>35 days</td><td>Day 21</td><td>Days 16 to 21</td></tr></tbody></table>
<p>These estimates assume a luteal phase of about 14 days, which is the average. Many people have a luteal phase between 12 and 16 days.</p>
<h2>Why Day 14 Is Not Universal</h2>
<p>Ovulation happens about two weeks <em>before</em> the next period, not two weeks after the last one. A person with a 32-day cycle ovulates around day 18, so assuming day 14 would place the fertile window too early.</p>
<h2>Mistakes to Avoid</h2>
<ul><li>Using one calculator result as proof of ovulation. Confirm with ovulation tests or temperature tracking.</li><li>Relying on the calculation for contraception.</li><li>Assuming cycles never change. Stress, illness and travel can shift ovulation.</li></ul>""",
 faqs=[dict(q="How many days before my period do I ovulate?", a="On average about 14 days before the next period starts, though the luteal phase ranges from roughly 12 to 16 days."),
       dict(q="How long is the fertile window?", a="About six days: the five days before ovulation and the day of ovulation. An egg survives roughly a day, while sperm can survive up to about five days.")],
 sources=[])

DEPTH_B["body-surface-area-calculator"] = dict(
 sections="""<h2>Comparing the Formulas</h2>
<table><thead><tr><th>Person</th><th>Mosteller</th><th>Du Bois</th><th>Haycock</th></tr></thead><tbody>
<tr><td>160 cm, 55 kg</td><td>1.56 m²</td><td>1.56 m²</td><td>1.57 m²</td></tr>
<tr><td>170 cm, 70 kg</td><td>1.82 m²</td><td>1.81 m²</td><td>1.83 m²</td></tr>
<tr><td>180 cm, 90 kg</td><td>2.12 m²</td><td>2.10 m²</td><td>2.14 m²</td></tr></tbody></table>
<p>The formulas usually agree within a few percent for adults of typical build. Differences grow at the extremes of height and weight.</p>
<h2>Why Body Surface Area Is Used</h2>
<p>Clinicians use BSA to scale some treatments, cardiac index and other measurements for body size. This calculator is for information only. Medication doses must be set by the treating clinician and pharmacist, never from an online calculation.</p>
<h2>Mistakes to Avoid</h2>
<ul><li>Mixing units. Mosteller expects centimeters and kilograms, so convert inches and pounds first.</li><li>Comparing values calculated with different formulas.</li><li>Using BSA to choose a medicine dose without professional guidance.</li></ul>""",
 faqs=[dict(q="What is a normal body surface area?", a="Adults commonly fall between about 1.6 and 2.0 m². The figure depends on height and weight, and it is typically somewhat higher for men than women."),
       dict(q="Which BSA formula should I use?", a="Mosteller is the simplest and widely used. Du Bois and Haycock give similar results for most adults. Use the formula your clinician or protocol specifies.")],
 sources=[])

DEPTH_B["overweight-calculator"] = dict(
 sections="""<h2>A Second Worked Example</h2>
<div class="example"><p>A person who is 5 ft 4 in (64 in) and weighs 175 lb has a BMI of 703 × 175 ÷ 64² = 30.0. A BMI of 25 at that height corresponds to 25 × 64² ÷ 703 = 145.7 lb, so the gap is about 29 lb. A 5% loss would be 8.75 lb and a 10% loss 17.5 lb.</p></div>
<h2>What a Safe Pace Looks Like</h2>
<p>Public health guidance generally describes a gradual loss of about 1 to 2 pounds (0.5 to 1 kg) per week as a realistic pace. Losing even 5% to 10% of body weight can improve blood pressure, blood sugar and cholesterol for many people.</p>
<h2>Timeline Example</h2>
<table><thead><tr><th>Starting weight</th><th>5% loss</th><th>10% loss</th><th>At 1 lb a week</th></tr></thead><tbody>
<tr><td>175 lb</td><td>8.75 lb</td><td>17.5 lb</td><td>about 9 to 18 weeks</td></tr>
<tr><td>200 lb</td><td>10 lb</td><td>20 lb</td><td>about 10 to 20 weeks</td></tr>
<tr><td>250 lb</td><td>12.5 lb</td><td>25 lb</td><td>about 13 to 25 weeks</td></tr></tbody></table>
<h2>Mistakes to Avoid</h2>
<ul><li>Treating the BMI threshold as a deadline. Intermediate goals are easier to sustain.</li><li>Ignoring waist size, blood pressure and blood tests, which say more about health risk than weight alone.</li><li>Starting a very low-calorie plan without medical advice.</li></ul>""",
 faqs=[dict(q="How much weight do I need to lose to leave the overweight range?", a="Find the weight at a BMI of 25 for your height (25 × height in inches² ÷ 703 for pounds) and subtract it from your current weight. At 5 ft 4 in, that is about 145.7 lb."),
       dict(q="Is losing 10% of my weight enough?", a="Often it is a meaningful health gain even if BMI stays above 25. Many guidelines treat a 5% to 10% loss as a worthwhile first goal.")],
 sources=[])

DEPTH_B["pregnancy-weight-gain-calculator"] = dict(
 sections="""<h2>Recommended Gain by Pre-Pregnancy BMI (One Baby)</h2>
<table><thead><tr><th>Pre-pregnancy BMI</th><th>Total gain</th><th>Weekly gain, 2nd and 3rd trimester</th></tr></thead><tbody>
<tr><td>Under 18.5</td><td>28 to 40 lb</td><td>1 to 1.3 lb</td></tr>
<tr><td>18.5 to 24.9</td><td>25 to 35 lb</td><td>0.8 to 1 lb</td></tr>
<tr><td>25 to 29.9</td><td>15 to 25 lb</td><td>0.5 to 0.7 lb</td></tr>
<tr><td>30 or higher</td><td>11 to 20 lb</td><td>0.4 to 0.6 lb</td></tr></tbody></table>
<p>These are the Institute of Medicine (now National Academies) ranges used by many clinicians. For twins, the ranges are higher, for example 37 to 54 lb for a pre-pregnancy BMI in the normal range.</p>
<h2>Worked Example</h2>
<div class="example"><p>A person who is 5 ft 6 in and 150 lb before pregnancy has a BMI of 24.2, so the recommended range is 25 to 35 lb. That would mean a delivery-time weight of about 175 to 185 lb. Gain in the first trimester is usually small, about 1 to 4 lb.</p></div>
<h2>Calories: "Eating for Two" Is a Myth</h2>
<p>Guidance generally suggests no extra calories in the first trimester, about 340 extra calories a day in the second and about 450 in the third. That is roughly a snack and a half, not a second meal.</p>
<h2>Mistakes to Avoid</h2>
<ul><li>Using your current weight instead of your pre-pregnancy weight to find your BMI category.</li><li>Comparing your gain with a friend's. Needs depend on starting weight, number of babies and health history.</li><li>Dieting during pregnancy without medical advice.</li></ul>
<p>Contact your provider promptly if you notice sudden swelling of the face or hands, severe headaches or vision changes, since these can be signs of a serious condition.</p>""",
 faqs=[dict(q="How much weight should I gain in pregnancy?", a="It depends on your pre-pregnancy BMI. For a BMI of 18.5 to 24.9, 25 to 35 lb is recommended for one baby, with lower ranges for higher BMIs and higher ranges for underweight."),
       dict(q="How many extra calories do I need while pregnant?", a="Typical guidance is none in the first trimester, about 340 more per day in the second and about 450 more in the third. Your provider may advise differently.")],
 sources=[])

DEPTH_B["gfr-calculator"] = dict(
 sections="""<h2>Staging Uses Two Measures</h2>
<p>Kidney disease staging combines eGFR with albuminuria, the amount of albumin in urine.</p>
<table><thead><tr><th>Albuminuria category</th><th>Urine albumin-to-creatinine ratio</th></tr></thead><tbody>
<tr><td>A1 (normal to mildly increased)</td><td>Under 30 mg/g</td></tr>
<tr><td>A2 (moderately increased)</td><td>30 to 300 mg/g</td></tr>
<tr><td>A3 (severely increased)</td><td>Over 300 mg/g</td></tr></tbody></table>
<p>A diagnosis of chronic kidney disease generally requires abnormal results lasting more than three months, so a single low reading does not confirm it.</p>
<h2>Things That Can Make eGFR Misleading</h2>
<ul><li>Very high muscle mass, or creatine supplements, can raise creatinine and lower eGFR without kidney damage.</li><li>Very low muscle mass, amputations or some diets can make eGFR look better than it is.</li><li>Dehydration, recent illness and some medicines can temporarily change the result.</li></ul>
<h2>Units and Entry Mistakes</h2>
<ul><li>Creatinine is reported as mg/dL in the US and µmol/L in many other countries. 1 mg/dL equals 88.4 µmol/L.</li><li>Use serum creatinine from a blood test, not urine.</li><li>eGFR is an estimate. Your clinician may add cystatin C or a measured test when precision matters.</li></ul>""",
 faqs=[dict(q="What is a normal eGFR?", a="For younger adults, 90 or above is generally considered normal. eGFR drifts down gradually with age, so a slightly lower number may be expected in older adults. Only a clinician can interpret it for you."),
       dict(q="Does a low eGFR mean I have kidney disease?", a="Not necessarily. One low result can come from dehydration, illness or muscle mass. Diagnosis normally needs repeated tests over at least three months and often a urine test.")],
 sources=[])

DEPTH_B["healthy-weight-calculator"] = dict(
 sections="""<h2>Healthy Weight Range by Height (Adults)</h2>
<table><thead><tr><th>Height</th><th>BMI 18.5 to 24.9</th></tr></thead><tbody>
<tr><td>5 ft 0 in</td><td>95 to 128 lb</td></tr>
<tr><td>5 ft 4 in</td><td>108 to 145 lb</td></tr>
<tr><td>5 ft 8 in</td><td>122 to 164 lb</td></tr>
<tr><td>6 ft 0 in</td><td>136 to 184 lb</td></tr></tbody></table>
<h2>Waist Size Adds Context</h2>
<p>Health agencies commonly flag a waist over 40 inches (102 cm) for men and over 35 inches (88 cm) for women as linked with higher risk, even when BMI looks fine.</p>
<h2>Where the Range Can Mislead</h2>
<ul><li>Some research suggests risk begins at lower BMI values for people of Asian descent, and the World Health Organization notes lower action points for some populations.</li><li>Muscular people may sit above the range with little excess fat.</li><li>For older adults, a BMI at the upper end of the range is not always a concern. Ask a clinician what suits you.</li></ul>
<h2>Mistakes to Avoid</h2>
<ul><li>Aiming for the very bottom of the range.</li><li>Using the range for children or pregnancy, where different charts apply.</li><li>Ignoring how you feel, your energy and your lab results.</li></ul>""",
 faqs=[dict(q="What is a healthy weight for my height?", a="Most adult guidelines use a BMI of 18.5 to 24.9. At 5 ft 8 in, that is about 122 to 164 lb. It is a screening range, not a personal target."),
       dict(q="Should I aim for the middle of the range?", a="There is no single right spot. Where you are comfortably healthy depends on your build, age and medical history, so discuss it with a clinician.")],
 sources=[])

DEPTH_B["body-type-calculator"] = dict(
 sections="""<h2>Waist-to-Hip Ratio Risk Levels</h2>
<table><thead><tr><th>Group</th><th>Higher abdominal fat distribution</th></tr></thead><tbody>
<tr><td>Men</td><td>Waist-to-hip ratio above 0.90</td></tr>
<tr><td>Women</td><td>Waist-to-hip ratio above 0.85</td></tr></tbody></table>
<p>These are World Health Organization thresholds. A ratio above them is linked with higher cardiometabolic risk, though it is a screening measure and not a diagnosis.</p>
<h2>About "Somatotypes"</h2>
<p>Labels such as ectomorph, mesomorph and endomorph come from an older classification of physique. They are not a scientific measure of health and cannot predict how your body responds to training or diet, so treat them as descriptions of build, not rules.</p>
<h2>Measuring Correctly</h2>
<ul><li><strong>Waist:</strong> measure midway between the lowest rib and the top of the hip bone, after breathing out normally.</li><li><strong>Hips:</strong> measure around the widest part of the buttocks.</li><li>Use a flexible tape, keep it level and snug but not tight, and measure on bare skin or thin clothing.</li></ul>
<h2>Mistakes to Avoid</h2>
<ul><li>Measuring over thick clothing or after a large meal.</li><li>Pulling the tape tight, which lowers the number.</li><li>Treating shape alone as health. Habits, blood pressure and lab tests matter too.</li></ul>""",
 faqs=[dict(q="What is a healthy waist-to-hip ratio?", a="The WHO identifies a ratio above 0.90 for men and above 0.85 for women as higher risk for abdominal fat distribution."),
       dict(q="Is apple or pear shape more risky?", a="Fat stored around the abdomen (an apple shape) is generally linked with more cardiometabolic risk than fat stored at the hips and thighs, but individual risk depends on many factors.")],
 sources=[])

DEPTH_B["target-heart-rate-calculator"] = dict(
 sections="""<h2>Karvonen Method: Worked Example</h2>
<p>The Karvonen method uses your resting heart rate, so it adjusts for fitness. Target = (max heart rate − resting heart rate) × intensity + resting heart rate.</p>
<div class="example"><p>A 40-year-old with a resting heart rate of 60 has an estimated maximum of 220 − 40 = 180, so the reserve is 120. At 50% intensity the target is 60 + 0.50 × 120 = <strong>120 bpm</strong>, at 70% it is <strong>144 bpm</strong>, and at 85% it is <strong>162 bpm</strong>.</p></div>
<h2>Two Estimates of Maximum Heart Rate</h2>
<table><thead><tr><th>Age 55</th><th>Formula</th><th>Max HR</th></tr></thead><tbody>
<tr><td>Traditional</td><td>220 − age</td><td>165 bpm</td></tr>
<tr><td>Tanaka</td><td>208 − 0.7 × age</td><td>169.5 bpm</td></tr></tbody></table>
<h2>Intensity Guide</h2>
<p>Health guidance commonly describes about 50% to 70% of maximum heart rate as moderate intensity and 70% to 85% as vigorous intensity. You can also use the talk test: at moderate effort you can talk but not sing.</p>
<h2>Cautions</h2>
<ul><li>Beta blockers and some other medicines lower heart rate, so these zones may not apply to you.</li><li>Formulas are population averages. Real maximum heart rate can differ by 10 to 20 beats.</li><li>Stop and seek medical help for chest pain, severe breathlessness, faintness or an irregular heartbeat.</li></ul>""",
 faqs=[dict(q="What is my target heart rate for exercise?", a="A common guide is 50% to 70% of maximum heart rate for moderate exercise and 70% to 85% for vigorous exercise. For age 40 with an estimated maximum of 180, moderate is about 90 to 126 bpm."),
       dict(q="Is 220 minus age accurate?", a="It is a rough average and can be off by 10 to 20 beats per minute for an individual. The Tanaka formula is sometimes preferred for adults, and a supervised exercise test is the most accurate.")],
 sources=[])

DEPTH_B["conception-calculator"] = dict(
 sections="""<h2>Conception Is Not the Same as Implantation</h2>
<p>Conception (fertilization) normally happens within a day of ovulation. The embryo then travels to the uterus and implants about 6 to 12 days after ovulation. Pregnancy tests detect the hormone hCG, which only starts rising after implantation.</p>
<h2>Another Worked Example</h2>
<div class="example"><p>For a due date of August 15, 2027, subtracting 266 days gives a likely conception date near November 22, 2026, and subtracting 280 days gives a last period start near November 8, 2026.</p></div>
<h2>When a Scan Changes the Dates</h2>
<p>If an early ultrasound differs from the last-period date by more than about 5 to 7 days (depending on how far along you are), clinicians usually move the due date to match the scan. In that case the calculator should use the scan-based due date.</p>
<h2>Mistakes to Avoid</h2>
<ul><li>Treating the estimate as one exact day.</li><li>Using a last period date for someone with irregular cycles without checking an ultrasound.</li><li>Using the result for legal or paternity decisions. Those need clinical and, where relevant, genetic evidence.</li></ul>""",
 faqs=[dict(q="How soon after conception can I take a pregnancy test?", a="Most home tests work best from the day of a missed period, around 14 days after ovulation. Some detect pregnancy a few days earlier, but results can be falsely negative if taken too soon."),
       dict(q="How accurate is a conception date estimate?", a="It is usually accurate to within about a week. Ovulation timing and sperm survival make a single exact day unrealistic.")],
 sources=[])
