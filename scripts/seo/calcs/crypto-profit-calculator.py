from calc_builder import money, num, select, pair
FORM = (
 pair(money('invest', 'Amount Invested', 5000, 'Total dollars spent buying, including fees.', 100),
      money('buyPrice', 'Buy Price per Coin', 40000, 'Price of one coin when you bought.', 100))
 + pair(money('sellPrice', 'Sell Price per Coin', 65000, 'Price of one coin when you sell.', 100),
        num('fees', 'Exchange Fee per Trade (%)', 0.6, 'Fee charged by the exchange on the purchase and again on the sale. Many US exchanges charge 0.1% to 1.5%.', 0, 10, 0.05))
 + pair(select('holding', 'Holding Period', [('short', '1 year or less (short-term)', False), ('long', 'More than 1 year (long-term)', True)], 'Gains on crypto held more than one year are taxed at lower long-term rates.'),
        select('filingStatus', 'Filing Status', [('single', 'Single', True), ('mfj', 'Married filing jointly', False), ('hoh', 'Head of household', False), ('mfs', 'Married filing separately', False)], 'Used to find your 2026 tax rate.'))
 + money('otherIncome', 'Other Taxable Income (Yearly)', 80000, 'Your taxable income from other sources after deductions. The gain is stacked on top of it to find the rate.', 1000)
)
NOTE = 'Federal tax only, using 2026 IRS brackets. State tax, mining and staking income and wash sales are not included. Crypto is taxed as property.'
BODY = '''<h2>About the Crypto Profit Calculator</h2>
      <p>This crypto profit calculator shows how much you made or lost on Bitcoin, Ethereum or any other coin, then estimates the <strong>US federal tax</strong> on the gain so you can see your after-tax profit. Enter what you invested, the buy and sell prices, exchange fees and how long you held the coin. It also gives the break-even price you need just to cover fees. The IRS treats cryptocurrency as <strong>property</strong>, so selling, swapping or spending it is a taxable event. Updated November 27, 2026.</p>

      <h2>How Crypto Profit and Tax Are Calculated</h2>
      <p><code>Coins bought = (Amount invested − buy fee) ÷ Buy price</code><br>
      <code>Proceeds = Coins × Sell price − sell fee</code><br>
      <code>Gain or loss = Proceeds − Amount invested (your cost basis)</code><br>
      <code>ROI = Gain ÷ Amount invested</code></p>
      <div class="example">
        <p><strong>Example:</strong> You invest $5,000 in Bitcoin at $40,000, sell at $65,000, pay a 0.6% fee each way and held for more than a year. You have $80,000 of other taxable income and file as single.</p>
        <p>Coins bought: $4,970 ÷ $40,000 = 0.12425. Sale proceeds: 0.12425 × $65,000 = $8,076, less a 0.6% fee = $8,028. Gain: $8,028 − $5,000 = <strong>$3,028</strong>. Your $80,000 of income leaves you in the 15% long-term bracket, so federal tax is about $454 and after-tax profit about <strong>$2,574</strong>.</p>
      </div>

      <h2>2026 Crypto Tax Rates</h2>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Holding period</th><th>Tax treatment</th><th>2026 federal rate</th></tr></thead>
        <tbody>
          <tr><td>One year or less</td><td>Short-term capital gain, taxed as ordinary income</td><td>10% to 37%</td></tr>
          <tr><td>More than one year</td><td>Long-term capital gain</td><td>0%, 15% or 20%</td></tr>
          <tr><td>High earners</td><td>Net Investment Income Tax</td><td>Extra 3.8% above $200,000 ($250,000 joint)</td></tr>
        </tbody></table></div>
      <div class="scroll-x"><table class="ref">
        <thead><tr><th>Long-term rate</th><th>Single</th><th>Married filing jointly</th><th>Head of household</th></tr></thead>
        <tbody>
          <tr><td>0%</td><td>Up to $49,450</td><td>Up to $98,900</td><td>Up to $66,200</td></tr>
          <tr><td>15%</td><td>$49,451 to $545,500</td><td>$98,901 to $613,700</td><td>$66,201 to $579,600</td></tr>
          <tr><td>20%</td><td>Over $545,500</td><td>Over $613,700</td><td>Over $579,600</td></tr>
        </tbody></table></div>
      <p>Thresholds refer to taxable income. Losses first offset gains, and up to $3,000 of net losses can reduce other income each year, with the rest carried forward.</p>

      <h2>Taxable and Non-Taxable Crypto Events</h2>
      <ul>
        <li><strong>Taxable:</strong> selling for dollars, swapping one coin for another, spending crypto on goods or services, and receiving mining, staking or airdrop income (taxed as income when received).</li>
        <li><strong>Not taxable:</strong> buying crypto with dollars, holding it, moving it between your own wallets, and gifting under the annual gift exclusion.</li>
      </ul>

      <h2>Reporting Rules and Form 1099-DA</h2>
      <p>US brokers now report digital asset sales on <strong>Form 1099-DA</strong>. For 2025, only gross proceeds were reported. For assets acquired on or after January 1, 2026 and held at the same custodial broker, brokers must also report cost basis. Report each sale on Form 8949 and Schedule D, and make sure the proceeds match your 1099-DA. Under current law, the wash sale rule does not apply to crypto held as property, though legislation has been proposed.</p>
      <p>See how other gains are taxed with the <a href="capital-gains-tax-calculator.html">capital gains tax calculator</a> and track returns with the <a href="stock-profit-calculator.html">stock profit calculator</a>.</p>'''
