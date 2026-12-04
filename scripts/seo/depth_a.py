# -*- coding: utf-8 -*-
"""Extra content (sections, FAQs, sources) for thin calculator pages. Applied by apply_depth.py. Part A: math, utility, fitness."""

DEPTH_A = {}

DEPTH_A["conversion-calculator"] = dict(
 sections="""<h2>Conversions People Look Up Most</h2>
<table><thead><tr><th>From</th><th>To</th><th>Multiply by</th></tr></thead><tbody>
<tr><td>Miles</td><td>Kilometers</td><td>1.609344</td></tr>
<tr><td>Kilometers</td><td>Miles</td><td>0.621371</td></tr>
<tr><td>Pounds</td><td>Kilograms</td><td>0.45359237</td></tr>
<tr><td>Kilograms</td><td>Pounds</td><td>2.204623</td></tr>
<tr><td>Feet</td><td>Meters</td><td>0.3048</td></tr>
<tr><td>US gallons</td><td>Liters</td><td>3.785412</td></tr>
<tr><td>Ounces (weight)</td><td>Grams</td><td>28.349523</td></tr>
<tr><td>US cups</td><td>Milliliters</td><td>236.588</td></tr>
</tbody></table>
<h2>Worked Examples</h2>
<div class="example"><p><strong>Height:</strong> 5 ft 9 in is 69 inches, and 69 × 2.54 = 175.26 cm.<br><strong>Distance:</strong> a 250-mile road trip is 250 × 1.609344 = 402.3 km.<br><strong>Recipe:</strong> 3 US cups of liquid is 3 × 236.588 = 709.8 mL, close to 0.71 L.</p></div>
<h2>Mistakes That Cause Wrong Conversions</h2>
<ul><li><strong>Converting volume to weight.</strong> A cup measures space, not mass. A cup of flour, sugar and honey all weigh different amounts, so a calculator cannot turn cups into grams without knowing the ingredient.</li><li><strong>Mixing US and imperial units.</strong> A US pint is 473 mL, while an imperial pint is 568 mL. Check which system a recipe or product label uses.</li><li><strong>Rounding too early.</strong> In a multi-step conversion, keep the full factor until the last step and round only the final answer.</li><li><strong>Nautical and statute miles.</strong> A nautical mile is 1.852 km, about 15% longer than a statute mile.</li></ul>""",
 faqs=[dict(q="How do I convert miles to kilometers by hand?", a="Multiply the miles by 1.609344. For a quick estimate, multiply by 1.6, so 10 miles is about 16 km. The exact answer is 16.09 km."),
       dict(q="Can I convert cups to grams?", a="Only if you know the ingredient. A US cup is a fixed volume (about 237 mL), but its weight depends on density. A cup of water weighs about 237 g, while a cup of all-purpose flour is often cited at roughly 120 g and varies with how it is scooped.")],
 sources=[])

DEPTH_A["fraction-calculator"] = dict(
 sections="""<h2>Fractions as Decimals and Percentages</h2>
<table><thead><tr><th>Fraction</th><th>Decimal</th><th>Percent</th></tr></thead><tbody>
<tr><td>1/8</td><td>0.125</td><td>12.5%</td></tr><tr><td>1/4</td><td>0.25</td><td>25%</td></tr><tr><td>1/3</td><td>0.3333...</td><td>33.3%</td></tr>
<tr><td>3/8</td><td>0.375</td><td>37.5%</td></tr><tr><td>1/2</td><td>0.5</td><td>50%</td></tr><tr><td>5/8</td><td>0.625</td><td>62.5%</td></tr>
<tr><td>2/3</td><td>0.6667...</td><td>66.7%</td></tr><tr><td>3/4</td><td>0.75</td><td>75%</td></tr></tbody></table>
<h2>More Worked Examples</h2>
<div class="example"><p><strong>Subtracting with unlike denominators:</strong> 5/6 − 3/8. The lowest common denominator is 24, so 5/6 = 20/24 and 3/8 = 9/24. The answer is 20/24 − 9/24 = 11/24.<br><strong>Dividing:</strong> 3/4 ÷ 2/3 means 3/4 × 3/2 = 9/8, or 1 1/8.<br><strong>Simplifying:</strong> 18/24 has a greatest common divisor of 6, so it simplifies to 3/4.</p></div>
<h2>Common Fraction Mistakes</h2>
<ul><li><strong>Adding tops and bottoms.</strong> 1/2 + 1/3 is not 2/5. Rewrite both over 6 first: 3/6 + 2/6 = 5/6.</li><li><strong>Forgetting to flip when dividing.</strong> Dividing by a fraction means multiplying by its reciprocal.</li><li><strong>Leaving an improper fraction unexplained.</strong> 9/8 is correct, but many classes and recipes expect the mixed form 1 1/8.</li><li><strong>Not simplifying.</strong> 6/8 and 3/4 are equal, but 3/4 is the expected final form.</li></ul>""",
 faqs=[dict(q="How do I turn a fraction into a decimal?", a="Divide the numerator by the denominator. For 7/8, 7 ÷ 8 = 0.875. Some fractions, like 1/3, repeat forever (0.3333...)."),
       dict(q="How do I add fractions with different denominators?", a="Find a common denominator, rewrite each fraction over it, add the numerators, then simplify. For 1/4 + 1/6, use 12: 3/12 + 2/12 = 5/12.")],
 sources=[])

