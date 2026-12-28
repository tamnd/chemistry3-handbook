---
title: Too Much Oxygen
---

Lick a spoon with sugar. More than half of what melts on your tongue is oxygen. A chemist who makes a plastic bag from it has to throw nearly all of this oxygen away. And oxygen does not leave by itself. It takes something along.

## What sugar has and oil has not {#sec:cgr-too-much}

::: figure fig:cgr-map-of-oxygen {fig=t3-07-oxygen-in-and-out width=1}
Hydrogen and oxygen for each atom of carbon. Sugar stands far to the right, and oil and polyethylene stand at the left edge. The way from the right to the left has to throw oxygen out.
:::

Oil is carbon with hydrogen and hardly any oxygen. Sugar, C₆H₁₂O₆, has one oxygen for each carbon. So the chemistry of oil often puts oxygen *in*, and the chemistry of sugar has to get it *out*. There are two doors.

- *With hydrogen*, as water. Then the hydrogen is lost.
- *With carbon*, as carbon dioxide. Then the carbon is lost.

Yeast takes the second door when it turns sugar to ethanol:
$$ \mathrm{C_6H_{12}O_6 \rightarrow 2\,C_2H_6O + 2\,CO_2}. $$ {#eq:cgr-to-ethanol}
From ethanol to ethene the first door is used, $\mathrm{C_2H_6O \rightarrow C_2H_4 + H_2O}$. Add the two lines, and you have the whole way from sugar to the monomer of polyethylene:
$$ \mathrm{C_6H_{12}O_6 \rightarrow 2\,C_2H_4 + 2\,CO_2 + 2\,H_2O}. $$ {#eq:cgr-to-ethene}
All six atoms of oxygen are on the right side in things that nobody wanted.

::: theorem thm:cgr-best-mass-yield (The best yield by mass) {lean="none: two lines of arithmetic with a balanced equation"}
Let $n_\mathrm{S}$ moles of a raw material S give $n_\mathrm{P}$ moles of a product P in a balanced equation. Then one kilogram of S can give at most
$$ w = \frac{n_\mathrm{P} M_\mathrm{P}}{n_\mathrm{S} M_\mathrm{S}} $$ {#eq:cgr-best-yield}
kilograms of P. The rest leaves, however good the plant is. If S is the only reagent, $w$ is the atom economy.
:::

::: proof
One kilogram of S is $1/M_\mathrm{S}$ moles. The equation gives $n_\mathrm{P}/n_\mathrm{S}$ moles of P for each mole of S, and not more, or its two sides would not have the same atoms. So at most $n_\mathrm{P}/(n_\mathrm{S} M_\mathrm{S})$ moles of P can come out, with the mass $w$. If S stands on the left side with no other formula, then $n_\mathrm{S} M_\mathrm{S}$ is the mass of all reagents. This is the formula of the atom economy (@eq:cta-atom-economy).
:::

It is an old friend in new clothes. In Chapter 3 the atom economy told how much of a *bottle of reagents* becomes product. Here it tells how much of a *harvest* does.

::: example ex:cgr-sugar-to-ethene (From a kilogram of sugar)
Glucose has the molar mass 180.16 g/mol. How much ethanol, ethene and polylactide can one kilogram give?

A guess first. The plastic of a bag is so light. Perhaps a half?

*Ethanol*, by @eq:cgr-to-ethanol: $2 \times 46.07/180.16 = 0.511$.

*Ethene*, by @eq:cgr-to-ethene: $2 \times 28.05/180.16 = 0.311$.

*Polylactide.* Some microbes make two molecules of lactic acid, C₃H₆O₃, from one glucose, and nothing leaves. When the acids join to a chain, each loses one molecule of water. The unit of the chain is C₃H₄O₂ with 72.06 g/mol: $2 \times 72.06/180.16 = 0.800$.

*From table sugar.* Cane does not hold glucose but sucrose, C₁₂H₂₂O₁₁. It takes up one molecule of water and gives two sugars of six carbon atoms. So one sucrose gives four ethene:
$$ w = \frac{4 \times 28.05}{342.3} = 0.328. $$
One tonne of ethene needs at least $1/0.328 = 3.05$ t of sugar.

*Look back.* Two tonnes of each three leave as carbon dioxide and water. The gas alone is nearly half of the glucose, 48.9 percent. No engineer can change this. They can only choose another product.
:::

::: figure fig:cgr-where-mass-goes {fig=t3-07-cgr-where-the-mass-goes width=1 interactive=cgr-where-the-mass-goes}
One kilogram of glucose on its way to four products. In the book you see the end of each way. On the screen you choose the product and go step by step.
:::

## Keep the oxygen {#sec:cgr-keep-oxygen}

::: figure fig:cgr-keep {fig=t3-07-keep-the-oxygen width=1}
Two chains from the same sugar. Polylactide has kept four of the six atoms of oxygen. Polyethylene has thrown out all six, and two of the six atoms of carbon with them.
:::

Now you see an idea that has come up again and again in the last years. If sugar has oxygen in it, make something that has oxygen in it too: an ester, an acid, a glycol. Then you do not pay for the way to the left edge of the map. Polyethylene is made from oil with little loss, because oil is already at the left edge. From sugar it is the longest way of all.

This is no law about what is good. A kilogram of one plastic does not do the work of a kilogram of another. If a bottle of polylactide must be thicker, the gain is smaller. But the map tells you at once which wishes are dear.

## Molecules in the middle {#sec:cgr-platforms}

A refinery makes a few simple molecules from oil: ethene, propene, benzene. Nearly all plastics begin at one of them. Could a plant that starts from sugar work in the same way?

::: definition def:cgr-platform-molecule (Platform molecule) {lean="none: a definition, with nothing to prove"}
A **platform molecule** is a small molecule that can be made from a biomass feedstock in few steps and in large amounts, and from which many other products can be made.
:::

::: figure fig:cgr-platforms {fig=t3-07-platforms width=1}
One molecule in the middle and products around it. Ethanol leads to the old world of ethene. Lactic acid leads to things that have kept their oxygen.
:::

In 2004 the energy department of the United States made a list of twelve such molecules [@wikipedialevulinic2026]. Most of them have acid or alcohol groups at both ends, and all have kept a part of their oxygen. A list is only a list. A molecule becomes a platform when somebody builds a large plant for it. For ethanol this happened, and since 2010 polyethylene from cane is made on a large scale [@siracusa2020].

::: figure fig:cgr-check-yield {fig=t3-07-check-best-yield width=1}
Three products that one could make from glucose, with their formulas. Only carbon dioxide and water leave.
:::

::: check chk:cgr-yield (Check yourself)
1. Order the three products of @fig:cgr-check-yield by the best yield from one kilogram of glucose. The numbers of molecules stand in the figure.
2. In which of the three is no atom of carbon lost?
3. A plant reaches 90 percent of the best yield for ethene. How much glucose does it take for one tonne?
4. "Our process turns 60 percent of the sugar into ethanol." What do you answer?
:::
