---
title: Too Many Times
---

A pair that takes a proton can also take a carbon atom. You know this from O1: ammonia comes from behind to a carbon atom with a bromine atom on it, and the bromine atom leaves with its pair (@def:sub-sn2). The product has a new C−N bond. So this should be the way to make an amine.

It is a bad way, and it is worth your time to see why.

## The product is hungry too {#sec:amn-again}

Follow @fig:amn-again from the left. Ammonia meets 1-bromobutane. After the first step there is an ion, $\ce{C4H9NH3+}$. Another molecule of ammonia takes a proton from it, and there it is, butan-1-amine.

::: figure fig:amn-again {fig=o2-12-ammonia-again-and-again width=1}
Four times the same step. Each product has a pair again, as soon as it has given a proton away, and so it can do what ammonia did. The fourth product has no pair and no proton to give. There it stops.
:::

But what is this product? It is a nitrogen atom with a free pair. And its partner has 10.66, where that of ammonia has 9.25. It is a *better* base than the ammonia from which it came, and it goes to the carbon atom at least about as readily. Nothing tells the haloalkane to take only ammonia. So the product does it again and becomes a secondary amine. And that one does it again.

Only the fourth product stops. It has four carbon neighbours, a plus charge and no pair.

Compare it with an alcohol or a ketone from the chapters before. There the product was duller than what you started with, and the reaction came to rest by itself. Here the product is as keen as its parent. That is the rule behind it: *a reaction stops by itself only if its product is less ready for it than its starting material*.

## How much of each? {#sec:amn-four-shares}

We can compute what such a mixture looks like, if we are ready to make one large simplification. Let all four steps go equally fast. This is not true for real amines. But it is fair, because it favours nobody, and it shows what plain chance does.

::: figure fig:amn-mixture {fig=o2-12-mixture-of-four width=1 interactive=stepwise-shares}
The nitrogen atoms after one mole of 1-bromobutane for each mole of ammonia, if all steps are equally fast. More than a third of the ammonia has not reacted, and more than a quarter of the nitrogen carries two chains or more. The constants are chosen by us and not measured.
:::

::: example ex:amn-four-shares (One for each, and nobody is happy)
*There is one molecule of haloalkane for each molecule of ammonia, and all the steps are equally fast. How is the nitrogen shared out at the end?*

*Think of rain.* Drops fall on many stones, one drop for each stone on average. Some stones stay dry, some get one drop, some get two or three. With equal constants the butyl groups fall on the nitrogen atoms in just this way. For an average of $\tau$ drops the shares are
$$ \mathrm{e}^{-\tau}, \quad \tau\,\mathrm{e}^{-\tau}, \quad \frac{\tau^2}{2}\,\mathrm{e}^{-\tau}, \quad \frac{\tau^3}{6}\,\mathrm{e}^{-\tau}, $$
and the rest has four, because a nitrogen atom takes no fifth group.

*The numbers.* The rain is a little stronger than one drop for each stone, $\tau = 1.004$, because the drops on a full stone are not taken. So 36.6 % of the ammonia is left. 36.8 % is butan-1-amine, 18.5 % has two chains, 6.2 % three, and 1.9 % four.

*Check.* Count the chains: $36.8 + 2 \times 18.5 + 3 \times 6.2 + 4 \times 1.9 = 100.0$. For 100 nitrogen atoms there were 100 molecules of haloalkane, and all are used.
:::

So only a bit more than a third of the haloalkane sits where you wanted it. The rest is in molecules that you have to get rid of, and they are much like the one that you want to keep.

Can you force it? If there is a great crowd of ammonia, a molecule of haloalkane meets ammonia nearly each time. With ten molecules of ammonia for each haloalkane, 90 % of the haloalkane ends in butan-1-amine in this model, and with fifty 98 %. Then the mixture is better, and nearly all the ammonia is waste. Move the slider in @fig:amn-mixture and watch how slowly the second product goes away.

The model has two faults that you should know. The steps are not equally fast. If the two middle ones are twice as fast as the others, less stops at the first product: 24.8 % and not 36.8 %. And the model does not count the protons. In a real mixture a part of each amine carries one, and then it has no pair to give.

::: pitfall
Do not try this reaction. Ammonia as a gas burns the eyes and the lungs, haloalkanes harm you when you breathe them, and the mixture at the end is worse than both, because nobody can say what is in it. The numbers of this section come from a sheet of paper, and there they should stay.
:::

## How a cell gets only one {#sec:amn-cell}

Your body makes amines all day, and it does not make a mixture. How?

It does not use a haloalkane. It takes a molecule with C=O. In Chapter 3 you have seen how nitrogen comes in there: ammonia goes to the C=O, water leaves, and a C=N is there. Then a molecule that carries hydride gives it to the carbon atom. From the C=O has come a carbon atom with one hydrogen atom and one nitrogen atom on it. In your cells one of the building blocks of proteins, glutamate, is made in this way [@wikipediaglutamatedehydrogenase2026].

::: figure fig:amn-cell-way {fig=o2-12-cell-uses-a-carbonyl width=1}
Two ways to a C−N bond. Above, the haloalkane: the product can go on. Below, the way of the cell through C=N: after the hydride there is no C=O left in the molecule, and an enzyme holds only one partner at a time.
:::

Why does it stop at one? Two reasons stand in @fig:amn-cell-way. The product is an amine, and it could go to a second C=O. But an enzyme has a pocket with a shape. It takes in one ammonia and one molecule with C=O, and it lets one product out. And the last step goes downhill, so nothing runs back.

Many enzymes do not even use ammonia. They take the nitrogen atom from an amine that is there already and hand it to a C=O, over a C=N each time, with a helper molecule called pyridoxal phosphate [@wikipediatransaminase2026]. The cell passes nitrogen from hand to hand and seldom lets it go free.

::: check chk:amn-how-many
Use @fig:amn-check-many for questions 1 and 2. In each row there is a nitrogen partner and a haloalkane with a chain of four carbon atoms.

1. How many different products with a new C−N bond can there be in each row?
2. In which row does the reaction stop by itself after one step, and why?
3. In the model with one haloalkane for each ammonia, which share of the nitrogen has *no* new bond? Compute it with the picture of the rain, and say why it is not zero.
4. Imagine a nitrogen partner whose product is a much *poorer* partner than itself. What would the mixture look like at the end? Which sentence of this section says so?
:::

::: figure fig:amn-check-many {fig=o2-12-check-how-many-products width=1}
For questions 1 and 2. Three partners with nitrogen, and the same haloalkane each time.
:::