DEPTH_A["scientific-calculator"] = dict(
 sections="""<h2>Worked Examples</h2>
<div class="example"><p><strong>Order of operations:</strong> 2 + 3 × 4² = 2 + 3 × 16 = 2 + 48 = 50, not 400.<br><strong>Logs:</strong> log(1000) = 3 because 10³ = 1000, while ln(e) = 1 and ln(10) is about 2.3026.<br><strong>Scientific notation:</strong> Avogadro's number, 6.022 × 10²³, is entered as 6.022 followed by the exponent key and 23.<br><strong>Factorial:</strong> 5! = 5 × 4 × 3 × 2 × 1 = 120.</p></div>
<h2>Errors That Trip Up Most Users</h2>
<ul><li><strong>Degrees versus radians.</strong> sin(30) is 0.5 when the angle is in degrees, but about −0.988 when treated as 30 radians. Always confirm the angle unit before using sin, cos or tan.</li><li><strong>Negative numbers and exponents.</strong> −3² means −(3²) = −9, while (−3)² = 9. Use brackets to make your intent clear.</li><li><strong>Missing brackets in fractions.</strong> To compute 1 ÷ (2 + 3), enter the brackets. Typing 1 ÷ 2 + 3 gives 3.5.</li><li><strong>Percent confusion.</strong> 200 + 10% means 200 plus 10% of 200 (220) in most contexts, which is different from 200 + 0.10.</li></ul>
<h2>Quick Reference Values</h2>
<table><thead><tr><th>Expression</th><th>Value</th></tr></thead><tbody><tr><td>√2</td><td>1.41421</td></tr><tr><td>π</td><td>3.14159</td></tr><tr><td>e</td><td>2.71828</td></tr><tr><td>2¹⁰</td><td>1,024</td></tr><tr><td>sin 90°</td><td>1</td></tr><tr><td>cos 60°</td><td>0.5</td></tr></tbody></table>""",
 faqs=[dict(q="Why does sin(30) give a strange answer?", a="Your calculator is probably interpreting 30 as radians. Switch the angle mode to degrees and sin(30) returns 0.5."),
       dict(q="What is the difference between log and ln?", a="log is the base-10 logarithm and ln is the natural logarithm (base e). log(100) = 2, while ln(100) is about 4.605.")],
 sources=[])

