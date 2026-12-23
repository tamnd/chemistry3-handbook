---
title: A molar mass with a doubt
---

You look up a molar mass, type it into the calculator, and think no more of it. Nearly every computation in this handbook starts like that. But the number comes from the table, and in the table stand intervals. So the molar mass has a doubt too. Does it ever matter?

Take a small molecule first and see how large the doubt is.

## Two atoms of oxygen, one doubt {#sec:awt-carbon-dioxide}

Carbon dioxide needs one carbon and two oxygens. For carbon the table says [12.0096, 12.0116]. Suppose you know nothing about your gas. Then @eq:awt-interval gives 12.0106 with an uncertainty of 0.00058 (@fig:awt-flat-shape-of-carbon). For oxygen, with [15.99903, 15.99977], it gives 15.9994 with 0.00021.

::: figure fig:awt-flat-shape-of-carbon {fig=f3-12-flat-shape-of-carbon width=0.85}
All that you know about the carbon in a bottle without a history. The dark band is one standard uncertainty to each side of the middle.
:::

The values add up to 44.0094. How do the uncertainties add? The carbon and the oxygen of a gas have separate histories, so these two add as squares, as in @eq:sca-squares-add. But the two oxygen atoms come from the same bottle. If one of them is on the heavy side, so is the other. This is the common push of @sec:sca-shared-push, and it counts double.

::: example ex:awt-carbon-dioxide (Carbon dioxide from an unknown bottle)
What is the molar mass of carbon dioxide, and how sure is it?

*Solve.* The oxygen brings $2\times 0.00021 = 0.00043$, computed before rounding. With the carbon this is
$$ u = \sqrt{\qty{0.00058}{}^2 + \qty{0.00043}{}^2} = \qty{0.0007}{}. $$
So the molar mass is 44.0094 g/mol with an uncertainty of 0.0007 g/mol.

*Another way.* Forget the shapes and add the ends. The lightest carbon with the lightest oxygen gives 44.0077, and the heaviest pair gives 44.0111 (@fig:awt-carbon-dioxide-interval). The middle is 44.0094 again, and 0.0007 fits well inside. A report on uncertainty takes the same example and gets the same two numbers [@possolo2015, example E8].

*The mistake to avoid.* Treat the two oxygens as strangers, and you get $\sqrt{2}\times 0.00021$ in place of the double. Here that hardly shows. For the twelve hydrogens of glucose it would make their part three and a half times too small.
:::

::: figure fig:awt-carbon-dioxide-interval {fig=f3-12-carbon-dioxide-interval width=0.85}
The interval of a molecule is as wide as the intervals of its atoms together.
:::

Are all places between 44.0077 and 44.0111 equally likely? No. To reach the end, the carbon and the oxygen must both be at their ends, and that takes two pieces of luck. In the middle many pairs give the same sum. @fig:awt-roof-of-carbon-dioxide shows what comes out: a roof. Of all its area, 95 percent lie between 44.0080 and 44.0108.

::: figure fig:awt-roof-of-carbon-dioxide {fig=f3-12-roof-of-carbon-dioxide width=0.8}
Two flat shapes added. The shaded part holds 95 percent [@possolo2015, example E8].
:::

The doubt is 16 parts in a million. Is that much or little? It depends on its company.

## The line that nobody sees {#sec:awt-molar-mass-line}

A chemist looks for the concentration of a solution of sodium hydroxide. She weighs a pure solid acid, dissolves it, and lets the base run in until an indicator changes its colour. The acid is potassium hydrogen phthalate, C₈H₅KO₄. Each unit of it takes up one hydroxide ion.

::: example ex:awt-titration (Four doubts in one titration)
She weighed 408.4 mg of the acid. The label promises a purity of 0.9995. The burette gave 20.00 mL. What is the concentration, and which doubt is the largest?

*The value.* The molar mass is 204.2206 g/mol, so
$$ c = \frac{\qty{0.9995}{}\times\qty{408.4}{mg}}{\qty{204.2206}{mg/mmol}\times\qty{20.00}{mL}} = \qty{0.09994}{mmol/mL}, $$
and this is 0.09994 mol/L.

*The doubts.* Everything here is multiplied or divided. Then a doubt of one percent in any factor gives one percent in the result, so we compare uncertainties divided by their values. The first three lines are assumptions of ours, of a size that is usual for such work.

| What | Value | Uncertainty | Divided by the value | Share of the squares |
| ------ | ---- | ----- | ----- | ---- |
| burette | 20.00 mL | 0.02 mL | 0.0010 | 67 % |
| purity | 0.9995 | 0.0005 | 0.0005 | 17 % |
| weighing | 408.4 mg | 0.2 mg | 0.0005 | 16 % |
| molar mass | 204.2206 g/mol | 0.0047 g/mol | 0.00002 | 0.04 % |

The root of the sum of the squares is 0.0012. So the concentration is 0.09994 mol/L with an uncertainty of 0.00012 mol/L.

*Look back.* Leave the last line out, and no digit changes. In @fig:awt-molar-mass-in-a-budget you have to search for it.
:::

::: figure fig:awt-molar-mass-in-a-budget {fig=f3-12-molar-mass-in-a-budget width=0.85}
Who makes the uncertainty of the concentration? The molar mass has a line, and it is too thin to be seen.
:::

