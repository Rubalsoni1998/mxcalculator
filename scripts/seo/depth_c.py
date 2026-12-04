# -*- coding: utf-8 -*-
"""Extra content for finance, tax and networking calculators. Applied by apply_depth.py. Part C."""

DEPTH_C = {}

DEPTH_C["interest-calculator"] = dict(
 sections="""<h2>How Compounding Frequency Changes the Result</h2>
<p>$10,000 at 5% for 10 years, with no added deposits:</p>
<table><thead><tr><th>Compounding</th><th>Ending balance</th></tr></thead><tbody>
<tr><td>Simple interest (no compounding)</td><td>$15,000.00</td></tr>
<tr><td>Annually</td><td>$16,288.95</td></tr>
<tr><td>Quarterly</td><td>$16,436.19</td></tr>
<tr><td>Monthly</td><td>$16,470.09</td></tr>
<tr><td>Daily</td><td>$16,486.65</td></tr></tbody></table>
<p>More frequent compounding helps, but the gain flattens quickly. Moving from monthly to daily adds only about $17 here.</p>
<h2>The Rule of 72</h2>
<p>Divide 72 by the annual rate to estimate how many years it takes to double. At 5%, money doubles in about 72 ÷ 5 = 14.4 years. It is a shortcut and works best for rates between about 4% and 12%.</p>
<h2>Mistakes to Avoid</h2>
<ul><li>Comparing a rate with an APY. Compare like with like, since APY already includes compounding.</li><li>Forgetting that interest works against you on debt. A credit card compounding daily at a high APR grows quickly.</li><li>Ignoring taxes and fees, which reduce the real return.</li></ul>""",
 faqs=[dict(q="What is the difference between simple and compound interest?", a="Simple interest is calculated only on the original amount. Compound interest is calculated on the balance including earlier interest. $10,000 at 5% for 10 years ends at $15,000 with simple interest and $16,288.95 with annual compounding."),
       dict(q="How long does it take to double my money?", a="Use the Rule of 72: divide 72 by the annual rate. At 6% it is about 12 years, and the exact figure is 11.9 years.")],
 sources=[])

DEPTH_C["payment-calculator"] = dict(
 sections="""<h2>Loan Term Comparison</h2>
<p>A $25,000 loan at 6.5% APR:</p>
<table><thead><tr><th>Term</th><th>Monthly payment</th><th>Total interest</th></tr></thead><tbody>
<tr><td>48 months</td><td>$592.87</td><td>$3,457.94</td></tr>
<tr><td>60 months</td><td>$489.15</td><td>$4,349.22</td></tr>
<tr><td>72 months</td><td>$420.25</td><td>$5,257.87</td></tr></tbody></table>
<p>Each longer term lowers the monthly payment (by $104 and then $69 here) but adds roughly $890 to $910 of interest.</p>
<h2>What the Payment Does Not Include</h2>
<ul><li>Sales tax, registration, title and dealer fees on vehicle loans.</li><li>Property tax, homeowners insurance and mortgage insurance on home loans.</li><li>Origination fees, which can reduce the money you actually receive.</li></ul>
<h2>Mistakes to Avoid</h2>
<ul><li>Choosing a loan only by the monthly payment. Compare total interest as well.</li><li>Entering the interest rate instead of the APR when fees are part of the loan.</li><li>Forgetting that a lower payment on a longer term can leave you owing more than an asset is worth.</li></ul>""",
 faqs=[dict(q="How do I calculate a monthly loan payment?", a="Use payment = P × r ÷ (1 − (1 + r)^−n), where P is the amount, r is the monthly rate and n is the number of payments. For $25,000 at 6.5% over 60 months, the payment is $489.15."),
       dict(q="Does a longer loan term save money?", a="It lowers the monthly payment but increases total interest. On a $25,000 loan at 6.5%, 72 months costs about $909 more interest than 60 months.")],
 sources=[])

DEPTH_C["inflation-calculator"] = dict(
 sections="""<h2>Purchasing Power of $1,000 Over Time</h2>
<table><thead><tr><th>Annual inflation</th><th>After 10 years</th><th>After 20 years</th><th>After 30 years</th></tr></thead><tbody>
<tr><td>2%</td><td>$820</td><td>$673</td><td>$552</td></tr>
<tr><td>3%</td><td>$744</td><td>$554</td><td>$412</td></tr>
<tr><td>4%</td><td>$676</td><td>$456</td><td>$308</td></tr></tbody></table>
<p>The table shows what $1,000 of today's money would buy in the future, in today's dollars.</p>
<h2>Real Versus Nominal Returns</h2>
<div class="example"><p>If an investment earns 7% and inflation is 3%, the real return is (1.07 ÷ 1.03) − 1 = <strong>3.88%</strong>, not 4%. The exact formula divides growth factors instead of subtracting rates.</p></div>
<h2>Mistakes to Avoid</h2>
<ul><li>Using a single average inflation rate for every cost. Housing, healthcare and education often rise faster than the overall index.</li><li>Comparing dollar amounts across years without adjusting them.</li><li>Assuming a past rate will continue. Long-run US inflation has averaged near 3%, but it has ranged widely.</li></ul>""",
 faqs=[dict(q="How do I adjust a dollar amount for inflation?", a="Multiply by the ratio of the later price index to the earlier one, or by (1 + rate)^years for a steady rate. At 3% for 10 years, $1,000 today equals about $1,344 in future dollars."),
       dict(q="What is the real rate of return?", a="It is the return after inflation, calculated as (1 + nominal) ÷ (1 + inflation) − 1. A 7% return with 3% inflation is about 3.88% in real terms.")],
 sources=[])

