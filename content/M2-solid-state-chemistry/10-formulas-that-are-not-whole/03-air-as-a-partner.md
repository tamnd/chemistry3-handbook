---
title: Air as a partner
---

In salt the crystal is by itself. It makes its empty places in pairs, and the temperature decides how many. In an oxide there is a partner outside: the air. An oxide can take oxygen from it, or give oxygen back. So the formula of a hot oxide is not fixed. It is the answer to a question that the gas asks.

## One more molecule lands {#sec:fex-layer}

Follow one molecule of oxygen in @fig:fex-layer. It lands on the surface of a crystal of iron oxide and falls into two atoms. Each atom needs two electrons to become an oxide ion. Who gives them? The iron ions do, and each of them can give one. So for one *atom* of oxygen two $\ce{Fe^2+}$ become $\ce{Fe^3+}$.

Now the new oxide ions sit on the surface, and there they need iron ions as neighbours. No iron comes with the gas. So iron ions walk out from the inside, and each one leaves an empty place behind. The crystal has grown by a piece of a new layer. The oxygen has not gone into it. It has built *on* it, and the gaps are inside.

::: figure fig:fex-layer {fig=m2-10-oxygen-builds-a-layer width=1 interactive=oxygen-builds-a-layer}
A molecule of oxygen becomes a part of the crystal. In the moving figure you go step by step, and you count the ions at the end.
:::

We drew the steps one after the other to make them clear. Nobody knows from this picture in which order they happen, or which of them is slow. For the balance it makes no difference, for the count is the same.

## The equation of the gap {#sec:fex-equation}

