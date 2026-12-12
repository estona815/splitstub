# SplitStub

Open **index.html** in a current browser. The whole demo runs offline. No signup, packages, server or API key. Use fictional USD values.

## Try it in 30 seconds

Two artists split a song 50/50. A paid a $100 studio bill. The track brings in $80, $60 and $100 in three months. B's three payments total $70 if the track pays A back first, or $20 if only B's share repays A. Both scenarios use the same inputs.

![Studio bill comparison](studio.png)

1. In Statement check, change February from 20 to 0. Neither rule fits. Change March from 50 to 20. Now only the second rule fits. Clear February and March and only January remains. Either rule fits that observation.
2. Choose **Same total, different months**. By March, B gets one cent either way. Under the first rule B gets it in February, under the second in March. Turn on Cumulative to see the two totals converge.
3. Choose **No costs to recover**. There is no difference. Open **Trace each payment** to inspect both ledgers.

![One-cent timing case](cent.png)

[Mobile example with identical payouts](equal.png)

## Model

Let G be total net revenue through a month, C the cost and b the fraction owed to B. Under pool first B accrues b × max(G − C, 0). Under B's share first B accrues max(b × G − C, 0). These allocate the economic burden differently. No recommendation is implied.

Amounts use integer cents. The app maintains hundredths of a cent before rounding cumulative B earnings half up. A receives the monthly remainder. Remaining cost equals initial cost less rounded cumulative recovery. The UI accepts up to $999,999.99 per field, whole percentages, and three nonnegative months. No refunds, taxes, currency conversion, interest or sharing of private financial data. A matching statement does not establish which agreement was signed.

## Reproduce

Run `python3 -B verify.py` from this folder with Python 3.9+ and Node.js 18+ installed. No network or third-party packages. Typically under five seconds. It executes the JavaScript in index.html and compares each monthly result with a Python Fraction ledger that deducts the unpaid cost month by month.

The planned grid uses every combination of three monthly receipts in {0, 1, 99, 100, 101} cents, initial costs in {0, 1, 100, 300} cents and shares in {0, 1, 33, 50, 99, 100} percent. All 3,000 cases agreed across the two implementations. Two additional examples and six invalid inputs are checked separately. Exploratory finding within the grid: 734 cases have different payment sequences, including 69 where the final amounts are identical. These are small synthetic boundary cases, not a sample of real deals. We have no user study or field outcomes.

## Sources and authorship

[DistroKid](https://support.distrokid.com/hc/en-us/categories/360001857274-Getting-Paid) and [Sonic Tune](https://sonictune.co/royalty-split-calculator) illustrate different approaches to recoupment. This educational model is independent of both. It is not accounting, financial or legal advice.

Created for Global FinTech Innovation Challenge 2026. OpenAI Codex generated the code, examples, tests, analysis and text under participant direction. An AI-generated concept informed the interface. The images here show the running application. No prior project code or third-party datasets are included.
