---
title: Two springs in one field
---

In 1963 three governments signed a treaty in Moscow. Many bombs had been tested in the open air before, and their dust had gone round the Earth. Twenty-three years later, in April 1986, a reactor in the Soviet Union was destroyed. The wind took a part of what was in it across Europe, and where it rained, it came down.

Both clouds carried caesium-137. It is a frequent piece of a split nucleus, it lives for decades, and it sends out a gamma ray that a counter knows (@sec:sur-one-name). So both left the same mark in the same soil. How do you tell two marks apart that look the same?

## Less than a speck {#sec:fal-less-than-a-speck}

First the amount. Researchers from five countries measured the soil of 160 fields in the west of Europe, all of them flat grassland that had not been ploughed [@meusburger2020]. The samples are from 2009. In the middle field, with as many fields above as below, one square metre had 2349 becquerel of caesium-137. That sounds like much. What does it weigh?

::: example ex:fal-how-little (How little is that?)
*Given.* 2349 Bq of caesium-137 on one square metre, half-life 30.08 years. The highest of the 160 fields had 52,370 Bq. *Find the masses.*

*Plan.* From the activity to the number of atoms with $N = \mathcal{A}\tau$, and from the atoms to grams.

*The mean life.* $\tau = 30.08/\ln 2 = 43.4$ years, and this is $1.37\times10^{9}$ s.

*The atoms.* $N = 2349 \times 1.37\times10^{9} = 3.2\times10^{12}$.

*The mass.* $3.2\times10^{12}/(6.02\times10^{23}\ \text{mol}^{-1}) \times 137\ \text{g/mol} = 7.3\times10^{-10}$ g. That is 0.73 nanograms.

*The highest field.* It has 22 times as much, so 16 nanograms.

*Look back.* A grain of table salt weighs about 60 micrograms. That is 80,000 times as much as the caesium-137 of the middle field.
:::

::: figure fig:fal-speck {fig=p10-14-less-than-a-speck width=1}
What lies on one square metre, by its mass. The step from one bar to the next is written beside it. Measured fields; the grain of salt is a cube with edges of 0.3 mm.
:::

No balance finds a nanogram in a sack of soil, and no eye does. A counter does, because each atom that decays reports by itself. The price is that we count atoms that are about to disappear. The strength of this method and the reason for the fear have the same root: *one single atom can be heard*.

## What fell and what is left {#sec:fal-what-is-left}

The same researchers made a balance for the whole region, 1.32 million square kilometres from France to northern Italy. A petabecquerel, PBq, is $10^{15}$ becquerel.

::: example ex:fal-two-springs (A balance of two springs)
*Given.* In 1963 the soil of the region had 3.9 PBq of caesium-137 from the tests. In April 1986 it got 3.1 PBq more. *What was there on 1 August 2009?*

*To 1986.* That is 22.8 years. A share of $2^{-22.8/30.08} = 0.59$ is left, so $3.9 \times 0.59 = 2.3$ PBq.

*The new rain.* $2.3 + 3.1 = 5.4$ PBq.

*To 2009.* That is another 23.3 years. A share of 0.585 is left, and $5.4 \times 0.585 = 3.2$ PBq.

*The parts.* The older one is now $2.3 \times 0.585 = 1.35$ PBq and the newer one $3.1 \times 0.585 = 1.8$ PBq. So 43 of 100 becquerel are still from the tests.

*Look back.* The paper has 1.4 and 1.8, and it gives 44 percent for the older part, with a doubt of 18 percent [@meusburger2020].
:::

::: figure fig:fal-europe {fig=p10-14-caesium-of-europe width=1 interactive=caesium-of-europe}
Caesium-137 in the soil of western Europe: 1963, just before and just after the rain of 1986, and 2009. The thin lines show the doubts that the paper gives. Drawn from the table of the paper, which is open [@meusburger2020].
:::

One thing in this balance may surprise you. The two parts keep their ratio for all time. They are the same nuclide, so they decay with the same share in each year. *Waiting does not separate them.*

## A ratio tells the source {#sec:fal-ratio}

If the caesium-137 cannot tell us where it is from, its companions can. Neither rain came with caesium-137 only.

*A companion that is short-lived.* The rain of 1986 brought caesium-134 as well. The scientific committee of the United Nations gives 47 PBq of it beside 85 PBq of caesium-137 for the whole accident [@unscear2020annexb], a ratio of 0.55. Caesium-134 has a half-life of 2.07 years. In the soil of 1986 it was the mark of the new rain, for the caesium-134 of 1963 was long gone.

::: figure fig:fal-ratio {fig=p10-14-ratio-tells-the-source width=1}
The ratio of caesium-134 to caesium-137 in the years after 1986, on an axis with steps of ten. After 20 years it has fallen from 0.55 to 0.001. Model from the two half-lives and the ratio at the start.
:::

