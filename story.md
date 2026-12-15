# SplitStub

Two artists split royalties. One paid the studio bill. Find the monthly statement that can tell two repayment rules apart.

## The biggest month can hide the difference

Imagine a duo reviewing a $100 recording expense. A paid the bill and B gets 50% of earnings. The song brings in $80 in January, $160 in February and $300 in March. The only statement on hand says B received $150 in March.

That looks like an even split. Yet the same March payment is consistent with two different deals. In one, the track repays A before the split. In the other, B alone repays A out of B’s share. The difference surfaces in February.

## Try it offline

Open index.html in the extracted folder. Choose **March statement only** from the deal menu. March shows an example payment of $150. January and February are unknown.

1. Both rules fit. SplitStub points to February because the two schedules predict different payments. January would tell you nothing. Both predict zero.
2. Enter 20 for February. Only the rule charging B’s share fits. Under pool first, the first two months together generate $240. Repaying $100 leaves $140, half of which goes to B in February.
3. Replace 20 with 45. Neither fits. The app shows the first mismatch for each rule. Ask for more context before drawing conclusions.
4. Select One-cent test. Even identical totals can hide a difference in payment timing. Choose Return to my deal to restore the February contradiction and all the original input labels.

## Can one cent change the answer?

Choose **Rounding trap**. Each month brings in $1.01. The studio bill is one cent and B’s share is 50%. With only March’s $0.51 payment, the tables point to B’s share first. Yet pool first also fits when each month is rounded separately. Ask whether fractions carry over. Enter 0.50 for February to separate those explanations.

The extra check looks for a competing rule when exactly one cumulative schedule fits. It keeps the original tables and requires exact cents. It does not resolve every mismatch or identify a real contract.

## What changed

The first build for this event compared monthly statements and flagged contradictions. The revised prototype also separates example entries from typed values and blank months from zero. When both schedules remain possible, it recommends the earliest missing month with different predicted payments. If none exists, it points back to the agreement.

If a later missing statement gives a wider gap, the app shows both options. The worked example in evidence.md contrasts a one-cent gap in January with $40.01 in March. The match still requires exact cents.

## Testing the question

We simulated 10,342 incomplete statements consistent with both rules. For 8,239, no missing month could distinguish them. Among the other 2,103, the earliest missing month distinguished the schedules in 1,416 cases and the highest-revenue missing month in 1,866. The app found a separating month in all 2,103 by construction. A separate fractional ledger checked the amounts rendered in Chrome.

The examples deliberately include small amounts and extreme shares. Counts describe this grid only. We did not test real statements or measure time saved by artists.

## Scope and credits

This fictional USD exercise illustrates payment timing. It cannot determine contractual obligations. It omits taxes, fees, refunds and currency changes. DistroKid’s getting-paid resources and Sonic Tune’s calculator informed the example. Links appear in the app. OpenAI Codex generated the implementation, analysis, tests, examples and text under participant direction. An AI-generated design reference informed the layout. Screenshots show the running prototype. This revision builds on the SplitStub version created for this event. No earlier contest entry was reused.
