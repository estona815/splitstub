# SplitStub 2 • Which statement should you request?

[Walk through the example](story.md) · [View screenshots](gallery/) · [Reproduce the comparison](evidence.md)

Open index.html directly first. If the browser cannot open local files, extract this folder, open a terminal here and run `python3 -B start.py` with Python 3.9 or later. Use the printed address on this computer if the browser does not open automatically. Press Control+C in that terminal when finished. Only index.html is served on a temporary loopback port. No packages or internet required. The optional server stays on your computer.

## Does the first month above cost always work?

Run `python3 -B threshold.py` from this directory with Python 3.9+. It uses the standard library. The shortcut requests the first missing month in which cumulative revenue exceeds the bill. Both methods separate 1,560 of 1,895 ambiguous whole-dollar records. On a separate cents grid the shortcut separates 379 of 2,922 ambiguous records. Comparing all allowed schedules finds 412.

To replay the primary recommendations in the actual calculator, use `python3 -B threshold.py --browser` with Playwright, Chromium and WebKit installed. This opens the local HTML and excludes conditional alternatives. All records are synthetic. Multiple March amounts may come from one deal.

## Try the gallery example

Choose **March statement only** in the deal menu. Both rules pay B $150 in March. Check February next. Type 20 in the February payment field, then replace it with 45. Select Reset to return to the original studio bill.

## Can one cent change the answer?

Choose **Rounding trap**. Each month brings in $1.01. The studio bill is one cent and B’s share is 50%. With only March’s $0.51 payment, the tables point to B’s share first. Yet pool first also fits when each month is rounded separately. Ask whether fractions carry over. Enter 0.50 for February to separate those explanations.

The extra check looks for a competing rule when exactly one cumulative schedule fits. It keeps the original tables and requires exact cents. It does not resolve every mismatch or identify a real contract.

## What to show

1. Two musicians split earnings equally. A paid the $100 studio bill. Does the song pay A back before the split, or does only B’s share cover it? On the same $240 revenue, B receives $70 or $20.
2. In Statement check, change February to 0. Neither rule fits. Read the first disagreement for each rule. Change March to 20. Only the second fits.
3. Clear February and March. January alone fits both. Check February next. Pool first predicts $20 and B’s share first predicts $0. Enter 0 in February, then try 20 and 10. The verdict changes from share first to pool first to neither. A match cannot establish the signed terms.
4. Select One-cent test. Open Trace each payment. B’s one cent moves from February to March even though the total stays the same. Select No costs to recover to show the two schedules agree.

Use fictional values only. This three-month illustration assumes nonnegative USD amounts, whole percentage shares and no refunds, fees or tax adjustments. 
## Source check and print
Reset. Change the cost to 200. The statement still contains example payments from the original deal. Type 0 in February and select Clear example payments. February remains entered while January and March become unknown. A zero counts as evidence. A blank does not. Print from the browser to see both tables on one sheet even with the trace closed. Invalid amounts suppress the review. Reset restores the original example.

## Which statement to check
Clear example payments. The earliest missing month is January, but both methods pay zero then. February can distinguish them. The suggestion always uses monthly payments even with the cumulative chart on. If the three monthly amounts coincide, the app points back to the agreement. This is a comparison of two hypothetical schedules, not evidence of the signed terms or a measured improvement in user performance.

## Reproducible comparison
In a synthetic grid, 1,045 of 4,576 partial statements had a missing month that separated these two schedules. Checking the first blank month separated them in 615 of those cases. Checking the first differing month did so in all 1,045 by construction. For 3,531 inputs, the schedules agreed throughout. Each scenario counts equally. This describes model outputs, not measured user savings or real payout frequencies.

Grid in cents. B percentages 0, 1, 33, 50, 67, 99, 100. Costs 0, 1, 5, 10000. Each month independently uses 0, 1, 6000 or 12000. Include known prefixes of length zero, one or two only when both schedules agree on every known month. Compare the two payments for the next requested month. Check monthly differences of cumulative entitlements rounded half up.

## Checking pasted amounts

Leading and trailing spaces are ignored. The full input is checked before comparison. Run python3 -B padded_input.py to reproduce the padded amount checks in Chrome. No real clipboard or statements are used.

## Compare without retyping

Use a custom deal, open the one-cent example, then try another preset. Return to my deal restores the first custom entries, their source labels, chart mode and trace. Changes made while exploring examples are temporary. Only one deal is held in memory. Reset clears it. Closing the page loses the draft. Use fictional amounts only.

See evidence.md for a worked example where a later payment gives a wider gap. The exact cent check is unchanged.

## When is a sample payment considered entered?

A payment equal in cents to the original example keeps its example label even if spaces, zeros or formatting change. To enter the same amount independently, empty the field first or use Clear example payments, then type the value. A different amount counts as entered. Source labels describe input history and do not verify a statement. Run python3 -B source_check.py with Chrome, Playwright and PyMuPDF for the screen and print checks.

When asking for a missing statement, the app also checks for amounts outside the two displayed predictions that are still possible with separate monthly rounding. Run python3 -B hint_audit.py with Node.js available.