DEPTH_C["interest-rate-calculator"] = dict(
 sections="""<h2>What a 1% Difference Costs</h2>
<p>A $300,000 30-year loan:</p>
<table><thead><tr><th>Rate</th><th>Monthly payment</th><th>Total interest</th></tr></thead><tbody>
<tr><td>6%</td><td>$1,798.65</td><td>$347,515</td></tr>
<tr><td>7%</td><td>$1,995.91</td><td>$418,527</td></tr>
<tr><td>Difference</td><td>$197.26 per month</td><td>$71,012</td></tr></tbody></table>
<h2>Finding the Rate You Are Actually Paying</h2>
<div class="example"><p>A $10,000 loan repaid with $200 a month for 60 months costs $12,000 in total. The implied rate is about <strong>7.42%</strong> a year, even if the offer was described only by the monthly payment.</p></div>
<h2>Rate Versus APR</h2>
<p>The interest rate is the cost of borrowing the principal. The APR also includes certain fees, so it is the better number for comparing loans. Both are annualized figures, not what you pay in a month.</p>
<h2>Mistakes to Avoid</h2>
<ul><li>Comparing a rate on one loan with an APR on another.</li><li>Ignoring fees, which can add a full point or more to the effective cost.</li><li>Assuming the rate stays fixed on a variable-rate product.</li></ul>""",
 faqs=[dict(q="How do I find the interest rate on a loan from the payment?", a="Solve the loan payment formula for the rate, usually with a calculator because there is no simple closed form. A $10,000 loan paid at $200 for 60 months has an implied rate of about 7.42%."),
       dict(q="How much does a 1% rate change affect a mortgage?", a="On a $300,000 30-year loan, going from 6% to 7% raises the payment by about $197 a month and the total interest by about $71,000.")],
 sources=[])

DEPTH_C["finance-calculator"] = dict(
 sections="""<h2>More Worked Examples</h2>
<div class="example"><p><strong>Monthly savings needed:</strong> to reach $50,000 in 10 years at 5% compounded monthly, you need to save about <strong>$321.99</strong> a month.<br><strong>Time to double:</strong> $10,000 growing at 6% reaches $20,000 in ln(2) ÷ ln(1.06) = <strong>11.9 years</strong>.</p></div>
<h2>Matching Rate and Periods</h2>
<ul><li>If payments are monthly, use the monthly rate (annual rate ÷ 12) and the number of months.</li><li>If you start with an effective annual rate, convert it first: monthly rate = (1 + annual)^(1/12) − 1.</li><li>For payments at the start of each period (an annuity due), the result is larger by a factor of (1 + rate).</li></ul>
<h2>Mistakes to Avoid</h2>
<ul><li>Mixing annual rates with monthly periods.</li><li>Entering a positive number for both money in and money out.</li><li>Leaving out fees or taxes that change the true cash flows.</li></ul>""",
 faqs=[dict(q="How do I calculate how much to save each month?", a="Solve the future value of an annuity for the payment: PMT = FV × r ÷ ((1 + r)^n − 1). For $50,000 in 10 years at 5% compounded monthly, it is about $321.99 a month."),
       dict(q="What is the difference between an ordinary annuity and an annuity due?", a="An ordinary annuity pays at the end of each period and an annuity due pays at the start. Because each payment earns interest for one extra period, an annuity due is worth more.")],
 sources=[])

