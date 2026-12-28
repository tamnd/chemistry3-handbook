---
title: The Gas Tells the Fuel
---

## One in, one out {#sec:nut-ratio}

The air that left the box in Connecticut was analysed day after day. Why such an effort? They had the heat already. But the air knows something that the heat does not know: *what* is burning.

Go back to the two equations. For glucose, six molecules of oxygen go in and six of carbon dioxide come out:

$$\ce{C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O}$$

For palmitic acid, it is 23 in and only 16 out:

$$\ce{C16H32O2 + 23 O2 -> 16 CO2 + 16 H2O}$$

*Where are the oxygen atoms of the seven other molecules?* They are in the water. Sugar brings enough oxygen for all its hydrogen. In fat the hydrogen has to be served from the air as well, and it becomes water, which nobody counts as a gas here.

::: figure fig:nut-gases {fig=b2-01-gas-in-gas-out width=1}
Oxygen in and carbon dioxide out, counted for one molecule of glucose and for one of palmitic acid. For glucose the two rows are equally long. For palmitic acid the lower one is too short.
:::

::: definition def:nut-respiratory-quotient (Respiratory quotient) {lean="none: a definition of a word, with nothing to prove"}
The **respiratory quotient** RQ is the number of moles of carbon dioxide that are given off, divided by the number of moles of oxygen that are used in the same time:

$$ \mathrm{RQ} = \frac{n(\ce{CO2})}{n(\ce{O2})} . $$ {#eq:nut-rq}
:::

For glucose it is $6/6 = 1.00$. For palmitic acid it is $16/23 = 0.70$. For alanine, with its nitrogen going to urea, @fig:nut-urea gives $5/6 = 0.83$. For protein in food, books give about 0.8 [@wikipediarespiratoryquotient2026]. The heat of the fuels does not come into it at all. You only count molecules.

## Read the mixture {#sec:nut-mixture}

A living person burns a mixture nearly always. Suppose that it is only fat and sugar, and forget the protein for a moment. Let $x$ be the share of the *oxygen* that goes to sugar. The rest, $1-x$, goes to fat. Each mole of oxygen that goes to sugar gives 1.00 mol of carbon dioxide, and each one that goes to fat gives 0.70. So

$$ \mathrm{RQ} = \qty{1.00}{}\,x + \qty{0.70}{}\,(1-x) \qquad\text{and}\qquad x = \frac{\mathrm{RQ} - \qty{0.70}{}}{\qty{0.30}{}} . $$ {#eq:nut-share}

::: example ex:nut-mixture (Half and half)
The air shows an RQ of 0.85. What is burning?

$x = (0.85-0.70)/0.30 = 0.50$. Half of the oxygen goes to sugar, and half goes to fat.

*Half of the heat, too?* Nearly. The half with the sugar gives $0.50 \times 468 = 234$ kJ, and the half with the fat gives $0.50 \times 434 = 217$ kJ. So 52 percent of the heat comes from sugar. *And half of the mass?* Not at all. For each mole of oxygen it is 15 g of sugar and 5.6 g of fat. "Half" is a word that needs a question behind it: half of what?
:::

::: figure fig:nut-ratio-line {fig=b2-01-ratio-line width=1}
The share of the oxygen that goes to sugar, read from the ratio of the gases. It holds for a mixture of glucose and palmitic acid and for nothing else. Computed with @eq:nut-share.
:::

::: figure fig:nut-fuel-mixer {fig=b2-01-ratio-line interactive=fuel-mixer width=1}
Change the share of the oxygen that goes to sugar. Read the ratio of the gases, the heat for one mole of oxygen, and the masses of the two fuels.
:::

The straight line has a weak point, and you should know it. Protein sits in the middle. Somebody who burned nothing but protein would show about 0.8, and with @eq:nut-share you would read "one third sugar and two thirds fat". One number cannot tell three fuels apart. The people at the box knew this. They measured the nitrogen as well, computed how much protein had gone, and took its gases away from the sum. What was left then had two fuels.

There is a second weak point. The ratio is what the *air* says, and the air is not always up to date. The body has a store of dissolved carbon dioxide, and it can let some of it go or hold it back for some minutes. So a ratio from a short time says little.

## From the gas to the heat {#sec:nut-gas-and-heat}

Now the sum from @sec:nut-oxygen-counts pays off. Sugar gives 468 kJ for each mole of oxygen, palmitic acid 434, and most other foods are between them or near them. If you know nothing about the food and take 460, you are wrong by 7 percent at most for all the fuels of this chapter.

So there are two ways to learn the heat of a living being. One can build a room that catches all of the heat. Or one can measure the oxygen, multiply by 460 kJ, and go home. The first way is called *direct*, and the second one *indirect calorimetry*. Today nearly everybody does it in the second way. Somebody had to compare it with the first one before anybody could trust it, and for this one needs a box that does both.

*Why did we choose 460, if fat and sugar have a mean of 451?* The two differ by 2 percent, and none of the results of this chapter would change by more than that. With an RQ one can do better: at 0.85, take 451. A number that is right to a few percent and needs no knowledge of the food is worth having.

::: check chk:nut-ratio
@fig:nut-check-ratio shows the gases of three invented mixtures, all with glucose and palmitic acid only.

1. Which of the three burns only one fuel, and which fuel is it?
2. How large is the share of the oxygen that goes to sugar in the other two?
3. Which of the three gives the least heat for one mole of oxygen?
:::

::: figure fig:nut-check-ratio {fig=b2-01-check-ratio width=0.9}
For @chk:nut-ratio. Oxygen used and carbon dioxide given off by three mixtures.
:::
