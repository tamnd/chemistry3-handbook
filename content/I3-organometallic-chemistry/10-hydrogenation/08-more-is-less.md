---
title: More Is Less
---

Eight runs lie on the table. Somebody has changed one thing at a time, and in the last two runs two things. You get the table and no more. What waits in the flask, and what works?

## The question {#sec:hyg-runs-question}

*Which species waits, what has to come to it, and what has to leave?*

The runs are *computed, not measured*. A program took a rate law, chose its numbers, and put small errors on the results. Which law it was stands below in the comparison. All amounts are multiples of those in run 1, so the table has no real amounts.

::: figure fig:hyg-runs {fig=i3-10-runs-of-the-data-lab width=1}
The eight computed runs. An empty square has the same value as run 1.
:::

:::: lab lab:hyg-more-is-less (Four orders from eight runs) {kind=data data=hydrogenation-runs}

1. Compare run 2 with run 1. What does twice the rhodium do? If the rate goes up by a factor $f$ when the amount doubles, the order is $\log_2 f$, that is, $\ln f/\ln 2$.
2. Do the same for hydrogen (run 3), for the alkene (run 4) and for phosphine (runs 5 and 6). For run 6 the amount is four times as large, so divide by $\ln 4$.
3. Round each order to the nearest whole number, and write down how far you had to round.
4. Look at run 7. Alkene and phosphine have both doubled. What do you find, and what does it say about the way in which the two stand in the law? Keep run 8 for the end.
5. Draw one divided by the rate against the amount of phosphine divided by the amount of alkene. For run 2 divide the rate by 2 first. Put a straight line through the points. Read off where it meets the upright axis.
6. The value on the axis, divided by the value of the line at 1, is the share of the rhodium that works in run 1. How large is it, and how sure are you?
7. Write down the formula of the species that waits. Which count does it have? Would you find it with an instrument that shows each complex?

::::

## Compare {#sec:hyg-runs-compare}

| Changed | Factor in the rate | Order | Whole number |
| --- | --- | --- | --- |
| rhodium × 2 | $2.01/0.98 = 2.05$ | 1.04 | 1 |
| hydrogen × 2 | $0.98/0.98 = 1.00$ | 0 | 0 |
| alkene × 2 | $1.80/0.98 = 1.84$ | 0.88 | 1 |
| phosphine × 2 | $0.54/0.98 = 0.55$ | −0.86 | −1 |
| phosphine × 4 | $0.28/0.98 = 0.29$ | −0.90 | −1 |

*What it says.* An alkene has to come, a phosphine has to leave, and hydrogen is there already. So the waiting species has rhodium, *hydrogen*, and one phosphine more than the working one: $\ce{RhH2ClL3}$, with 18 electrons. The program used exactly this:

$$\text{rate} = \frac{k[\mathrm{Rh}]}{1 + 9\,[\mathrm{P}]/[\mathrm{S}]}$$

*Run 7* has the rate of run 1. The law knows only the *quotient* of phosphine and alkene. The two fight for one place on the metal, and if both double, the fight ends as before.

*Run 8* is a test, because we have not used it yet. Four times the alkene and twice the hydrogen should give $10/(1 + 9/4) = 3.08$ by this law. The table has 3.02, and 2 in 100 is the size of its errors.

*Why 0.88 and not 1?* Because not all of the metal waits. If one in ten already works, twice the alkene cannot double it to more than the metal has. A rounded order is a hint that the law has an end on that side.

*The straight line.* A line through all points with equal weight meets the axis at 0.14 and has the value 1.00 at 1. So 14 in 100 work. The program had 10 in 100. With errors of only 2 % the answer is wrong by almost a half! Look at the line and you see why: the axis is far from most points, and what you seek is a small rest between large numbers. An honest report says "between 8 and 18 in 100".

*Would you see it?* The waiting one, yes: nine of ten rhodium atoms are in it. The working one is also there in our table, with one in ten. In the real flask the share is so small that nobody saw it with cyclohexene (@sec:hyg-wrong-guests).

## Change one thing {#sec:hyg-runs-change}

Suppose that the red complex $\ce{RhClL3}$ waits, and hydrogen is slow to add after a phosphine has gone. Fill in the rates that runs 2 to 6 would then have, roughly. Which single run tells the two cases apart best?

(About 2, 2, 1, 0.5 and 0.25. Runs 3 and 4 both tell: hydrogen would count, and the alkene would not. Runs 5 and 6 tell nothing, for in both cases a phosphine has to leave.)
