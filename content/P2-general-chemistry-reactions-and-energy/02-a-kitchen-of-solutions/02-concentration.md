---
title: Concentration
---

Two pots of soup got one spoon of salt each. The small one tastes salty, and the big one tastes flat. Your tongue does not find out how much salt you used. It meets one sip at a time, and what counts is the salt in the sip.

A reaction in a glass is like the tongue. Two molecules can react when they meet, and how often they meet depends on how closely they are packed. So we want a number that says how crowded a liquid is, whether you have a drop of it or a bucket.

## Grams or molecules? {#sec:sol-grams-or-molecules}

One such number is on many bottles. "3 percent hydrogen peroxide" from the pharmacy means about 30 g in each litre. It is good for buying, and it hides something. Put 1.0 g of vitamin C in one glass and 1.0 g of sugar in another, and fill both to 100 mL. The grams are equal. The molecules are not, because a sugar molecule is almost twice as heavy. The first glass holds almost twice as many, as @fig:sol-equal-grams shows.

::: figure fig:sol-equal-grams {fig=p2-02-equal-grams width=1}
Equal grams, unequal numbers. Each sign stands for a quarter of a millimole. The disc and the pair of rings are signs, and not the shapes of the molecules.
:::

Reactions go molecule by molecule. In Chapter 6 one molecule of vitamin C takes one molecule of iodine out of the water, whatever the two weigh. So we count molecules, in moles, and divide by the volume.

