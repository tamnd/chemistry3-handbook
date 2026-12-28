---
title: Wash a gas
---

Hold the bottle upside down in your mind. Gas that leaves a drink goes up into the air. Gas that is washed leaves the air and goes down with the water. Both are one and the same thing, with the arrow turned round.

## Into the water, out of the water {#sec:abx-in-and-out}

What decides the direction? You know it from the two films of Chapter 4. The gas and the water each have their amount of carbon dioxide. If the water has *less* than it would have at rest with this gas, molecules go in. If it has *more*, they go out.

::: figure fig:abx-bottle-backwards {fig=t2-10-bottle-backwards width=1}
On the left, an open drink. It has much more gas than the air above it asks for, so the gas goes out. On the right, clean water under a rich gas. The gas goes in.
:::

The bottle was filled under pressure, with gas that was nearly pure. In the room there is 0.04 percent of carbon dioxide in the air. The drink holds far more than agrees with that, so it loses gas (@fig:abx-bottle-backwards). In the tower the gas is rich and the water is clean. So the water gains.

::: definition def:abx-absorption (Absorption and stripping) {lean="none: a definition"}
In an **absorption of a gas** a liquid takes a substance out of a gas, because it has less of it than it would have at rest with this gas. The liquid is the *solvent*, or the wash. If the liquid has more than that, the gas takes the substance out of the liquid. This is called [stripping]{.idx}.
:::

The word has a twin with a *d*. In *adsorption* the molecules stay on the surface of a solid, and Chapter 12 uses it. Here they go inside, among the molecules of the liquid.

A wash does not destroy anything. What the gas loses, the water has. Keep this sentence, since Section 10.5 pays for it.

## One rule for the agreement {#sec:abx-agreement}

We need one number for "at rest with each other". Let $y$ be the share of the substance in the gas and $x$ its share in the liquid, both counted in molecules. When there is little of it, Henry's law holds, and the two shares go together:
$$ y^* = K\,x . $$ {#eq:abx-equilibrium}
Read $y^*$ as "the share that a gas would have, at rest with this liquid". It is a *law with a limit*: it holds for thin mixtures at one temperature and one pressure.

The number $K$ says how badly the liquid holds the substance. A small $K$ is a firm grip. With $K$ = 1.2 a gas at rest has a little more than the water, share against share. This is our round number for the wash of this chapter, and it is close to ammonia over warm water. For carbon dioxide over water at 25 °C and 1 bar $K$ is about 1600. Water is a poor wash for it.

Two things make $K$ smaller, and both are for sale. One is *cold*. Most gases dissolve better in cold water, and @lab:abx-which-gas has a table for ten of them. The other is *pressure*. At ten times the pressure the gas has ten times as many molecules in a cubic metre. The same share $y$ then presses ten times as hard, and $K$ falls to a tenth.

## The balance round the top {#sec:abx-balance}

Draw a closed line round the upper end of the tower, as in @sec:eqs-line. Four streams cross it: clean gas out at the top, clean water in at the top, gas in from below, and water out below. Call the flows $\dot n_\mathrm{G}$ for the gas and $\dot n_\mathrm{L}$ for the liquid, in moles per second. If only little is washed out, both flows stay the same all the way.

What comes in must go out:
$$ y = y_\mathrm{out} + \frac{\dot n_\mathrm{L}}{\dot n_\mathrm{G}}\,(x - x_\mathrm{in}) . $$ {#eq:abx-line}

This is an operating line. It is a balance, so it is true in every tower, with trays or with rings. It links the gas and the liquid *that pass each other at one height*. Its slope is the flow of the liquid divided by the flow of the gas. It begins at the top of the tower, at the point $(x_\mathrm{in}, y_\mathrm{out})$, where both streams are cleanest.

::: figure fig:abx-line-above-the-curve {fig=t2-10-line-above-the-curve width=1}
Three towers and three pictures. In a distillation the line lies below the curve, and the vapour gains. In an absorption it lies above the curve, and the gas loses. In a stripping it lies below again.
:::

Now compare the line with the curve $y^* = Kx$ (@fig:abx-line-above-the-curve). In a wash the line lies *above* it. At each height the gas has more than it would have at rest with the liquid beside it. So the substance goes from the gas into the liquid, everywhere in the tower. The distance from the line down to the curve, $y - y^*$, is what drives it. When you strip, the line lies below, and the arrow turns round.

*Above the curve, into the liquid. Below the curve, out of it.* You can read the direction from the picture before you compute anything.

::: example ex:abx-first-line (A line from four numbers)
A gas has $y_\mathrm{in}$ = 2 percent of a substance, and it must leave with $y_\mathrm{out}$ = 0.1 percent. The water comes in clean. For each mole of gas you use 1.71 mol of water. What leaves with the water?

*The balance of the whole tower.* The gas loses $0.020 - 0.001 = 0.019$ mol for each mole of gas. This goes into 1.71 mol of water:
$$ x_\mathrm{out} = \frac{\qty{0.019}{}}{\qty{1.71}{}} = \qty{0.0111}{} . $$

*The line.* It goes from (0, 0.1) at the top to (1.11, 2) at the bottom, in percent.

*Which way?* With $K$ = 1.2 the water at the bottom agrees with a gas of $1.2\times1.11 = 1.33$ percent. The gas there has 2 percent. This is more, so the substance goes into the water, as it should.

*Look back.* Nobody asked how high the tower is or what is in it. The balance does not know.
:::

## When there is much of it {#sec:abx-ratios}

The gas of the farm loses 39 of its 100 molecules on the way. So $\dot n_\mathrm{G}$ is not the same at the top and at the bottom, and the line of @eq:abx-line bends. There is a trick that makes it straight again. Do not count per mole of *gas*. Count per mole of what stays in the gas, here the methane:
$$ Y = \frac{y}{1-y} , \qquad X = \frac{x}{1-x} . $$ {#eq:abx-ratios}
Such numbers are called [mole ratios]{.idx}. With 40 percent, 40 molecules of carbon dioxide come with 60 of methane, and $Y$ = 0.667. With 2 percent $Y$ is 0.0204. The flow of methane and the flow of water do not change on the way. So in $X$ and $Y$ the balance is a straight line (@fig:abx-in-ratios-it-is-straight).

::: figure fig:abx-in-ratios-it-is-straight {fig=t2-10-in-ratios-it-is-straight width=1}
The same tower twice, with 40 percent going in and 2 percent coming out. In shares the balance is bent. In ratios it is straight, and the curve of the agreement bends instead. Computed.
:::

For thin mixtures the two ways agree. At 2 percent $y$ and $Y$ differ by two parts in a hundred. So use shares below a few percent and ratios above.

::: figure fig:abx-check-direction {fig=t2-10-check-direction width=1}
For the first check question. Four points in one tower, and the curve of the agreement. The numbers are invented.
:::

::: check chk:wash-a-gas
1. In @fig:abx-check-direction, at which of the four points does the liquid take up the substance, and at which does it give off? What happens at the point on the curve?
2. A gas with 3 percent goes in and 0.3 percent comes out. There are 1.35 mol of clean liquid for each mole of gas. What is $x_\mathrm{out}$?
3. You double the pressure in a tower, and all else stays the same. What happens to the curve, and what to the distance from the line to the curve?
4. A gas has 25 percent of a substance. How large is $Y$?
:::
