---
title: One Solution Measures Another
---

We have a solid that holds still. In this section it tells a bottle its number. You will do it with a pencil. The numbers are invented, but a careful student would get numbers like these.

## From a mass to a concentration {#sec:std-by-mass}

::: definition def:std-standardisation (Standardisation) {lean="none: a definition of a word, with nothing to prove"}
**Standardisation** is the measurement of the concentration of a solution against a standard, together with its uncertainty and its date.
:::

A portion of the phthalate lies dissolved in a flask, with a drop of an indicator. The base runs in from a burette until the colour turns and stays. Then there was as much hydroxide as there was salt, one to one (@eq:sol-titration). @fig:std-path shows the way of the units, and the first example walks it.

::: figure fig:std-path {fig=a1-03-from-gram-to-mole-per-litre width=1}
From a mass to a concentration in three steps. The equation of the reaction stands in the middle: one hydroxide for one proton.
:::

::: example ex:std-khp (What the salt told the bottle)
The portion has a mass of 0.5105 g, and the base needs 24.87 mL. The molar mass is 204.22 g/mol.

$$ n = \frac{\qty{0.5105}{g}}{\qty{204.22}{g/mol}} = \qty{2.4998}{mmol}, \qquad c = \frac{\qty{2.4998}{mmol}}{\qty{24.87}{mL}} = \qty{0.10051}{mol/L}. $$

If the bottle had "0.1000 mol/L" on it, each of its results was wrong by half a percent.
:::

Is this number ready for the label? Not yet. It misses two corrections and one uncertainty.

## The air holds up the salt {#sec:std-buoyancy}

A balance is set with steel weights. The salt is lighter than steel, so the same mass of it takes more room, and the air holds it up a little more. The balance shows too little. Volume F2 has the law for it (@law:wei-buoyancy).

::: example ex:std-buoyancy (A small thing beside a smaller one)
The air has a density of 0.0012 g/mL, steel has 8.0 g/mL, and the phthalate has 1.636 g/mL [@wikipediakhp2026]. The true mass is larger than the shown one by the factor

$$ 1 + \qty{0.0012}{} \times \left( \frac{1}{\qty{1.636}{}} - \frac{1}{\qty{8.0}{}} \right) = \qty{1.00058}{} . $$

So the salt has 0.5108 g and not 0.5105 g. Is 0.058 percent worth a line? It is nearly eight times the uncertainty that the paper of the salt gives, which is 0.0076 percent. Whoever pays for such a salt and forgets the air has thrown the money away. But for a vinegar that is good to 1 percent, forget the air and sleep well.
:::

The second correction is the purity, 0.999934. With both, the amount is $0.51080 \times 0.999934/204.22$, which is 2.5010 mmol, and the concentration is $2.5010/24.87 = 0.10056$ mol/L.

## Three runs and four doubts {#sec:std-budget}

Nobody trusts one run. @fig:std-three-runs has three of them, with other portions of the salt.

| Run | Mass shown, g | Volume, mL | $c$ with both corrections, mol/L |
| --- | --- | --- | --- |
| 1 | 0.5105 | 24.87 | 0.10056 |
| 2 | 0.5212 | 25.41 | 0.10049 |
| 3 | 0.4987 | 24.28 | 0.10063 |

::: figure fig:std-three-runs {fig=a1-03-three-runs width=1}
Three standardisations of one bottle, each with one standard uncertainty to both sides, and the mean with its own. The dashed line is what the label said before. The numbers are invented.
:::

The portions are not equal, and this is good. If somebody makes the same fault in each run, for example one drop too many, equal portions hide it and unequal ones can show it.

The mean is 0.10056 mol/L, and the three scatter by 0.07 percent. How sure is it? We look for the doubts one by one, as in Volume F3. For one run they are:

| Cause | How large | Relative | Share of the square |
| --- | --- | --- | --- |
| the mass, by difference | 0.15 mg of 511 mg | 0.029 % | 4 % |
| the purity on the paper | 0.0076 % with the factor 2.04 | 0.004 % | 0.1 % |
| the burette | 0.029 mL of 24.87 mL | 0.116 % | 65 % |
| the end point | 0.02 mL of 24.87 mL | 0.080 % | 31 % |
| all together | | 0.144 % | 100 % |

The number of the burette comes from its maker. A burette of 50 mL may be wrong by 0.05 mL [@hughes1959], and nobody says where inside. So we divide by $\sqrt{3}$ (@eq:bud-flat). @fig:std-shares draws the four shares.

::: figure fig:std-shares {fig=a1-03-which-bar-wins width=1}
Who makes the doubt of one run? Each bar is the share of the square. The salt and its paper hardly count, and the burette wins.
:::

Do three runs help? With the end point and the mass, yes. They differ from run to run, and the mean of three has $0.07/\sqrt{3} = 0.04$ percent of scatter. But all three runs used the same burette, with the same wrong marks. This part does not get smaller. Together the mean has $\sqrt{0.04^2 + 0.116^2} = 0.12$ percent. So the label says

