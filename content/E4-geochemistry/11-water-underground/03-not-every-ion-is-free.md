---
title: Not Every Ion Is Free
---

## Ions in company {#sec:gwt-company}

The sheet says "calcium 636 mg/L". The laboratory has counted every calcium atom. It cannot tell you what each one was doing.

A calcium ion has two charges. It drifts among sulfate ions with two charges of the other sign. Now and then two of them meet, and they stay together for a moment, as a pair $\ce{CaSO4}$ in the water. The pair has no charge. It is still dissolved, and the sheet counts it. But while it lasts, this calcium takes no part in building or feeding a crystal. With hydrogencarbonate the same happens, only more weakly.

::: figure fig:gwt-company {fig=e4-11-ions-in-company width=1}
Calcium in a water with much sulfate. Of ten calcium ions seven are free and three go in pairs. The laboratory counts ten.
:::

How many ions are taken? That is an ordinary equilibrium with a constant. For $\ce{Ca^2+ + SO4^2- <=> CaSO4}$ in water its logarithm is 2.30, for calcium with hydrogencarbonate 1.11, and for calcium with carbonate 3.22 [@ball1991]. Large charges like each other's company.

A second effect works even on the free ones. Each ion has a cloud of the opposite charge round it, and this makes it act as if there were fewer (@def:act-ionic-strength). Activity takes care of that. The pairs come on top.

## A spring from gypsum {#sec:gwt-gypsum}

Does all this matter? Try it on a real water. Jumping Springs in New Mexico come out of beds of gypsum. The analysis is of 1949 [@hem1985, Table 15].

::: example ex:gwt-gypsum-spring (Is this spring full of gypsum?)
The sheet has 636 mg/L of calcium and 1570 mg/L of sulfate. The constant of gypsum is $10^{-4.58}$. The temperature and the pH were not written down, and we take 25 °C and pH 7.

*First try: moles only.* $636/40.08 = 15.9$ and $1570/96.06 = 16.3$ mmol/L. The product is $2.59 \times 10^{-4}$, its logarithm is −3.59, and the index is $-3.59 + 4.58 = +0.99$. Ten times too full. In a spring that has run through gypsum for ages? That is hard to believe.

*Second try: the crowd.* If every ion on the sheet were free, the ionic strength would be 0.070 mol/L. The pairs of the third try take some away, and near 0.047 is left. With this value @eq:act-davies gives an activity coefficient of 0.463 for ions with two charges. Both ions have it, so the logarithm falls by $2 \times 0.334$, and the index is +0.32.

*Third try: the company.* Now count the pairs, with calcium and magnesium on one side, and sulfate, hydrogencarbonate and carbonate on the other. A small program finds that 67.9 percent of the calcium is free, and 65.9 percent of the sulfate. The factor $0.679 \times 0.659 = 0.447$ takes away 0.35 more. The index is −0.02.

*What it means.* The spring is full of gypsum, as nearly as one can say. One mole of sulfate came with each mole of calcium, also as nearly as one can say. The rock and the sheet agree, once each ion has been asked whether it is free.
:::

So the first try was wrong by a factor of ten, and nothing was wrong with the analysis.

In sea water the company is still larger. The manual of a much used program has it worked out [@parkhurst2013]. Of the calcium 90 percent is free. Nine of the other ten parts go with sulfate. Of the carbonate ions only 22 in a hundred are free. The others go with magnesium, calcium and sodium.

::: figure fig:gwt-free {fig=e4-11-free-and-total width=1}
Free calcium and calcium in pairs, as shares of what the laboratory counts. The sea is from the manual [@parkhurst2013]. The springs are computed from the analyses in [@hem1985].
:::

## What the program does {#sec:gwt-program}

Ten kinds of ions and a dozen pairs: how can one find them all at once? The pairs depend on the free ions, the free ions on the pairs, and the activity coefficients on both. You do it in rounds, as you do with a weak acid by trial.

1. Suppose that all ions are free.
2. Compute the ionic strength and the activity coefficients.
3. Compute each pair from its constant.
4. Take the pairs away from the totals. What is left is free.
5. Go back to 2, until nothing changes any more.

A dozen rounds are enough. The Geological Survey gives such programs away, and their constants stand in open tables [@parkhurst2013; @ball1991]. The output has a line for each mineral that the table knows, with its index. Sea water gets +0.68 for calcite, −0.64 for gypsum and −2.48 for table salt.

::: figure fig:gwt-program {fig=e4-11-what-the-program-asks width=1}
What goes in, what the program brings along, and what comes out. Two of the inputs are weak.
:::

## Two weak numbers {#sec:gwt-weak-inputs}

A program does not ask whether your numbers are true. Which of them does the most harm when it is wrong?

Take Big Spring at Huntsville in Alabama. It comes from limestone, at 16.1 °C, with pH 7.5, 48 mg/L of calcium and 152 mg/L of hydrogencarbonate. Our program gives an index of −0.18, and the report has −0.21 [@hem1985]. So the spring is near full. Now spoil the sheet, one number at a time.

| what is wrong | new index | change |
|:--|--:|--:|
| nothing | −0.18 | |
| calcium 5 percent too high | −0.16 | +0.02 |
| temperature 5 °C too high | −0.10 | +0.08 |
| 25 °C put in, because nobody wrote the temperature down | −0.05 | +0.13 |
| pH 0.3 too high | +0.12 | +0.30 |

Table: One spring, and four faults.

The laboratory measures calcium well. It is not to blame. The pH and the temperature belong to the *place*. The bottle warms up in the car, gas leaves it through the smallest bubble, and the pH climbs. That is why a careful worker measures both at the spring itself. At the Geological Survey this was not common practice until the late 1960s [@hem1985]. Many old analyses have a pH from the laboratory, and an index from such a sheet is a guess with two decimals.

There is a fine witness for this. Blackbird Creek spring in California was measured at the spring in January 1967, with pH 7.54. The rest of the water stood in its bottle for six months. Then the laboratory looked again, and the pH was 8.40 [@hem1985, Table 11]. If you put the calcium of the first day together with the pH of the last one, you get an index of +1.24. The first day itself gives +0.42.

But the bottle had more to tell than a wrong pH. That is the next section.

::: check chk:gwt-worst-error
@fig:gwt-check-error shows the index of a water with three possible faults.

1. Which fault moves the point across zero?
2. A friend has a new instrument that gives the calcium to 0.1 percent, and a pH from a paper strip that is good to 0.3. How well does he know the index?
3. Which one thing would you ask him to improve?
:::

::: figure fig:gwt-check-error {fig=e4-11-check-which-error-is-worst width=1}
For the check above. The index of Big Spring, and how far each fault moves it.
:::