DEPTH_A["age-calculator"] = dict(
 sections="""<h2>A Second Worked Example</h2>
<div class="example"><p>A person born on March 15, 1990 who checks on December 4, 2026 is <strong>36 years, 8 months and 19 days</strong> old. That is 13,413 days, or about 1,916 weeks, counting the nine leap days since 1990.</p></div>
<h2>Where Exact Age Matters</h2>
<ul><li><strong>Schools and sports:</strong> cutoff dates for kindergarten or youth leagues often depend on age on a fixed date, not on the year of birth alone.</li><li><strong>Retirement and benefits:</strong> Social Security full retirement age is 67 for anyone born in 1960 or later, so a few months can change your benefit age.</li><li><strong>Legal and medical forms:</strong> age is often required in years and months, particularly for infants and young children.</li></ul>
<h2>Mistakes When Counting Age</h2>
<ul><li>Subtracting years only. Someone born in December is still one year younger than the subtraction suggests until their birthday.</li><li>Ignoring leap years when counting days, which shifts totals by a day every four years.</li><li>Forgetting the time zone when a birth or event happened near midnight.</li></ul>""",
 faqs=[dict(q="How many days old am I?", a="Subtract your birth date from today's date. A person born on March 15, 1990 is 13,413 days old on December 4, 2026."),
       dict(q="When do people born on February 29 turn a year older?", a="Rules vary. Many places treat March 1 as the legal birthday in non-leap years, while some use February 28. Check the rule for the document or law you are dealing with.")],
 sources=[])

DEPTH_A["date-calculator"] = dict(
 sections="""<h2>Quick Date Facts</h2>
<table><thead><tr><th>Question</th><th>Answer</th></tr></thead><tbody>
<tr><td>Days from December 4, 2026 to January 1, 2027</td><td>28 days</td></tr>
<tr><td>90 days after December 4, 2026</td><td>March 4, 2027</td></tr>
<tr><td>Days in a common year / leap year</td><td>365 / 366</td></tr>
<tr><td>Weeks in a year</td><td>52 weeks and 1 or 2 days</td></tr>
<tr><td>10 business days</td><td>2 calendar weeks, before holidays</td></tr></tbody></table>
<h2>Mistakes That Shift Date Results by a Day</h2>
<ul><li><strong>Inclusive versus exclusive counting.</strong> Dec 4 to Dec 11 is 7 days when you count the gap, but 8 days if both end dates count. Contracts and deadlines usually say which one applies.</li><li><strong>Assuming every month has 30 days.</strong> Adding "one month" to January 31 lands on the last day of February, not March 3.</li><li><strong>Leap years.</strong> February 29 exists only in years divisible by 4, except century years not divisible by 400.</li><li><strong>Time zones and daylight saving.</strong> Date-times that cross a clock change can differ by an hour.</li></ul>""",
 faqs=[dict(q="How do I find the date 90 days from today?", a="Add 90 days to the start date and let the calendar roll over month ends. Ninety days after December 4, 2026 is March 4, 2027."),
       dict(q="Does a deadline of 30 days include the first day?", a="Usually the day of the triggering event is not counted and the last day is. Always check the contract, court rule or agency instructions, since the counting rule can change the result by a day.")],
 sources=[])

DEPTH_A["grade-calculator"] = dict(
 sections="""<h2>Weighted Grades Versus Points</h2>
<div class="example"><p><strong>Points-based:</strong> scores of 45/50, 88/100 and 92/100 total 225 out of 250, which is 90%.<br><strong>Weighted:</strong> homework is 30% with a 95 average, tests are 50% with an 82 average, and a project is 20% with a 90. The grade is 0.30 × 95 + 0.50 × 82 + 0.20 × 90 = 28.5 + 41 + 18 = <strong>87.5%</strong>.</p></div>
<h2>Typical Letter Grade Scale</h2>
<table><thead><tr><th>Percentage</th><th>Letter</th></tr></thead><tbody><tr><td>90 to 100</td><td>A</td></tr><tr><td>80 to 89</td><td>B</td></tr><tr><td>70 to 79</td><td>C</td></tr><tr><td>60 to 69</td><td>D</td></tr><tr><td>Below 60</td><td>F</td></tr></tbody></table>
<p>Scales differ by school, and some use plus and minus grades or a different cut-off for an A, so check your syllabus.</p>
<h2>Mistakes That Make Grades Look Better or Worse Than They Are</h2>
<ul><li>Averaging category percentages without weights.</li><li>Forgetting that a dropped lowest score changes the denominator.</li><li>Counting extra credit when your instructor adds it only at the end.</li><li>Assuming a rounding rule. Some courses round 89.5 up, others do not.</li></ul>""",
 faqs=[dict(q="How do I calculate a weighted grade?", a="Multiply each category average by its weight, then add the results. With 30% homework at 95, 50% tests at 82 and 20% project at 90, the weighted grade is 87.5%."),
       dict(q="What do I need on the final to keep my grade?", a="Set up the weighted formula with the final's score as the unknown, then solve. The what-do-I-need-on-the-final example on this page shows the steps.")],
 sources=[])