Does this mean that you may write 204 and be done? Then you are off by 0.22 in 204, and that is 1.1 parts in a thousand. It is as much as the whole doubt of the burette, and you made it yourself, for nothing. The table is good to five digits here. Take them.

## When does it matter? {#sec:awt-when-it-matters}

So the molar mass is the quiet member of the group. For which works is it not? Two things can bring it forward: an element with a wide interval, or a measurement that is better than usual.

@fig:awt-when-it-matters compares eleven substances with two tools. The line of the burette is the 0.02 mL in 20 mL from above. The line of the balance is a good weighing, 0.1 mg in 1 g. A dot to the left of a line is hidden behind the tool. A dot to the right stands out.

::: figure fig:awt-when-it-matters {fig=f3-12-when-it-matters width=0.8}
The doubt of eleven molar masses, for a bottle without a history. For an interval we take its flat shape, and for a value with a ± we take the ± as one standard uncertainty, which is the careful choice.
:::

Lead and argon stand out even behind a burette. Lithium and zinc stand out behind the balance. The rest is hidden, and glucose, water and common salt with it.

You can turn this round and ask how much you must weigh.

::: derivation der:awt-crossover (The mass from which the table is the weaker part) {lean="none: one division; the content is the meaning of the two uncertainties"}
A weighing has the uncertainty $u_m$, whatever the mass $m$ is. Divided by the value it is $u_m/m$, and it shrinks when you take more. The molar mass has the fixed part $u(M)/M$. The two are equal when
$$ m = u_m\,\frac{M}{u(M)}. $$ {#eq:awt-crossover}
Below this mass the balance is the weaker part. Above it the table is, and a larger sample does not help any more.
:::

With $u_m = 0.1$ mg and pure carbon you get 2.1 g. Few people weigh that much carbon to a tenth of a milligram. For lithium carbonate, Li₂CO₃, it is 0.22 g, and for lead oxide it is 43 mg. These are ordinary amounts. @fig:awt-when-the-table-takes-over shows the three crossings. So here are three works in which the atomic weight can be the largest line:

- counting the moles in a weighed portion of a lithium salt or a lead salt;
- finding the amount of argon from its mass;
- comparing isotopes, where the change of the atomic weight is itself the result.

In the first two you are not helpless. Ask the maker for the isotopes in this batch, or have them measured. A line of knowledge about the bottle beats the whole table, as the mine did in @ex:awt-lead-oxide.

::: figure fig:awt-when-the-table-takes-over {fig=f3-12-when-the-table-takes-over width=0.8}
The doubt of a weighing falls with the mass on the balance, and the doubt of a molar mass stays. Left of its dot a level line is broken, because the balance is the weaker part there. Right of the dot the table is.
:::

## Do you need the mole at all? {#sec:awt-what-cancels}

There is a cheaper way out, and it is easy to overlook. Somebody asks: how many grams of lead are in 100 g of lead oxide? The lead stands in the answer twice, above the line and below it: $M(\ce{Pb})/M(\ce{PbO})$. If your lead is heavier than you think, both grow. How much of the doubt is left?

::: derivation der:awt-what-cancels (A doubt above and below the line) {lean="none: algebra with two fractions; the content is the reading of the last factor"}
Let the lead have the atomic weight $A$ or a slightly larger one, $B$, and let $A_\mathrm{O}$ be the atomic weight of oxygen. The part of lead in the mass is $A/(A + A_\mathrm{O})$ in one case and $B/(B + A_\mathrm{O})$ in the other. The second divided by the first, less one, is the change:
$$ \frac{B\,(A + A_\mathrm{O})}{A\,(B + A_\mathrm{O})} - 1 = \frac{(B - A)\,A_\mathrm{O}}{A\,(B + A_\mathrm{O})} = \frac{B - A}{A}\times\frac{A_\mathrm{O}}{B + A_\mathrm{O}}. $$ {#eq:awt-what-cancels}
The first factor is the change of the lead. The second is the part of *oxygen* in the oxide, and it is small.
:::

For the two ends, 206.14 and 207.94, the first factor is 0.87 percent. The second is 0.071. Together they make 0.06 percent, and @fig:awt-what-cancels shows the same from the two masses.

::: figure fig:awt-what-cancels {fig=f3-12-what-cancels width=0.9}
Lead oxide with the lightest and with the heaviest lead of the interval. The mass of a mole changes much more than the part of lead in it.
:::

So the grams of lead in a lead salt hardly feel the atomic weight, and the moles of the salt feel nearly all of it. If nobody needs the moles, stay with grams.

But look at the second factor before you trust this. It is small because lead is nearly the whole mass of its oxide. In lithium carbonate the light lithium is the small part, and carbon and oxygen are 81 percent of the mass. There the second factor is 0.81, and almost nothing cancels. The interval of lithium moves the molar mass by 0.16 percent, and the part of lithium in it by 0.69 percent. Which way is better depends on who carries the weight.

::: check chk:a-molar-mass-with-a-doubt
1. Glucose has twelve hydrogen atoms, and one hydrogen has an uncertainty of 0.00008. What do the twelve bring together?
2. A friend repeats the titration ten times and takes the mean. Which lines of the table become smaller, and which ones stay?
3. You have 1 g of zinc oxide and a balance good to 0.1 mg. Which is the weaker part, the balance or the table?
4. Boron has the interval [10.806, 10.821]. Which feels it more: the molar mass of boric acid, H₃BO₃, or the part of boron in its mass?
:::
