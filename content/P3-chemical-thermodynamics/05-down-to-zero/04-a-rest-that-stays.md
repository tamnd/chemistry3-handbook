---
title: A Rest That Stays
---

There are two ways to the entropy of steam. For one you need liquid hydrogen, a heater and much patience. For the other you need a lamp and a good spectrometer. Both are excellent, and they do not agree.

## Two numbers for one gas {#sec:low-ice-rest}

The first way you know by now. Add all the heats of ice, water and steam, each divided by its temperature. You arrive at 185.4 J/(mol K) for steam at 25 °C and 1 bar.

The second way uses no heat. The light that steam takes up tells how its molecules turn and shake, and which packets of energy they can hold. From this one can count the ways $W$ of a gas. The count gives 188.8 J/(mol K). How it is done you learn in volume P6.

::: figure fig:low-two-numbers {fig=p3-05-ice-two-numbers width=1}
The entropy of steam at 25 °C, from heat and from light. The two bars are drawn from 180 on, so that you can see the gap. The value from light is the one of [@cox1989], and the gap is from [@feistel2006].
:::

The gap in @fig:low-two-numbers is 3.4 J/(mol K). It is small, but it is more than ten times larger than the error of either way. So one of the two has lost something. The light counts what a molecule can do *now*. The heater counts what came in *since the start*. If the crystal already had 3.4 at the start, the heater could not know it.

You met the reason in P2, on a flat drawing. @fig:low-ice-3d has the real crystal. Turn it, and look at one oxygen atom. It has four neighbours, and a hydrogen atom sits on each line between two of them, nearer to one end. Two hydrogen atoms are near to your oxygen atom, and these are its own. Two are far, and they belong to neighbours. This holds for every oxygen atom, and yet it does not say *which* two are near.

::: figure fig:low-ice-3d {fig=p3-05-ice-rule-3d width=0.8 interactive=p3-ice-rule-3d}
A piece of ice. The oxygen atoms are in perfect order, and the hydrogen atoms follow one rule: two near, two far. The oxygen atom in the middle and its own two hydrogen atoms have other colours. The pattern shown is one of a huge number. In the moving figure you turn the piece and pick another pattern.
:::

::: example ex:low-ice-rest (The rest of ice)
Linus Pauling counted the patterns in 1935 (@der:why-residual). A crystal of $N$ molecules has about $W = (3/2)^N$ of them. For one mole this is
$$ S = k_\mathrm{B}\ln\left(\tfrac{3}{2}\right)^{N_\mathrm{A}} = R\ln\tfrac{3}{2} = \qty{3.37}{J/(mol K)}. $$
In 1974 the heat was measured again, and $3.4 \pm 0.2$ was missing [@feistel2006, section 3]. *A count on a piece of paper and a long measurement in the cold give the same number.* If each molecule could take one of two ways, 5.76 would be missing. If there were no choice, nothing would be missing.
:::

::: definition def:low-residual-entropy (Residual entropy)
The **residual entropy** of a crystal is the entropy that it still has near 0 K, when its particles are stuck in one of many patterns. If each particle has $w$ free choices, it is $R\ln w$ for one mole.
:::

## A molecule with two ends {#sec:low-co}

Ice is a hard case, because its molecules share their choices with their neighbours. Carbon monoxide, $\ce{CO}$, is an easier one. The molecule is a short rod with two ends that look nearly alike. In the crystal it can lie as $\ce{CO}$ or as $\ce{OC}$ (@fig:low-co).

::: figure fig:low-co {fig=p3-05-carbon-monoxide-two-ways width=1}
Two layers of solid carbon monoxide. On the left all rods lie the same way, and there is one such pattern. On the right each rod has lain down as it liked. Flat drawings.
:::

If every molecule chooses freely, the rest is $R\ln 2 = 5.76$ J/(mol K). The measured rest is 4.6 [@kozliak2008]. So the idea is right, but the number is not. What does the difference say?

It says that the choice is not completely free. Suppose that each molecule has one direction that is a little better, and that one in four lies the wrong way. Then the entropy of the mixture is
$$ -R\left(\qty{0.75}{}\ln \qty{0.75}{} + \qty{0.25}{}\ln \qty{0.25}{}\right) = \qty{4.7}{J/(mol K)}. $$
This is near the measured value. It is a model and not a proof, for the real molecules look at their neighbours before they choose. But it shows how much such a number can tell. *A heater, a thermometer and a lamp count how many molecules lie the wrong way.*