DEPTH_C["investment-calculator"] = dict(
 sections="""<h2>What a 1% Fee Does Over 30 Years</h2>
<p>Starting with $10,000 and adding $500 a month, compounded monthly:</p>
<table><thead><tr><th>Net annual return</th><th>Balance after 30 years</th></tr></thead><tbody>
<tr><td>7%</td><td>$691,150</td></tr>
<tr><td>6% (7% minus a 1% fee)</td><td>$562,483</td></tr>
<tr><td>Difference</td><td>$128,667</td></tr></tbody></table>
<p>You contributed $190,000 in total in both cases, so a 1% yearly cost removes more than a third of the growth.</p>
<h2>Why Averages Can Mislead</h2>
<div class="example"><p>A portfolio that gains 50% and then loses 50% averages 0%, but $100 becomes $150 and then $75, a 25% loss. Real returns compound, so volatility reduces the final result even when the simple average looks fine.</p></div>
<h2>Mistakes to Avoid</h2>
<ul><li>Treating a projection as a promise. Markets do not deliver steady returns.</li><li>Ignoring fees, taxes and inflation.</li><li>Stopping contributions during downturns, which is when regular investing buys more shares.</li></ul>
<p>This tool is for education and is not investment advice.</p>""",
 faqs=[dict(q="How much will $500 a month grow in 30 years?", a="At a 7% annual return compounded monthly, $500 a month plus a $10,000 start grows to about $691,000 after 30 years. Actual returns will vary."),
       dict(q="How do fees affect investment growth?", a="Fees reduce your net return every year, and the loss compounds. A 1% fee on a 7% return cut a 30-year balance from $691,150 to $562,483 in this example.")],
 sources=[])

DEPTH_C["401k-calculator"] = dict(
 sections="""<h2>Early Withdrawal Rules</h2>
<p>Taking money out of a traditional 401(k) before age 59½ usually triggers ordinary income tax plus a 10% additional tax.</p>
<div class="example"><p>A $10,000 early withdrawal for someone in the 24% bracket loses about $2,400 to income tax and $1,000 to the additional tax, leaving roughly <strong>$6,600</strong>, before any state tax.</p></div>
<p>Some exceptions avoid the 10% additional tax, including separation from service in or after the year you turn 55 (the "rule of 55"), total and permanent disability, certain equal periodic payments, and limited amounts for a birth or adoption or an emergency expense. Income tax still applies to pre-tax money.</p>
<h2>401(k) Loans</h2>
<p>If your plan allows loans, you can generally borrow up to the lesser of $50,000 or half of your vested balance. Loans are usually repaid within five years. If you leave your job, an unpaid balance may become due, and a default is treated as a taxable distribution.</p>
<h2>Vesting of Employer Match</h2>
<p>Your own contributions are always yours. Employer contributions can follow a vesting schedule, either a cliff of up to three years or graded vesting over up to six years. Leaving before you are vested forfeits the unvested part.</p>
<h2>Changing Jobs and Required Distributions</h2>
<ul><li>A direct rollover to an IRA or a new plan avoids the 20% mandatory withholding that applies to a check paid to you.</li><li>Required minimum distributions from a traditional 401(k) start at age 73, rising to 75 for people born in 1960 or later.</li><li>Roth 401(k) accounts no longer have lifetime required minimum distributions.</li></ul>
<p>Rules change, and plans differ, so confirm details with your plan administrator and the IRS.</p>""",
 faqs=[dict(q="What happens if I withdraw from my 401(k) before 59½?", a="You generally owe ordinary income tax and a 10% additional tax on pre-tax money, unless an exception applies such as the rule of 55 or disability."),
       dict(q="Can I borrow from my 401(k)?", a="If your plan allows it, you can usually borrow up to the lesser of $50,000 or 50% of your vested balance, repaid over about five years. Unpaid loans can become taxable if you leave your job.")],
 sources=[dict(title="IRS: Retirement topics - Exceptions to tax on early distributions", url="https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-exceptions-to-tax-on-early-distributions")])

DEPTH_C["lottery-tax-calculator"] = dict(
 sections="""<h2>Worked Example: A $100 Million Advertised Jackpot</h2>
<p>This simplified example assumes the cash option is half the advertised amount and that the top 37% federal rate applies to nearly all of it.</p>
<table><thead><tr><th>Step</th><th>Amount</th></tr></thead><tbody>
<tr><td>Advertised jackpot</td><td>$100,000,000</td></tr>
<tr><td>Cash option (assumed 50%)</td><td>$50,000,000</td></tr>
<tr><td>24% federal withholding at payout</td><td>$12,000,000</td></tr>
<tr><td>Approximate federal tax at about 37%</td><td>$18,500,000</td></tr>
<tr><td>Extra federal tax owed at filing</td><td>about $6,500,000</td></tr>
<tr><td>Remaining before state tax</td><td>about $31,500,000</td></tr></tbody></table>
<p>The real cash option, brackets and state rules differ, so use this only to see the scale of the tax bill.</p>
<h2>Why Withholding Is Not the Final Tax</h2>
<p>Federal withholding on large lottery prizes is 24%, but large winnings fall in the 37% bracket, so winners often owe more when they file. Some states, including California, Florida and Texas, do not tax lottery winnings at the state level, while others do.</p>
<h2>Before You Claim a Big Prize</h2>
<ul><li>Sign the back of the ticket and keep it safe.</li><li>Check the claim deadline for your state, which can range from months to a year.</li><li>A minority of states allow winners to stay anonymous or claim through a trust.</li><li>Speak with a tax professional and a financial adviser before choosing between the lump sum and the annuity.</li></ul>
<p>Tax rules for deducting gambling losses have changed recently, so check current IRS guidance.</p>""",
 faqs=[dict(q="How much tax is withheld on lottery winnings?", a="Federal withholding is 24% on prizes over $5,000. Because large winnings fall in the 37% bracket, you may owe additional federal tax when you file, plus state tax where it applies."),
       dict(q="Is the lump sum or annuity better after tax?", a="It depends on your tax bracket, investment plans and spending discipline. The lump sum is a smaller amount paid at once, while the annuity pays in graduated installments over about 30 years. A tax professional can model both.")],
 sources=[dict(title="IRS: Topic no. 419, Gambling income and losses", url="https://www.irs.gov/taxtopics/tc419")])