DEPTH_A["gpa-calculator"] = dict(
 sections="""<h2>Common GPA Scales</h2>
<table><thead><tr><th>Grade</th><th>Points</th></tr></thead><tbody><tr><td>A</td><td>4.0</td></tr><tr><td>A−</td><td>3.7</td></tr><tr><td>B+</td><td>3.3</td></tr><tr><td>B</td><td>3.0</td></tr><tr><td>B−</td><td>2.7</td></tr><tr><td>C+</td><td>2.3</td></tr><tr><td>C</td><td>2.0</td></tr><tr><td>D</td><td>1.0</td></tr><tr><td>F</td><td>0.0</td></tr></tbody></table>
<p>Some schools use different plus and minus values, and weighted scales may add a point for honors or AP courses.</p>
<h2>Updating a Cumulative GPA</h2>
<div class="example"><p>You have a 3.20 GPA over 60 credits and earn a 3.80 over 15 new credits. The new cumulative GPA is (3.20 × 60 + 3.80 × 15) ÷ 75 = 249 ÷ 75 = <strong>3.32</strong>.</p></div>
<h2>What GPA Do You Need Next?</h2>
<div class="example"><p>To reach a 3.50 cumulative GPA after 90 total credits with a current 3.30 over 60 credits, you need (3.50 × 90 − 3.30 × 60) ÷ 30 = 117 ÷ 30 = <strong>3.90</strong> over the next 30 credits.</p></div>
<h2>Mistakes to Avoid</h2>
<ul><li>Averaging semester GPAs instead of weighting by credits.</li><li>Counting pass/fail courses, which usually do not enter the GPA.</li><li>Ignoring your school's retake policy, since some replace the old grade and some average both.</li></ul>""",
 faqs=[dict(q="How is a cumulative GPA different from a semester GPA?", a="A semester GPA covers one term. A cumulative GPA weights all credits earned, so one strong term helps less when you already have many credits."),
       dict(q="Do weighted and unweighted GPAs differ?", a="Yes. An unweighted GPA caps an A at 4.0. A weighted GPA gives extra points for honors or AP classes, so it can exceed 4.0 and varies by school.")],
 sources=[])

DEPTH_A["hours-calculator"] = dict(
 sections="""<h2>A Full Week Example</h2>
<table><thead><tr><th>Day</th><th>In - Out</th><th>Unpaid break</th><th>Hours</th></tr></thead><tbody>
<tr><td>Mon</td><td>8:30 - 17:00</td><td>30 min</td><td>8.00</td></tr>
<tr><td>Tue</td><td>9:00 - 17:30</td><td>45 min</td><td>7.75</td></tr>
<tr><td>Wed</td><td>7:45 - 16:15</td><td>30 min</td><td>8.00</td></tr>
<tr><td>Thu</td><td>9:15 - 18:00</td><td>60 min</td><td>7.75</td></tr>
<tr><td>Fri</td><td>8:00 - 14:30</td><td>none</td><td>6.50</td></tr></tbody></table>
<p>The week totals <strong>38.00 hours</strong>. At $22.50 an hour, gross pay is 38 × 22.50 = <strong>$855.00</strong> before taxes.</p>
<h2>Timesheet Mistakes</h2>
<ul><li><strong>Typing 7.30 for 7 hours 30 minutes.</strong> 7.30 means 7 hours and 18 minutes. Half an hour is 0.50.</li><li><strong>Overnight shifts.</strong> A shift from 22:00 to 06:00 crosses midnight and equals 8 hours, not a negative number.</li><li><strong>Unpaid versus paid breaks.</strong> Only unpaid meal breaks are subtracted. Short paid rest breaks usually count as hours worked.</li><li><strong>Rounding.</strong> Employers may round to the nearest quarter hour if the practice averages out fairly over time. Check your payroll policy.</li></ul>""",
 faqs=[dict(q="How do I convert hours and minutes to decimal hours?", a="Divide the minutes by 60 and add them to the hours. 7 hours 45 minutes is 7 + 45/60 = 7.75 hours."),
       dict(q="How do I calculate hours for a shift that crosses midnight?", a="Add 24 hours to the end time if it is earlier than the start time. A 22:00 to 06:00 shift is 30:00 − 22:00 = 8 hours.")],
 sources=[])