*A companion that stays.* After twenty years this mark has faded. The researchers of 2009 had to look for another one, and they took plutonium, a heavy element that the tests had left in the soil everywhere in traces. In their region the accident added practically none. So they measured the plutonium in each field and multiplied: 26.2 Bq of old caesium-137 belong to each becquerel of plutonium-239 and plutonium-240. What was more than this came in 1986.

*A brother with a long life.* There is also caesium-135, which lives for more than a million years. Its ratio to caesium-137 was not the same in the two clouds. A group in Vienna and Hannover used it for the meat of wild boars. In samples of human tissue from the Vienna of the 1960s there are 1.99 atoms of caesium-135 for each atom of caesium-137. For the accident of 1986 they took 0.53 [@stager2023].

All three ways need the same small piece of arithmetic.

::: derivation der:fal-two-parts (Two parts from one ratio) {lean="none: a mean of two numbers, solved for the share"}
In a sample a share $f$ of the caesium-137 is old, and the share $1-f$ is new. Let $R$ be the amount of the companion for each unit of caesium-137. The old caesium brings $f R_\text{old}$ of the companion, and the new one brings $(1-f)R_\text{new}$. The sample has the sum:
$$ R = f\,R_\text{old} + (1-f)\,R_\text{new} $$
Solve it for the share:
$$ f = \frac{R - R_\text{new}}{R_\text{old} - R_\text{new}} $$ {#eq:fal-two-parts}
:::

Try the ends. With $R = R_\text{old}$ everything is old, and with $R = R_\text{new}$ nothing is. In between the share is the place of $R$ on the line between the two ends. If the two clouds had the same ratio, the bottom would be zero, and no arithmetic could help.

::: example ex:fal-boar (A boar with two springs)
*Given.* The caesium in a piece of meat has 0.90 atoms of caesium-135 for each atom of caesium-137. The ends are 1.99 for the tests and 0.53 for 1986. *How much of it is from the tests?*

*Compute.* $f = (0.90-0.53)/(1.99-0.53) = 0.37/1.46 = 0.25$.

*Say it.* A quarter of the caesium-137 in this animal goes back to the tests of bombs, about sixty years earlier.

*Look back.* This is the median of the 48 animals of the study. All of them came from Bavaria, and in single animals the part went from 10 to nearly 70 percent [@stager2023].
:::

## The rain decided {#sec:fal-rain}

A mean says little about a single field. In early May of 1986 it rained heavily in some valleys and not at all in others.

::: figure fig:fal-uneven {fig=p10-14-uneven-rain width=1}
Caesium-137 on one square metre in 2009: a field near the lowest value, the middle one, and the two highest of the study. The highest field has more than 87 times as much as the lowest ones. Measured [@meusburger2020].
:::

The lowest fields of the study lie in the plain of the Po and have less than 600 Bq on a square metre. The two highest lie in the Alps, in Ticino and in Friuli, with 52,370 and 35,920. The researchers divided one part of northern Italy into a square of their map and found values from 419 to 17,800 in it. So a colour on a map is a mean over a whole piece of land. It is no measurement of your garden.

::: example ex:fal-forty-years (Forty years later)
*Given.* The rain of the end of April 1986. The half-lives are 30.08 years for caesium-137, 28.91 for strontium-90 and 2.065 for caesium-134. *What is left at the end of 2026?*

*The time.* 40.7 years.

*Caesium-137.* $2^{-40.7/30.08} = 0.39$, so 39 percent.

*Strontium-90.* $2^{-40.7/28.91} = 0.38$, so 38 percent.

*Caesium-134.* $2^{-40.7/2.065} = 1.17\times10^{-6}$, about one part in a million.

*The prediction.* At the start there were 0.55 Bq of caesium-134 for each becquerel of caesium-137. Now there are $0.55 \times 1.17\times10^{-6}/0.39 \approx 1.6\times10^{-6}$. That is less than a hundred-thousandth, and much less.

*Look back.* Nobody took the caesium-134 out of the soil. It was there in April 1986 with half the activity of its brother, and it went by itself.
:::

::: misconception mis:fal-thirty-years (After thirty years it is gone)
*"The half-life is thirty years, so by now it is over."* After thirty years a half is left, and after sixty a quarter. Others say the opposite: *"It stays for ever."* That is as wrong. After 300 years a thousandth is left. The honest sentence has a time and a share in it, as in @ex:fal-forty-years. More in @sec:fal-gone.
:::

::: figure fig:fal-check-old-new {fig=p10-14-check-old-or-new width=1}
Three samples on the line between the two ends. The numbers are the atoms of caesium-135 for each atom of caesium-137. Invented samples.
:::

::: check chk:fal-old-or-new
Look at @fig:fal-check-old-new. The samples A, B and C have the ratios 0.60, 1.26 and 1.90.

1. Which sample has the most caesium from 1963? Which one was hit hardest by the rain of 1986?
2. Compute the old share of B with @eq:fal-two-parts.
3. A fourth sample has the ratio 2.4. What do you say?
4. Can you see the same thing in a hundred years, with the same ratio?
:::
