# Reproduction notes

Open the gallery in order or follow story.md. Use the index.html packaged beside this file. The original release lacks the next-month suggestion.

| Image | What to look for |
|---|---|
| 01 | March pays $150 under either rule. February separates them. |
| 02 | February at $20 rules out pool first. |
| 03 | February at $45 conflicts with both schedules. |
| 04 | Equal final totals conceal a one-cent timing difference. |
| 05 | The first distinguishing month and a later month with a larger gap. |

## Optional verification

From the extracted folder use Python 3.9 or newer. The demo needs only a browser. For the optional checks, run without Python optimization.

- Run `python3 -B verify.py` with Node.js on PATH to compare the app engine with a separate month-by-month ledger for 3,000 cases, two extra inputs and six invalid inputs.
- Run `python3 -B replay.py` with Python Playwright and Google Chrome installed to render each statement and compare the displayed guidance with an independent forward ledger. It runs offline after installation. It calls the app’s redraw function directly for each case. The gallery follows normal inputs.

This extends the README experiment from consecutive known months to every incomplete subset on the same synthetic grid. For each schedule pair, keep each subset of zero, one or two monthly observations once if both rules agree on those observations. Rank only missing months. Break revenue ties in calendar order. A choice succeeds when the two modeled monthly payments differ in cents. There is no penalty for how hard a statement is to obtain.

Of the 2,103 distinguishable cases, 115 favored the earliest missing month over the highest-revenue one, and 565 favored the reverse. The remaining cases tied. A suggested month need not be unique. The 4,576 prefix cases are included in the 10,342 and must not be added again.

Run python3 -B return_check.py with Playwright and Chrome. The test compares typed entries, unknown amounts, example labels, the ledger, verdict and print text before and after an example detour. It also restores invalid input without showing a valid verdict. No real artist data was used.

## When a later statement is more informative

Clear the example payments. Set B’s share to 40 and cost to 99.99. Enter 100.01, 0.99 and 100.01 as net amounts. The first differing month is January ($0.01 versus $0). March gives a wider separation ($40.01 versus $0). Both are exact differences. The earliest suggestion stays first. The extra hint appears only if another missing month has a strictly wider gap. Tied months keep calendar order.

The app always matches exact cents. A separate sensitivity study asks what would happen if a newly requested payment were only known to within one cent. This artificial bound applies only to the next observation. Two possible ranges separate if their gap exceeds two cents. It does not relax any match or estimate actual reporting errors.

Run python3 -B distance.py in this folder with Node.js available. On the original grid (10,342 incomplete statements), both approaches separated 1,235 cases under that bound. On a separate grid (2,727), the counts were 1,060 and 1,127. The widest gap occurred later in 136 of these 2,727 cases. Shares were 25, 40, 60 and 75 percent, costs 2, 50 and 9,999 cents, each monthly net 25, 99, 2,500 or 10,001 cents. The example above was selected for the largest increase starting from a one-cent difference on this second grid. It is deliberately extreme. No real statements were used.

Test the example in offline Chrome with python3 -B wider_check.py using Playwright.

## Sensitivity to the rounding period

Run python3 -B rounding_check.py with Python 3.9+ and Node.js. No dependencies or accounts are needed. Allow a few seconds.

Use the same 3,000 synthetic deals as verify.py. For each repayment rule, pay B the independently rounded monthly amount, then reveal each of seven nonempty subsets of months. The Python reference applies each payment to a running fractional debt before rounding. The app derives monthly amounts from changes in unrounded cumulative entitlement.

Under cumulative rounding alone, 5,692 of the 42,000 observations fit just the generating rule, 34,260 fit both, 1,550 fit neither and 498 fit only the opposite rule. All 498 generate a warning. These are overlapping scenarios on a fixed grid, not data from artists. This check covers monthly versus cumulative half-up rounding only. It cannot resolve fees, alternate tie rules or reporting delays.

The Rounding trap example was selected after the comparison to show the failure with equal monthly receipts. The original gallery and tables still use cumulative rounding.

## When neither cumulative schedule fits

Run `python3 -B monthly_audit.py` with Node installed. Among the 1,550 monthly-rounded cases rejected by both cumulative tables, rounding each month separately explains 319 under pool first alone, 81 under share first alone and 1,150 under both. The app now shows the matching rules and the first differing payment for one of them. These counts include overlapping scenarios. 21,000 deliberately excessive payments stayed unmatched.