$$ c = \qty{0.10056}{} \pm \qty{0.00012}{} \text{ mol/L.} $$ {#eq:std-label}

Here ± means one standard uncertainty, as always in this volume. This is a good number, and it goes from here to Chapter 13. If you want a better one, it is clear where to begin.

## Leave out the burette {#sec:std-leave-out}

What does a burette do? It turns a liquid into a number. A balance can do this better. Some laboratories put the base into a small bottle with a tip and weigh the bottle before and after (@fig:std-by-mass). This is a titration by mass.

::: figure fig:std-by-mass {fig=a1-03-by-volume-by-mass width=1}
The same standardisation, read on a burette and on a balance. The doubt of the reading falls from 0.116 percent to less than 0.01 percent.
:::

For our first run the bottle got lighter by 24.92 g, with the air already corrected. So one kilogram of the solution holds $2.5010/24.92 = 0.10036$ mol of base. The unit is mol/kg of solution. In return the number does not care how warm the room is, because a mass does not grow in summer. A litre does.

The doubt of 25 g on a good balance is far below 0.01 percent. The end point is left, with 0.08 percent, and the total falls from 0.14 to 0.09 percent. Now the drop is the weakest link, and it can be made smaller: near the end one lets half drops or quarter drops fall. In this way the doubt moves from one place to the next, and each time you follow it.

## A standard for electrons {#sec:std-dichromate}

The same steps work when the reaction moves electrons and not protons. Potassium dichromate sets iodine free from iodide, and thiosulfate takes the iodine back:

$$ \ce{Cr2O7^2- + 6 I- + 14 H+ -> 2 Cr^3+ + 3 I2 + 7 H2O} $$

$$ \ce{I2 + 2 S2O3^2- -> 2 I- + S4O6^2-} $$

One dichromate takes six electrons. So it makes three iodine molecules, and they need six thiosulfates.

::: example ex:std-dichromate (Six for one)
0.2452 g of dichromate with 294.18 g/mol are 0.8335 mmol. They call for $6 \times 0.8335 = 5.001$ mmol of thiosulfate. If 50.12 mL of the solution were needed, its concentration would be 0.09978 mol/L.

Now read the paper of the salt, SRM 136f. It promises its number for portions of 250 mg or more [@srm136f]. Ours has 245 mg! The sum is right, and still a careful chemist would weigh a little more, or say on the page that the promise of the paper was left behind by 5 mg.
:::

## The bottle meets the air {#sec:std-carbon-dioxide}

The label is written, and the bottle goes back to the shelf. The air visits it, too. Carbon dioxide from the air dissolves in the base, and

$$ \ce{CO2 + 2 OH- -> CO3^2- + H2O} . $$

Two hydroxide ions are gone, and one carbonate ion is there (@fig:std-base-meets-air). Has the bottle become weaker? It depends on who asks.

::: figure fig:std-base-meets-air {fig=a1-03-base-meets-air width=1}
One carbon dioxide molecule enters. Two hydroxide ions become one carbonate ion. The carbonate can still take two protons, but it takes them at two different pH values.
:::

A carbonate ion can take two protons. It takes the first one near pH 10, and the second one near pH 6. An indicator that turns near pH 8.3 stops the titration between the two. It sees one proton for each carbonate, and the other hydroxide is lost for it. An indicator that turns near pH 4 waits until both protons are on. It sees two, as many as the two hydroxide ions would have taken.

::: example ex:std-soda-from-the-air (One base, two answers)
A portion of base had 25.0 mmol of hydroxide. While it stood, 0.5 mmol of carbon dioxide got in. Now it has $25.0 - 2 \times 0.5 = 24.0$ mmol of hydroxide and 0.5 mmol of carbonate.

- To pH 8.3 it takes $24.0 + 0.5 = 24.5$ mmol of protons. This is 98 percent.
- To pH 4 it takes $24.0 + 2 \times 0.5 = 25.0$ mmol. This is 100 percent, as on the first day.
:::

So for the indicator at pH 8.3 a base loses as much as the amount of carbon dioxide that came in. @fig:std-two-answers draws it.

::: figure fig:std-two-answers {fig=a1-03-one-base-two-answers width=1}
What two indicators say about 25 mmol of base that took up carbon dioxide. One goes down, and the other one does not notice anything.
:::

Which one is right? Both are. They answer two questions. The error comes only when somebody asks with one indicator and uses the answer with the other one. Harvey's advice is simple: end the standardisation at the same pH as the analysis, and the error is in both and cancels [@harveyac21]. Our tablet from the first page and our phthalate both end near pH 8 to 9, so they fit together.

How long does it take? That depends on the bottle. In @fig:std-age a bottle with one litre of our base stands without its stopper. The gas has to come down through the neck by diffusion. For a neck 2 cm wide and 5 cm long this gives 0.15 mmol each day, if everything that comes down is taken up. After a month the two answers are 4.5 percent apart. A closed bottle needs far longer, and laboratories let the air that enters pass through a tube with a powder that holds back carbon dioxide.

::: figure fig:std-age {fig=a1-03-age-of-a-base interactive=age-of-a-base width=1}
One litre of base in an open bottle, and what the two indicators say day by day. Computed for still air with 425 ppm of carbon dioxide. A draught makes it faster. In the web edition you move the days and the size of the bottle.
:::

::: check chk:std-old-bottle
Somebody finds an open bottle with one litre of base. It is of the kind in @fig:std-check-old, and its label says 0.1006 mol/L. With an indicator for pH 8.3 it has 0.0991 mol/L today, and with one for pH 4 it has 0.1006 mol/L.

1. How much carbon dioxide went in?
2. For about how many days has it stood open?
3. Could you find this out with only one of the two indicators?
:::

::: figure fig:std-check-old {fig=a1-03-check-old-bottle width=1}
For the check. The two answers of one litre of base, day by day, in mol/L.
:::