DEPTH_C["loan-calculator"] = dict(
 sections="""<h2>Reading a Loan Disclosure</h2>
<p>US lenders must show standard figures under the Truth in Lending Act. Compare them across offers.</p>
<table><thead><tr><th>Item</th><th>What it tells you</th></tr></thead><tbody>
<tr><td>APR</td><td>Yearly cost of credit including certain fees</td></tr>
<tr><td>Finance charge</td><td>Total dollar cost of credit over the loan</td></tr>
<tr><td>Amount financed</td><td>Money you actually receive after fees taken from proceeds</td></tr>
<tr><td>Total of payments</td><td>All payments if you pay on schedule</td></tr></tbody></table>
<h2>Origination Fees Reduce What You Receive</h2>
<div class="example"><p>A $15,000 loan with a 5% origination fee puts only $14,250 in your account, but you repay interest on the full $15,000. That makes the real cost higher than the quoted rate.</p></div>
<h2>Questions to Ask Before Signing</h2>
<ul><li>Is there a prepayment penalty if I pay early?</li><li>Is the rate fixed or variable?</li><li>What are the late fees and the grace period?</li><li>Will the lender do a hard credit inquiry before showing a rate?</li></ul>
<p>This calculator provides estimates only. Your lender's disclosure governs the final terms.</p>""",
 faqs=[dict(q="What is the difference between interest rate and APR on a loan?", a="The rate is the cost of borrowing the principal. APR also includes certain fees, so it is a better measure for comparing offers."),
       dict(q="Do origination fees change the cost of a loan?", a="Yes. The fee is usually deducted from the amount you receive, so you pay interest on money you never got. A 5% fee on $15,000 reduces your proceeds by $750.")],
 sources=[])

DEPTH_C["ip-subnet-calculator"] = dict(
 sections="""<h2>Planning Subnets for an Office</h2>
<div class="example"><p>Split 192.168.10.0/24 into four equal /26 subnets: 192.168.10.0, 192.168.10.64, 192.168.10.128 and 192.168.10.192. Each has 62 usable hosts. For unequal needs, use variable-length subnet masks (VLSM): a /25 for 120 users (126 hosts), a /26 for 50 users (62 hosts), a /27 for 20 users (30 hosts) and /30 links between routers (2 hosts each).</p></div>
<h2>Wildcard Masks</h2>
<p>Access control lists on many routers use wildcard masks, which are the inverse of the subnet mask. A /26 has the mask 255.255.255.192, so its wildcard mask is 0.0.0.63.</p>
<h2>Details That Cause Mistakes</h2>
<ul><li><strong>Network and broadcast addresses.</strong> They are not usable host addresses, which is why a /24 has 254 usable hosts, not 256.</li><li><strong>/31 and /32.</strong> A /31 is used for point-to-point links (RFC 3021) and a /32 identifies a single host.</li><li><strong>Cloud reservations.</strong> Providers reserve extra addresses. For example, AWS reserves five addresses in every subnet.</li><li><strong>IPv6.</strong> A /64 is the standard subnet size for ordinary networks.</li></ul>""",
 faqs=[dict(q="How many hosts are in a /26?", a="A /26 has 64 addresses and 62 usable hosts after subtracting the network and broadcast addresses. The mask is 255.255.255.192."),
       dict(q="What is a wildcard mask?", a="It is the inverse of a subnet mask, used in access lists. For the mask 255.255.255.192 the wildcard mask is 0.0.0.63.")],
 sources=[dict(title="RFC 4632: Classless Inter-domain Routing (CIDR)", url="https://www.rfc-editor.org/rfc/rfc4632"),
          dict(title="RFC 1918: Address Allocation for Private Internets", url="https://www.rfc-editor.org/rfc/rfc1918"),
          dict(title="RFC 3021: Using 31-Bit Prefixes on IPv4 Point-to-Point Links", url="https://www.rfc-editor.org/rfc/rfc3021")])
