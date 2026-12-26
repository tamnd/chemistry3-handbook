---
title: More than it can hold
---

A jar of warm sugar syrup is left on a shelf. It cools, and nothing happens. The next day it is still as clear as glass. Then a single crystal of sugar falls in. It does not dissolve. It grows, and after some days the jar is full of crystals.

All that sugar was in the clear syrup from the first hour. What kept it there, and what did one crystal change?

## What water can hold {#sec:cry-curve}

Stir sugar into water, and at some point it stops dissolving. The rest lies on the ground, however long you stir. If you warm the water, more goes in. So the limit is a number, and the number belongs to a temperature.

::: definition def:cry-solubility (Solubility and its curve) {lean="none: a definition, with nothing to prove"}
The [solubility]{.idx} of a solid is the mass of it that 100 g of water hold at most, after solution and solid have stood together until nothing changes any more. The solution is then [saturated]{.idx key="saturated solution"}. The solubility drawn against the temperature is the **solubility curve**.
:::

@fig:cry-solubility-five has the curves of five solids. Sugar needs an axis of its own, since hot water takes almost five times its own mass of it. Two of the others are weak acids that hardly dissolve in the cold. And table salt does something odd, or rather it does nothing: its line is nearly flat.

::: figure fig:cry-solubility-five {fig=f2-07-solubility-five width=1}
Five solids in 100 g of water [@seidell1919]. For Epsom salt the curve counts only the $\ce{MgSO4}$ and not the water of the crystal. Its line has corners, because the table has few rows and the solid at the bottom changes: it has seven waters in the cold, six above 48 °C and one above 68 °C. Look at the two scales: the curve of sugar stands far above the others.
:::

These numbers are old. Atherton Seidell printed them in 1919, and the measurements are older still: the sugar is from 1892, the benzoic acid from 1878. Do they still hold? For sugar, salt, Epsom salt and benzoic acid, the newer values that we found at 20 or 25 °C lie within 2 percent of the old ones. For salicylic acid the old value is about a tenth higher [@pubchemsolubility2026]. So trust the shapes, and do not trust a third digit.

## What has to come out {#sec:cry-must}

Now cool a solution that is full. The water can hold less than before, and the difference has nowhere to stay.

::: law law:cry-stays-in-solution (What stays in solution) {lean="none: a balance of mass with a measured number, the subtraction is all there is" evidence=lab:cry-sugar-and-epsom}
A solution has the mass $m$ of a solid in the mass $m_\text{w}$ of water. At the end it is cold, and there 100 g of water hold the mass $m_\text{s}$. If no water is lost and the crystals take none with them, the mass that comes out is at best
$$ m_\text{out} = m - m_\text{s} \times \frac{m_\text{w}}{\qty{100}{g}}. $$
If this is less than zero, nothing comes out.
:::

The hot end of the curve is not in the formula. It only says whether all of the solid was dissolved at the start. The cold end decides what you lose.

::: example ex:cry-sugar-and-salt (The two glasses of the Predict)
Both glasses have 100 g of water, and both are full at 50 °C. How much comes out at 20 °C?

Sugar: 260.4 g were dissolved, and 203.9 g can stay. So 56.5 g come out, which is 22 percent of the sugar.

Salt: 36.67 g were dissolved, and 35.82 g can stay. So 0.85 g come out, 2 percent of the salt.
:::

If you guessed "about the same", you are in good company, because both dissolve so well. But how *well* a solid dissolves is the height of its curve, and what you get back is a difference of heights. @fig:cry-two-drops puts the two side by side. Nobody gets salt by cooling. You take the water away.

::: figure fig:cry-two-drops {fig=f2-07-two-drops-of-the-curve width=1}
From 50 to 20 °C. The dark part of each bar is what the cold water still holds, and the light part has to come out. For salt it is as thin as the line at the end of the bar. The percent are the share of the solid that you get back.
:::

A smaller glass has the same shares. Take 100 g of sugar in 40 g of water at 50 °C, where 104 g would dissolve. At 20 °C the water holds $203.9 \times 0.40 = \qty{81.6}{g}$, and 18.4 g come out. Now play with @fig:cry-cool-the-sugar, and add only 10 g of water. At 20 °C no crystal comes at all.

::: figure fig:cry-cool-the-sugar {fig=f2-07-cool-the-sugar width=1 interactive=cool-the-sugar}
100 g of sugar in 40 g of water at three temperatures. The dark part is dissolved, and the light part is crystals.
:::