::: definition def:sol-concentration (Concentration) {lean="none: a definition, with nothing to prove"}
A volume $V$ of a solution has the amount $n$ of a solute in it. The **amount concentration** of the solute is
$$ c = \frac{n}{V}. $$ {#eq:sol-concentration}
Its usual unit is \unit{mol/L}. We say "concentration" for short. The concentration of a substance or an ion can also be written with square brackets, as $[\ce{Na+}]$.
:::

@fig:sol-count-in-a-box shows what the number is for. The two boxes have the same amount, but a net of a fixed size catches twice as many molecules in the left one. The net is your sip, your drop or your syringe.

::: figure fig:sol-count-in-a-box {fig=p2-02-count-in-a-box width=1}
The same twelve molecules in one litre and in two. The dashed net has the same size in both boxes. It holds six molecules at the left and three at the right, so the concentration at the right is one half.
:::

How crowded is one mole in a litre? A litre is $10^{24}$ cubic nanometres, so \qty{1}{mol/L} means 0.60 particles in each cubic nanometre. A water molecule is about 0.3 nm wide. A solution of \qty{0.001}{mol/L} has one particle in a cube with a side of 12 nm, some 40 water molecules long. You can feel from this why weak solutions react slowly.

The solutions of this chapter lie far apart on this scale, and @fig:sol-concentration-ruler has some of them. Water itself is at the right end: a litre of it holds 55 mol of water molecules. The dye of the opening ends at the left, 14 powers of ten below.

::: figure fig:sol-concentration-ruler {fig=p2-02-concentration-ruler width=1}
Some concentrations of the chapter. Each step on the axis is a factor of 1000. The points stand at different heights only to make room for the words.
:::

## Read the bottle {#sec:sol-read-the-bottle}

@eq:sol-concentration is used in three directions. Know two of $n$, $V$ and $c$, and you have the third.

::: example ex:sol-peroxide (From percent to moles)
The bottle says 3 percent hydrogen peroxide, $\ce{H2O2}$, which we read as 30 g in a litre. With $M = \qty{34.01}{g/mol}$,
$$ c = \frac{\qty{30}{g/L}}{\qty{34.01}{g/mol}} = \qty{0.88}{mol/L}. $$
A teaspoon, 5.0 mL, then has $n = cV = \qty{0.88}{mol/L} \times \qty{0.0050}{L} = \qty{0.0044}{mol}$. The label gives one digit, so do not trust the second one here.
:::

Read the formula as carefully as the number. In \qty{0.10}{mol/L} of $\ce{CaCl2}$ no particle of $\ce{CaCl2}$ swims about. The solution has $[\ce{Ca^2+}] = \qty{0.10}{mol/L}$ and $[\ce{Cl-}] = \qty{0.20}{mol/L}$. The label counts formula units that went in, and the brackets count what is there.

## Do not add a litre {#sec:sol-do-not-add-a-litre}

You want a litre of sugar water with \qty{1.00}{mol/L}. One mole of sugar is 342 g. So you take 342 g of sugar and pour a litre of water on it. Is that right?

Try it small. Weigh 100 g of water and 100 g of sugar, stir until it is clear, and pour it into a measuring jug. A table of the sugar trade says that you will read about 162 mL [@cra2018, p. 166]. The sugar vanished from sight, but its molecules still need their place.

The same table gives 1.21 L for the mole of sugar in a litre of water. Your mole is spread over more than a litre, and the concentration is only 0.83 mol/L. As @fig:sol-why-not-add-a-litre shows, the definition divides by the volume of the solution, and not by the volume of the water that you used.

::: figure fig:sol-why-not-add-a-litre {fig=p2-02-why-not-add-a-litre width=1}
The same 342 g of sugar, two ways. (a) A litre of water is poured on it. (b) Water is added until the solution is a litre. Only (b) is 1.00 mol/L.
:::

So the order of the work is: dissolve first, and fill up last. A laboratory has a flask for this, with a long thin neck and one ring on it. When the liquid stands at the ring, a good flask of 100 mL is wrong by at most 0.08 mL [@grima2003, Table 1]. @fig:sol-volumetric-steps goes through the four steps with Epsom salt.

::: figure fig:sol-volumetric-steps {fig=p2-02-volumetric-steps width=1}
A solution of known concentration in four steps. The third step brings the last of the salt over. The thin neck makes the fourth step exact, because a drop too much changes the level there by something you can see.
:::

::: example ex:sol-epsom (Epsom salt has water in it)
How much Epsom salt makes $V = \qty{0.100}{L}$ with $c = \qty{0.250}{mol/L}$? The amount is $n = cV = \qty{0.0250}{mol}$.

The formula on the packet is $\ce{MgSO4*7H2O}$. Seven water molecules sit in the crystal for each $\ce{Mg^2+}$, and you weigh them too. The molar mass with this water is \qty{246.47}{g/mol}, so
$$ m = nM = \qty{0.0250}{mol} \times \qty{246.47}{g/mol} = \qty{6.16}{g}. $$
Take \qty{120.36}{g/mol}, the value without the water, and you weigh 3.01 g. Your solution then has less than half the magnesium that the label claims.
:::

## Within three percent {#sec:sol-within-three-percent}

No volumetric flask at home? You can still be good to three percent. Look at each tool and ask what share it can be wrong.

A kitchen scale that shows whole grams can be off by half a gram. That is 8 percent of 6.16 g, and no flask repairs it. Make ten times as much: half a gram is then 0.8 percent of 61.6 g. A pocket scale with steps of 0.01 g is good for the small batch.

The lines on a kitchen jug are thick and the jug is wide, so the volume is often the weaker step. Weigh there too. An empty bottle on the scale, filled with water at room temperature until the scale shows 500 g more, holds 501 mL. Mark the level with tape, and you have made your own flask.

Two small effects remain. Water takes 0.2 percent more room at 25 °C than at 15 °C, so a concentration in mol/L changes a little with the weather. And a powder that stood in damp air has taken up water that you weigh as salt. Both are below your three percent. In a precise laboratory they are not.

::: check chk:concentration
1. You pour half of a solution down the sink. What happens to the amount of solute in the glass, and what happens to its concentration?
2. One packet of 1.0 g of glucose ($M = \qty{180}{g/mol}$) and one packet of 1.0 g of vitamin C ($M = \qty{176}{g/mol}$) each go into a litre. Which solution has more molecules in a drop?
3. What are $[\ce{Na+}]$ and $[\ce{SO4^2-}]$ in \qty{0.050}{mol/L} of $\ce{Na2SO4}$?
4. A friend dissolved 58.44 g of salt in exactly 1 L of water and wrote "1.000 mol/L" on the bottle. Is the true number larger or smaller?
5. A vitamin C tablet has 1,000 mg in it. You make 100 mL of solution with it. Find $c$. The molar mass is 176.12 g/mol.
:::