Other rods do the same. $\ce{NNO}$, laughing gas, has two ends that are nearly alike, and its rest is 6. A ring with a chlorine atom at one end and a bromine atom at the other has 5.7 [@kozliak2008]. Both are near to $R\ln 2$, so these molecules hardly care how they lie.

What about nitrogen? Its rod has two ends too. But the two ends are *the same*. Turn an $\ce{N2}$ molecule round, and nothing has changed. You cannot count that as a second way, and there is no rest.

@fig:low-ladder has the ladder of these numbers. Whenever a gap opens between heat and light, a chemist looks at this ladder first.

::: figure fig:low-ladder {fig=p3-05-r-ln-w-ladder width=1}
What a free choice is worth. The steps are $R\ln w$, computed. The marks on the right are measured gaps from [@kozliak2008; @feistel2006].
:::

## Why does it not find its place? {#sec:low-why-stuck}

Surely a crystal with all rods in order has the lower energy. So why does carbon monoxide not turn its rods, when it gets cold?

At first it does not need to. It freezes at 68 K [@linstrom2026], and there the shaking is still strong enough that the small gain of the right direction does not count. By the time it would count, far below, the neighbours sit tight. To turn round, a rod would have to push them away, and the energy for that is no longer there. @fig:low-freeze shows the three moments. *When it could, it did not have to. When it had to, it could not.*

::: figure fig:low-freeze {fig=p3-05-freeze-in-or-order width=1}
Three moments of a crystal of rods. Near its melting point the rods can turn, and the direction hardly matters. In the middle order would pay, but the turning is slow. Near zero everything stands still in the pattern of the last moment.
:::

Hydrogen chloride goes the other way. Its molecule has a strong plus end and a strong minus end, so the wrong direction costs much. It freezes into a crystal in which the molecules still turn. But here order pays while the turning is still easy. At 98 K the whole crystal falls into order at once [@rao1972], and it keeps no rest [@kozliak2008]. @fig:low-who has six crystals, three with a rest and three without.

::: figure fig:low-who {fig=p3-05-who-keeps-a-rest width=1}
Six crystals. Ask two questions about each: does another way of lying look different, and does it cost much energy? A rest stays where the answers are yes and no. Rests from [@kozliak2008; @feistel2006], in J/(mol K).
:::

And ice? There is a nice proof that it is only stuck. Chemists put a trace of potassium hydroxide into the water before it freezes. A trace is enough to give the hydrogen atoms a way to move from line to line. Such ice does find an order when they keep it cold for long. When they warm it up, the heat capacity has a sharp peak at 72 K, where the order breaks again [@kozliak2008]. So the potassium hydroxide works as a catalyst. It changes nothing about which state is lower. It opens the way.

## Is the law broken? {#sec:low-glass}

You could say now: ice at 0 K has entropy, so the third law is wrong. Look at the law again. It speaks of a *perfect crystal*, and ice with a random pattern is not one. The perfect crystal of water exists. It is the one with order, and it is only hard to reach.

A glass is the same story in a stronger form. A liquid that cools too fast does not crystallize. It gets thicker and thicker, until its molecules stay where they are, in the disorder of the liquid. Lewis and Randall tell of glycerol, which can be had as a crystal and as a glass. They added up the heats of both, and the glass came out with more entropy at the absolute zero [@lewis1923, page 444].

So the third law works in two directions. If you know that a crystal is in order, the law gives you the zero, and the heats give you the rest. If the heats and the light do not agree, the law tells you that the crystal is *not* in order, before anybody has looked inside. That is more than most laws can do.

::: check chk:low-which-keeps
1. @fig:low-check-keeps has four crystals. Which of them can keep a rest near zero? Give one reason for each.
2. A molecule can lie in a crystal in four ways that look different and cost nearly the same. How large is the rest for one mole?
3. The rest of a crystal is 2.9 J/(mol K), and its molecule has two ends. What can you say about the directions?
4. A friend says: "Ice has 3.4 J/(mol K) at zero, so it could still give off heat there." What is wrong?
:::

::: figure fig:low-check-keeps {fig=p3-05-check-which-keeps width=1}
For @chk:low-which-keeps. Argon, carbon dioxide, laughing gas and hydrogen chloride, each with a few molecules of one layer. Flat drawings.
:::