The law has a condition that is easy to miss: the crystals take no water with them. Epsom salt does. For each unit of $\ce{MgSO4}$, seven molecules of water go into the crystal, $\ce{MgSO4.7H2O}$, and the solution shrinks while the crystals grow.

::: example ex:cry-epsom (Crystals that take the water along)
100 g of Epsom salt are dissolved in 50 g of water at 50 °C. How much comes out at 20 °C, where 100 g of the full solution hold 26.2 g of $\ce{MgSO4}$?

Of the mass of Epsom salt, 48.8 percent are $\ce{MgSO4}$. So there are 48.8 g of it in 150 g of solution. Let $x$ be the mass of the crystals in grams. What is left is $150 - x$ grams of solution, and it has $48.8 - 0.488x$ grams of $\ce{MgSO4}$:
$$ \qty{48.8}{} - \qty{0.488}{}x = \qty{0.262}{}\,(150 - x), \qquad x = \frac{\qty{48.8}{} - \qty{39.3}{}}{\qty{0.488}{} - \qty{0.262}{}} = 42. $$
About 42 g come out. The number is less sharp than the solubility in it: if the water holds 1.5 percent more, 3 percent less comes out.
:::

The crystals of the example hold 21 g of water, almost half of what was poured in.

## What can wait {#sec:cry-wait}

The curve says what has to come out. It does not say when. The syrup on the shelf had cooled below its limit, and it stayed clear.

::: definition def:cry-supersaturated (Supersaturation) {lean="none: a definition, with nothing to prove"}
A clear solution that has more of a solid dissolved than its solubility allows is in **supersaturation**. It can wait for a long time, but it is not at rest: as soon as crystals of the solid are there, they grow until the solution is back on the curve.
:::

@fig:cry-clear-and-over-full shows the way of our syrup in the plot. It goes to the left at the same height, because nothing leaves the water. At 46 °C it crosses the curve and nobody sees anything. At 20 °C there are 250 g of sugar for each 100 g of water, and the limit is 204 g. Then the crystal falls in, and the way goes straight down.

::: figure fig:cry-clear-and-over-full {fig=f2-07-clear-and-over-full width=0.9}
The syrup with 100 g of sugar in 40 g of water. It cools from right to left and crosses the curve without a sign. The drop at 20 °C begins with a crystal, and it takes days.
:::

Why does the first crystal not make itself? Because it has to begin small, and small is a bad size for a crystal. Molecules leave it and arrive on it all the time. One that sits inside is held from all sides, and one at the surface is held only from some and leaves more easily. Now count. In a cube of 3 by 3 by 3 molecules, 26 of the 27 sit at the surface. In a cube with 100 on each edge, it is 6 percent. The tiny crystal falls apart faster than it grows, and the large one is safe. Between the two lies a size that must be reached by luck.

A crystal from outside skips the luck. It is a **seed crystal**, and in @fig:cry-seed-in-the-syrup the molecules find a wall of their own kind, with the places ready.

::: figure fig:cry-seed-in-the-syrup {fig=f2-07-seed-in-the-syrup width=1}
Sugar molecules drawn as six-sided tiles, with the water left out. (a) Without a seed they meet and part again. (b) At a seed they find places that hold them on several sides.
:::

A grain of dust or a scratch in the glass can help in the same way, by holding the first molecules together. So of two jars from the same pot, one can be full of crystals on Monday while the other is clear for a month.

Two things follow. A clear liquid says nothing about the amount in it. And if no crystals come, that does not mean that you have lost your solid: it may only be waiting. @fig:cry-three-views puts the whole story into three pictures.

::: figure fig:cry-three-views {fig=f2-07-three-views-crystal width=1}
A crystal of sugar in its syrup. Molecules arrive and leave at the same time. Above the limit more arrive, and at the limit both are equal.
:::

::: check chk:cry-curve
1. You have 100 g of water at 60 °C that is full of sugar. How much comes out at 20 °C? The solubilities are 287.3 g and 203.9 g.
2. You have 30 g of salt in 100 g of water at 50 °C, and you cool to 20 °C. What does the law give, and what do you see?
3. A friend says: "Salt dissolves well, so I will get much back when I cool it." What does the friend mix up?
4. A syrup is clear at 20 °C and stays clear when a crystal of sugar is put in. The crystal gets smaller. What do you know now?
5. Two jars come from the same syrup. In one the crystals are there after a day, in the other after three weeks. In the end, in which of them is more solid?
:::