FAQS = [
 ('How is crypto taxed in the US?', 'The IRS treats crypto as property. Selling it for more than you paid creates a capital gain. Gains on coins held one year or less are taxed at ordinary income rates of 10% to 37%, and gains on coins held longer are taxed at 0%, 15% or 20% in 2026.'),
 ('How do I calculate my crypto profit?', 'Subtract what you paid (including fees) from what you received when you sold (after fees). Divide the result by what you paid to get your return on investment.'),
 ('Do I pay tax if I swap one crypto for another?', 'Yes. A swap counts as selling the first coin at its fair market value and buying the second, so any gain on the first coin is taxable even if you never touched dollars.'),
 ('Can I deduct crypto losses?', 'Yes. Capital losses offset capital gains, and up to $3,000 of net losses a year can offset other income. Unused losses carry forward to future years.'),
 ('Does the wash sale rule apply to crypto?', 'Under current IRS guidance it does not, because crypto is treated as property rather than a security. Lawmakers have proposed extending it, so check the rules when you file.'),
 ('What is Form 1099-DA?', 'It is the form US crypto brokers use to report digital asset sales to you and the IRS. It started for 2025 transactions with gross proceeds, and cost basis reporting began for covered assets acquired in 2026.'),
 ('What is the break-even price for crypto?', 'It is the sell price at which your proceeds just equal what you invested after fees. With fees on both trades, it is slightly above your buy price.'),
 ('Does this calculator include state tax?', 'No. It estimates federal income tax and the Net Investment Income Tax only. Most states also tax crypto gains, and a few states have no income tax.'),
]
SPEC = dict(
 meta_title='Crypto Profit Calculator 2026 (After-Tax Gains)',
 desc='Calculate crypto profit or loss with fees and estimate 2026 federal tax on Bitcoin and other coins. Short vs long-term rates and break-even price.',
 h1='Crypto Profit Calculator', sub='Profit, ROI and estimated 2026 federal tax on crypto',
 banner='Enter what you invested, your buy and sell prices and fees to see your crypto profit, return and estimated federal tax.',
 card_title='Trade Details', placeholder='Enter trade details', chart_title='Where Your Proceeds Go',
 form=FORM, note=NOTE, body=BODY, faqs=FAQS,
 related=[('capital-gains-tax-calculator','Capital Gains Tax Calculator'),('stock-profit-calculator','Stock Profit Calculator'),('tax-bracket-calculator','Tax Bracket Calculator'),('investment-calculator','Investment Calculator'),('compound-interest-calculator','Compound Interest Calculator'),('percent-change-calculator','Percent Change Calculator')],
 sources=[('IRS: Digital assets','https://www.irs.gov/filing/digital-assets'),('IRS Instructions for Form 1099-DA','https://www.irs.gov/instructions/i1099da'),('IRS Rev. Proc. 2025-32 (2026 rates)','https://www.irs.gov/pub/irs-drop/rp-25-32.pdf'),('IRS Topic 409: Capital gains','https://www.irs.gov/taxtopics/tc409')],
 disclaimer='Estimates for general information using 2026 IRS federal rates. Crypto tax rules are changing, and state taxes, mining and staking income are not included. This is not tax advice; consult a tax professional.',
 footer_tag='Investing Tool', home_label='Crypto Profit Calculator', home_after='stock-profit-calculator',
 kw='bitcoin ethereum crypto gains tax roi break-even fees 1099-da short-term long-term', hub='loans-and-investing-calculators', hub_after='stock-profit-calculator',
)
JS = r'''// Crypto Profit Calculator (US federal tax, tax year 2026)
// Sources: IRS Rev. Proc. 2025-32 (brackets, 0/15/20% thresholds), IRC 1411 (3.8% NIIT). Crypto is property for tax purposes.
let state = { chart: null };
const ORD_LIMITS = { single: [12400, 50400, 105700, 201775, 256225, 640600], mfj: [24800, 100800, 211400, 403550, 512450, 768700], mfs: [12400, 50400, 105700, 201775, 256225, 384350], hoh: [17700, 67450, 105700, 201750, 256200, 640600] };
const ORD_RATES = [.10, .12, .22, .24, .32, .35, .37];
const LTCG = { single: [49450, 545500], mfj: [98900, 613700], mfs: [49450, 306850], hoh: [66200, 579600] };
const NIIT_THRESHOLD = { single: 200000, mfj: 250000, mfs: 125000, hoh: 200000 };

function ordTax(inc, status) {
  const lim = ORD_LIMITS[status]; let tax = 0, prev = 0;
  for (let i = 0; i < lim.length; i++) { if (inc > lim[i]) { tax += (lim[i] - prev) * ORD_RATES[i]; prev = lim[i]; } else return tax + (inc - prev) * ORD_RATES[i]; }
  return tax + (inc - prev) * ORD_RATES[6];
}
function ltTax(other, gain, status) {      // gain stacked on top of other taxable income
  const z = LTCG[status][0], f = LTCG[status][1], top = other + gain;
  const in0 = Math.max(0, Math.min(top, z) - other);
  const in15 = Math.max(0, Math.min(top, f) - Math.max(other, z));
  const in20 = Math.max(0, top - Math.max(other, f));
  return in15 * .15 + in20 * .20;
}
function computeCrypto(o) {
  const feeR = o.fees / 100;
  const coins = o.buyPrice > 0 ? o.invest * (1 - feeR) / o.buyPrice : 0;
  const gross = coins * o.sellPrice, sellFee = gross * feeR, proceeds = gross - sellFee;
  const gain = proceeds - o.invest;
  const roi = o.invest > 0 ? gain / o.invest * 100 : 0;
  let tax = 0, niit = 0;
  if (gain > 0) {
    tax = o.holding === 'long' ? ltTax(o.otherIncome, gain, o.status) : ordTax(o.otherIncome + gain, o.status) - ordTax(o.otherIncome, o.status);
    niit = Math.min(gain, Math.max(0, o.otherIncome + gain - NIIT_THRESHOLD[o.status])) * .038;
  }
  const breakEven = (1 - feeR) > 0 && coins > 0 ? o.invest / (coins * (1 - feeR)) : 0;
  return { coins: coins, gross: gross, sellFee: sellFee, proceeds: proceeds, gain: gain, roi: roi, tax: tax, niit: niit, after: gain - tax - niit, breakEven: breakEven, buyFee: o.invest * feeR };
}
if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', function () {
    calculate();
    document.querySelectorAll('input, select').forEach(function (el) { el.addEventListener('input', calculate); el.addEventListener('change', calculate); });
  });
}
function $(id) { return document.getElementById(id); }
function money(v, d) { if (!isFinite(v)) return '–'; d = d === undefined ? 2 : d;
  return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', minimumFractionDigits: d, maximumFractionDigits: d }).format(v); }
function showResults(on) { $('resultsPlaceholder').style.display = on ? 'none' : 'flex'; $('resultsContent').style.display = on ? 'block' : 'none'; }
function val(id) { const v = parseFloat($(id).value); return isFinite(v) && v >= 0 ? v : 0; }

function calculate() {
  const invest = parseFloat($('invest').value), buy = parseFloat($('buyPrice').value), sell = parseFloat($('sellPrice').value);
  if (!(invest > 0) || !(buy > 0) || !(sell >= 0)) { showResults(false); return; }
  const o = { invest: invest, buyPrice: buy, sellPrice: sell, fees: Math.min(10, val('fees')), holding: $('holding').value, status: $('filingStatus').value, otherIncome: val('otherIncome') };
  const r = computeCrypto(o);
  $('resultLabel').textContent = r.gain >= 0 ? 'Profit After Fees (Before Tax)' : 'Loss After Fees';
  $('resultValueDisplay').textContent = (r.gain < 0 ? '−' : '') + money(Math.abs(r.gain), 2);
  $('resultNote').textContent = 'ROI ' + r.roi.toFixed(2) + '%' + (r.gain > 0 ? ' · after-tax profit ' + money(r.after, 2) : '');
  const warn = $('warnBox');
  if (r.gain < 0) { warn.style.display = 'block'; warn.textContent = 'A capital loss can offset other gains, and up to $3,000 a year of net losses can offset ordinary income. Unused losses carry forward.'; }
  else if (o.holding === 'short') { warn.style.display = 'block'; warn.textContent = 'Short-term gains are taxed as ordinary income. Holding for more than one year could cut the federal tax to ' + money(ltTax(o.otherIncome, r.gain, o.status) + r.niit, 0) + '.'; }
  else warn.style.display = 'none';
  const rows = [
    ['Coins bought', r.coins.toLocaleString('en-US', { maximumFractionDigits: 8 })], ['Purchase fee', money(r.buyFee)],
    ['Gross sale value', money(r.gross)], ['Sale fee', '− ' + money(r.sellFee)], ['Net proceeds', money(r.proceeds)], ['Cost basis (amount invested)', money(o.invest)],
    ['SUB:Gain or loss', (r.gain < 0 ? '− ' : '') + money(Math.abs(r.gain))], ['Return on investment', r.roi.toFixed(2) + '%'],
    ['Federal income tax on gain (' + (o.holding === 'long' ? 'long-term' : 'short-term') + ')', money(r.tax)], ['Net Investment Income Tax (3.8%)', money(r.niit)],
    ['SUB:After-tax profit', money(r.after)], ['Break-even sell price per coin', money(r.breakEven)]
  ];
  $('breakdownTableBody').innerHTML = rows.map(function (x) {
    if (x[0].indexOf('SUB:') === 0) return '<tr class="sub-row"><td>' + x[0].slice(4) + '</td><td>' + x[1] + '</td></tr>';
    return '<tr><td class="muted">' + x[0] + '</td><td>' + x[1] + '</td></tr>'; }).join('');
  showResults(true);
  drawChart(o.invest, Math.max(0, r.after), r.tax + r.niit, r.sellFee, r.gain < 0 ? Math.abs(r.gain) : 0);
}
function drawChart(cost, after, tax, fee, loss) {
  if (typeof Chart === 'undefined') { setTimeout(function () { drawChart(cost, after, tax, fee, loss); }, 200); return; }
  const ctx = $('mainChart').getContext('2d'); if (state.chart) state.chart.destroy();
  state.chart = new Chart(ctx, { type: 'doughnut',
    data: { labels: ['Your original investment', 'After-tax profit', 'Tax', 'Sale fee'], datasets: [{ data: [Math.max(0, cost - loss), after, tax, fee], backgroundColor: ['hsl(215, 15%, 70%)', 'hsl(150, 55%, 42%)', 'hsl(0, 70%, 62%)', 'hsl(35, 90%, 55%)'], borderWidth: 0, hoverOffset: 4 }] },
    options: { responsive: true, maintainAspectRatio: false, cutout: '60%', plugins: { legend: { display: true, position: 'bottom' }, tooltip: { callbacks: { label: function (c) { return c.label + ': ' + money(c.raw, 0); } } } } } });
}
function clearForm() { ['invest', 'buyPrice', 'sellPrice', 'fees', 'otherIncome'].forEach(function (id) { $(id).value = ''; }); showResults(false); }
if (typeof module !== 'undefined') module.exports = { computeCrypto };
'''