With the signs of Chapter 9 the story is one line. For one atom of oxygen, half a molecule:
$$ 2\,\mathrm{Fe_{Fe}^{\times}} + \tfrac12\,\mathrm{O_2} \rightarrow 2\,\mathrm{Fe_{Fe}^{\bullet}} + \mathrm{V_{Fe}^{\prime\prime}} + \mathrm{O_{O}^{\times}} . $$ {#eq:fex-iron}

::: figure fig:fex-equation {fig=m2-10-equation-with-three-balances width=1}
The equation, checked for places, mass and charge.
:::

*Places.* On the left there are two for iron. On the right there are three for iron and one for oxygen. So one of each kind was made, as in the formula. *Mass.* Two iron and one oxygen on both sides. *Charge.* On the left 0, on the right $+2 - 2 = 0$.

Do you see an empty place that nobody made by taking iron away? No iron has left the crystal at all. The crystal has the same iron as before and more places. This is what "too little iron" means here.

## The sixth root {#sec:fex-sixth-root}

::: definition def:fex-defect-equilibrium (Defect equilibrium) {lean="none: a definition, with nothing to prove"}
A **defect equilibrium** is an equilibrium in which defects of a crystal stand in the equation as if they were particles. Its constant contains their shares, and for a partner in the gas its pressure.
:::

When defects are few, they behave like dissolved particles. The law of mass action (@law:far-mass-action) then holds for their shares. What does it say about the gaps?

::: derivation der:fex-sixth-root (The sixth root) {lean="none: algebra with one equilibrium constant and one balance of charge"}
*We need:* @eq:fex-iron, the law of mass action, and the balance of charge.

1. Write the constant. The oxide ions and the iron ions of the crystal are nearly all at home, so their shares are close to 1. With $p$ for the pressure of oxygen in bar
$$ K = \frac{[\mathrm{Fe_{Fe}^{\bullet}}]^2\,[\mathrm{V_{Fe}^{\prime\prime}}]}{p^{1/2}} . $$
2. The crystal is neutral, so $[\mathrm{Fe_{Fe}^{\bullet}}] = 2\,[\mathrm{V_{Fe}^{\prime\prime}}]$ (@eq:fex-neutral).
3. Put the second line into the first one:
$$ K = \frac{4\,[\mathrm{V_{Fe}^{\prime\prime}}]^3}{p^{1/2}} . $$
4. Solve for the share of empty places:
$$ [\mathrm{V_{Fe}^{\prime\prime}}] = \left(\frac{K}{4}\right)^{1/3} p^{1/6} . $$ {#eq:fex-sixth}

*Look back.* The 6 has two parents. The 3 counts the particles that the reaction makes in the crystal: one empty place and two iron ions with $+3$. The 2 comes from the molecule of oxygen, which has two atoms.
:::

A sixth root is a lazy function. Make the pressure 64 times larger, and the share only doubles. Look at it in @fig:fex-root and move the pressure over many powers of ten.

::: figure fig:fex-root {fig=m2-10-sixth-root width=1 interactive=sixth-root}
A model oxide on log paper. The share is set to 0.001 at $10^{-6}$ bar. In the moving figure you choose the pressure, and also the charge of the empty place.
:::

::: example ex:fex-pressure (A thousand times less oxygen)
*An oxide follows @eq:fex-sixth and has an empty place for 1 in 1000 of its metal ions. The pressure of oxygen falls to a thousandth. How many places are empty now?*

*The factor.* $1000^{1/6} = 10^{3/6} = \sqrt{10} = 3.16$.

*The share.* $0.001/3.16 = 3.2 \times 10^{-4}$.

*Look back.* A thousand times less oxygen, and still a third of the gaps. If you wanted a tenth, you would need a million times less.
:::

This is good news for anybody who measures. One can read an exponent from a graph on log paper, and an exponent of $1/6$ is a message: *two* electrons were taken from the crystal for each empty place, and the place counts as $-2$.

## A slope tells a charge {#sec:fex-slopes}

What if the empty place does not hold its two charges apart? One of the $\ce{Fe^3+}$ could sit close beside the gap and belong to it. Then gap and ion together count as $-1$, and the balance has other numbers. The same steps give $1/4$ in place of $1/6$, and for a gap with no charge at all they give $1/2$. Problem 11 lets you derive this.

::: figure fig:fex-slopes {fig=m2-10-slopes-tell-the-charge width=1}
Three slopes, three charges. On log paper the exponent is the slope.
:::

| The empty place counts as | Particles made for one O | Share grows as |
| --- | ---: | --- |
| $-2$ | 3 | $p^{1/6}$ |
| $-1$ | 2 | $p^{1/4}$ |
| 0 | 1 | $p^{1/2}$ |

So chemists set an oxide into gases with different pressures of oxygen and follow something that goes with the defects. This can be the mass, or the conductivity, for in such oxides the charge hops from an ion with $+3$ to one with $+2$. In manganese oxide the conductivity goes with the sixth root [@hed1967]. In cobalt oxide it goes with the sixth root in one range and with the fourth root in another one [@fisher1966]. Read this with the table: at first the gaps are charged twice, and with more oxygen once.

## And wüstite? {#sec:fex-not-lonely}

Does the crystal from the museum follow the sixth root? A review collects measurements at 1000 °C. There the pressure of oxygen in balance is tiny, between $10^{-15}$ and $10^{-12}$ bar. Within these limits the share of gaps goes from 0.05 to 0.15 [@gavarri2018]. Between $10^{-15}$ and $10^{-13}$ bar it grows by a factor of 2.3, and the sixth root of 100 is 2.15. That looks good.

But look closer. In the same review the range falls into three parts, and the exponents are about $1/4.9$, $1/6.7$ and $1/8.9$. No simple charge gives $1/9$. The model has failed, and it told us why before we began: it is for *few* defects, like a law for thin solutions. In wüstite one place in ten is empty. Each gap has other gaps in its neighbourhood, and they do not ignore one another. Section 10.6 shows what they do.

So use @eq:fex-sixth where its condition holds. Nickel oxide has few faults, and it follows the sixth root over the whole range that was measured [@stoklosa2012].

One more thing follows from the partner outside. In a balance with a gas, each pressure of oxygen belongs to one $x$. If you find a piece of wüstite in a drawer, its $x$ is a memory. It tells of the gas and the temperature in which the solid was in balance for the last time. Below about 570 °C wüstite is no stable solid at all [@gavarri2018]. It is still there because at room temperature its ions hardly move.

::: figure fig:fex-check-slope {fig=m2-10-check-slope width=0.75}
Invented points for the empty places of an oxide.
:::

::: check chk:fex-slope
1. Read the slope in @fig:fex-check-slope. Which charge has the empty place?
2. An oxide with doubly charged gaps goes from air, with 0.2 bar of oxygen, to pure oxygen at 1 bar. By how many percent does the number of gaps grow?
3. In $\mathrm{CeO_{2-x}}$ oxygen places are empty. Does $x$ grow or fall when the pressure of oxygen grows? Answer without a formula.
4. Why must you not use the sixth root for $\mathrm{Fe_{0.90}O}$?
:::