DEPTH_A["standard-deviation-calculator"] = dict(
 sections="""<h2>Second Worked Example: Test Scores</h2>
<div class="example"><p>Scores of 70, 75, 80, 85 and 90 have a mean of 80. The deviations are −10, −5, 0, 5 and 10, and their squares add up to 250.<br><strong>Population:</strong> variance = 250 ÷ 5 = 50, so SD = √50 = <strong>7.07</strong>.<br><strong>Sample:</strong> variance = 250 ÷ 4 = 62.5, so SD = √62.5 = <strong>7.91</strong>.</p></div>
<h2>The 68-95-99.7 Rule</h2>
<table><thead><tr><th>Range</th><th>Share of data (normal distribution)</th></tr></thead><tbody><tr><td>Within 1 SD of the mean</td><td>about 68%</td></tr><tr><td>Within 2 SD</td><td>about 95%</td></tr><tr><td>Within 3 SD</td><td>about 99.7%</td></tr></tbody></table>
<p>This rule only holds for roughly bell-shaped data. For skewed data, use medians and percentiles alongside SD.</p>
<h2>Z-Scores</h2>
<p>A z-score shows how many standard deviations a value is from the mean: z = (x − mean) ÷ SD. With a mean of 80 and a population SD of 7.07, a score of 90 has z = 1.41.</p>
<h2>Common Mistakes</h2>
<ul><li>Using the population formula for a sample, which understates spread.</li><li>Reading SD without the units. It uses the same units as the data.</li><li>Letting one outlier dominate. A single extreme value can inflate SD a lot.</li></ul>""",
 faqs=[dict(q="Can standard deviation be negative?", a="No. It is a square root of an average of squares, so it is zero or positive. It equals zero only when every value is identical."),
       dict(q="Should I use sample or population standard deviation?", a="Use population SD when your data covers the entire group. Use sample SD when the data is a subset used to estimate a larger group, which is the most common case in practice.")],
 sources=[])

DEPTH_A["pace-calculator"] = dict(
 sections="""<h2>Pace, Speed and Finish Times</h2>
<table><thead><tr><th>Pace per mile</th><th>Speed (mph)</th><th>5K</th><th>10K</th><th>Half marathon</th><th>Marathon</th></tr></thead><tbody>
<tr><td>10:00</td><td>6.00</td><td>31:04</td><td>1:02:08</td><td>2:11:06</td><td>4:22:11</td></tr>
<tr><td>9:00</td><td>6.67</td><td>27:58</td><td>55:55</td><td>1:57:59</td><td>3:55:58</td></tr>
<tr><td>8:00</td><td>7.50</td><td>24:51</td><td>49:43</td><td>1:44:52</td><td>3:29:45</td></tr>
<tr><td>7:00</td><td>8.57</td><td>21:45</td><td>43:30</td><td>1:31:46</td><td>3:03:32</td></tr>
<tr><td>6:00</td><td>10.00</td><td>18:38</td><td>37:17</td><td>1:18:39</td><td>2:37:19</td></tr></tbody></table>
<h2>Race Goals as Pace</h2>
<p>A sub-4-hour marathon needs about 9:09 per mile (240 minutes ÷ 26.22 miles). A sub-2-hour half marathon needs the same 9:09 per mile over 13.11 miles.</p>
<h2>Why Your Real Pace Differs From the Math</h2>
<ul><li><strong>GPS drift.</strong> Watches can add or subtract a little distance, so a certified course may read slightly long.</li><li><strong>Hills and heat.</strong> Both slow pace even when effort is steady.</li><li><strong>Even versus negative splits.</strong> Starting slightly slower and finishing faster is often easier than going out too fast.</li><li><strong>Pace versus speed.</strong> Pace is minutes per mile or kilometer. Speed is miles or kilometers per hour. They run in opposite directions: a smaller pace number is faster.</li></ul>""",
 faqs=[dict(q="What pace do I need for a sub-4-hour marathon?", a="About 9:09 per mile or 5:41 per kilometer, assuming you hold an even pace for 26.2 miles."),
       dict(q="How do I convert pace to mph?", a="Divide 60 by your pace in minutes per mile. A 9:00 mile pace is 60 ÷ 9 = 6.67 mph.")],
 sources=[])

