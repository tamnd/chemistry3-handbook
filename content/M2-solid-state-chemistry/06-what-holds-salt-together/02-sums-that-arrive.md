---
title: Sums That Arrive
---

## The order is a part of the sum {#sec:hld-order}

With three numbers the order of a sum does not matter. With endless rows of numbers it can. Take the row

$$ 1 - \tfrac12 + \tfrac13 - \tfrac14 + \tfrac15 - \cdots $$

and add it from left to right. It settles at 0.693. Now use the same numbers, each of them once, but in another order: after each plus, take two of the minus terms. This sum settles at 0.347. That is one half of the first.

::: figure fig:hld-order {fig=m2-06-order-of-a-sum width=1}
One set of numbers, two orders, two results. The dots are sums after 1, 2, 3 and more terms.
:::

Nobody has cheated. In the second order the minus terms come early, and the plus terms that would balance them are always still ahead. This happens when the terms shrink so slowly that the plus terms taken for themselves would grow without end, and the minus terms as well.

The sum over the ions of a crystal is of this kind. The term of an ion at the distance $d$ is $r_0/d$, and that shrinks slowly. The number of ions in a shell grows faster. So here the order must be told together with the numbers.

::: definition def:hld-lattice-sum (Lattice sum) {lean="none: a definition, with nothing to prove"}
A **lattice sum** has one term for each ion of a crystal without end, and a rule for the order in which the terms are added. For the pull on a plus ion of salt the terms are $\pm r_0/d$: plus for each minus ion at the distance $d$, and minus for each plus ion.
:::

Which order is the right one? Mathematics has no answer to this. The crystal has. Any real grain has an outside. If you add in growing balls, each ball has a skin with a charge, one time plus and one time minus, and this charge grows with the ball. The sum over balls never settles for salt, and this is a theorem [@borwein1985]. But no grain of salt walks around with such a skin. So we may only use orders in which every step belongs to a piece of matter without a charge. The piece must also not have a plus side opposite a minus side. All good orders of this kind give 1.7476.

The crystal was right, then, and the question was put badly.

## Layer by layer {#sec:hld-layer-by-layer}

One good order is easy to see: whole flat layers. A layer $(100)$ of salt has as many plus as minus ions, so it has no charge.

Hold a plus ion over such a layer, right above a minus ion. Near the layer it feels the minus ion below it. Go up. Now the four plus ions around that minus ion are nearly as close, and they push. From far away the layer looks grey, neither plus nor minus. So the pull must die. The surprise is how fast.

::: figure fig:hld-field {fig=m2-06-field-over-a-layer width=1 interactive=field-over-a-layer}
A plus ion at the height $h$ over a flat layer of salt. The curve is the pull of the whole layer, and the dashed line that of one minus ion by itself. One step up, 0.067 is left. Move the ion.
:::

A plain rule describes the curve well, as soon as the height is about one step:

$$ \text{pull} \approx 4\sqrt2\;\mathrm{e}^{-\pi\sqrt2\,h/r_0}. $$ {#eq:hld-layer-rule}

Each further step $r_0$ multiplies the pull with $\mathrm{e}^{-\pi\sqrt2} = 0.0118$. So 99 parts of 100 are gone after each step. An ordinary $1/r$ would leave one half at two steps. The layer cancels itself, and it does so exponentially.

::: example ex:hld-layers (How much comes from the other layers?)
An ion of salt sits in its own flat layer. Our program added this layer in squares without charge: the ion gets 1.6155 from it. How much do the other layers bring?

The two next layers are one step away, and there our plus ion stands above a minus ion. The program gives 0.0668 for each of them. @eq:hld-layer-rule gives $4\sqrt2 \times 0.01176 = 0.0665$, which is close.

The two layers after them are two steps away, and there it stands above a plus ion. They push, with 0.0008 each. The third pair brings 0.00001 each.

$$ M_\mathrm{A} = \qty{1.6155}{} + 2 \times \qty{0.0668}{} - 2 \times \qty{0.0008}{} + \cdots = \qty{1.7475}{} $$

The digits after rounding give 1.7475, and with more digits it is 1.7476. The own layer has 92 % of the pull. All other layers together have 8 %.
:::

So the answer to the question of the opening is *less than a tenth*. Did you guess a third? Most of us feel that thousands of layers should count for much.

::: figure fig:hld-layers {fig=m2-06-layers-pull-weakly width=1}
What five layers of salt bring to the pull on the ion with the ring. The bars have one scale. Two steps away, nothing is left that you could see.
:::

This has a consequence that you can hold in your hand. If the layers hardly feel each other, then it should not cost much to pull two of them apart. We come back to this in @sec:hld-two-halves.

## Four digits with three terms {#sec:hld-three-terms}

If the pull of layers dies so fast, there should be a sum that uses it. In 1956 G. C. Benson published a simple formula for the constant of salt [@benson1956]. In the form that is used today it is [@mathworldbenson2026]

$$ M_\mathrm{A} = 12\pi \sum_{i,\,j\ \text{odd}} \operatorname{sech}^2\!\left(\frac{\pi}{2}\sqrt{i^2+j^2}\right). $$ {#eq:hld-benson}

Here $i$ and $j$ run over the odd numbers 1, 3, 5 and so on, each for itself. The function sech is one divided by the hyperbolic cosine:

$$ \operatorname{sech} x = \frac{2}{\mathrm{e}^{x}+\mathrm{e}^{-x}}. $$

We do not derive the formula here, we test it. But you can see the layers in it: for large $x$ the term goes like $\mathrm{e}^{-\pi\sqrt{i^2+j^2}}$, and for $i = j = 1$ this is the factor $\mathrm{e}^{-\pi\sqrt2}$ of @eq:hld-layer-rule.

::: example ex:hld-three-terms (The constant of salt with a pocket calculator)
*First term, $i = j = 1$.* Here $x = \frac{\pi}{2}\sqrt2 = 2.2214$. The calculator gives $\mathrm{e}^{x} = 9.2206$ and $\mathrm{e}^{-x} = 0.1085$. So $\operatorname{sech} x = 2/9.3291 = 0.21438$, and its square is 0.045960. Times $12\pi = 37.699$ it is 1.7327.

*Second and third term, 1 with 3 and 3 with 1.* Here $x = \frac{\pi}{2}\sqrt{10} = 4.9673$. Each of the two terms is 0.0073.

*Fourth term, 3 with 3.* Here $x = \frac{\pi}{2}\sqrt{18} = 6.6643$, and the term is 0.0002.

$$ \qty{1.7327}{} + 2 \times \qty{0.0073}{} + \qty{0.0002}{} = \qty{1.7475}{} $$

With two digits more in each term it is $1.732666 + 0.014616 + 0.000245 = 1.747527$. The value with many digits is 1.74756. You had to compute three different numbers.
:::

::: figure fig:hld-three-terms {fig=m2-06-three-terms width=1}
How the error falls with the work. For the neutral cubes a term is a new distance. Three distances leave an error of 0.3. In the fast sum three terms leave four parts in 100,000.
:::

Both methods add up the same crystal. The difference is not in the crystal. It is in what the two sums do with the far ions: the cubes must cancel them one by one, and the fast sum has cancelled them before it starts.

::: figure fig:hld-check-add {fig=m2-06-check-add-two-terms width=1}
The terms of the fast sum. Two are missing.
:::

## Clouds that you add and take away {#sec:hld-ewald}

Benson's formula is made for salt. What does one do for quartz, or for a protein in a box of water? In 1921 P. P. Ewald found a way that works for every pattern that repeats [@ewald1921], and programs all over the world use it today. The idea fits into one picture.

::: figure fig:hld-ewald {fig=m2-06-ewald-in-pictures width=1}
The idea of Ewald along one line. The arrows are charges at points. Give each of them a soft cloud of the other sign, and add the same clouds with their own sign again. Nothing has changed, but both parts are easy now.
:::

1. Wrap each point charge into a soft cloud of the opposite charge. From a little distance the point and its cloud cancel. So the sum over wrapped points needs only near neighbours.
2. You have added clouds that are not there. Put in the same clouds with the other sign. These clouds overlap to a smooth wave, and a smooth wave that repeats is described by a few numbers.
3. Add the two parts. Take away what each cloud does to its own point.

How wide are the clouds? You may choose. Narrow clouds make the first part short and the second one long, wide clouds do the opposite. The sum of both does not change, and this is a good check for a program.

::: check chk:sums-that-arrive
1. Compute one of the two missing terms in @fig:hld-check-add. How much do both change the constant?
2. A friend says: "The nearest six ions already give 6, so the constant must be larger than 6." What did he forget?
:::