DEPTH_A["triangle-calculator"] = dict(
 sections="""<h2>Another Worked Example: Heron's Formula</h2>
<div class="example"><p>A triangle has sides 7, 8 and 9. The semi-perimeter is s = (7 + 8 + 9) ÷ 2 = 12. The area is √(12 × 5 × 4 × 3) = √720 = <strong>26.83</strong> square units.</p></div>
<h2>Triangle Types</h2>
<table><thead><tr><th>Type</th><th>Rule</th></tr></thead><tbody><tr><td>Equilateral</td><td>All three sides equal; all angles 60°</td></tr><tr><td>Isosceles</td><td>Two sides equal; two angles equal</td></tr><tr><td>Scalene</td><td>No sides equal</td></tr><tr><td>Right</td><td>One angle is 90°; a² + b² = c²</td></tr><tr><td>Obtuse / Acute</td><td>One angle above 90° / all angles below 90°</td></tr></tbody></table>
<h2>Checks That Catch Bad Inputs</h2>
<ul><li><strong>Triangle inequality.</strong> The sum of any two sides must be greater than the third. Sides 3, 4 and 8 cannot form a triangle.</li><li><strong>Angle sum.</strong> The three angles always add up to 180°.</li><li><strong>The SSA ambiguity.</strong> Two sides and a non-included angle can produce two different triangles, or none, so a second solution is not an error.</li><li><strong>Degrees versus radians.</strong> Use the same unit for all angles.</li></ul>""",
 faqs=[dict(q="How do I find the area of a triangle with three known sides?", a="Use Heron's formula. Compute s = (a + b + c) ÷ 2, then area = √(s(s − a)(s − b)(s − c)). For sides 7, 8 and 9 the area is 26.83."),
       dict(q="Can a triangle have sides 3, 4 and 8?", a="No. 3 + 4 is 7, which is less than 8, so the sides cannot meet. Every pair of sides must add up to more than the third.")],
 sources=[])

DEPTH_A["one-rep-max-calculator"] = dict(
 sections="""<h2>Comparing the Formulas for 200 lb × 5 Reps</h2>
<table><thead><tr><th>Formula</th><th>Calculation</th><th>Estimated 1RM</th></tr></thead><tbody>
<tr><td>Epley</td><td>200 × (1 + 5 ÷ 30)</td><td>233 lb</td></tr>
<tr><td>Brzycki</td><td>200 × 36 ÷ (37 − 5)</td><td>225 lb</td></tr>
<tr><td>Lombardi</td><td>200 × 5<sup>0.10</sup></td><td>235 lb</td></tr></tbody></table>
<p>Estimates from the same set can differ by 10 lb or more, so treat them as a range, not an exact figure.</p>
<h2>Getting a Better Estimate</h2>
<ul><li>Use a set of 3 to 6 reps. Accuracy falls off above about 10 reps because fatigue plays a bigger role.</li><li>Use a set taken close to failure with good form, not one where you stopped with many reps in reserve.</li><li>Calculate separately for each lift. Your squat, bench and deadlift each have their own 1RM.</li></ul>
<h2>Mistakes to Avoid</h2>
<ul><li>Testing a true one-rep max without a spotter or safety bars.</li><li>Skipping a warm-up before heavy sets.</li><li>Comparing estimates from different formulas as if they were measurements.</li></ul>""",
 faqs=[dict(q="Which 1RM formula is most accurate?", a="No single formula is best for everyone. Epley and Brzycki are widely used and give similar results for sets of about 3 to 8 reps. Use the same formula over time so you can track progress."),
       dict(q="Is it safe to test my true one-rep max?", a="It carries more injury risk than lighter training. If you test it, warm up thoroughly, use a spotter or safety pins, and consider using a calculated estimate from a lighter set instead.")],
 sources=[])
