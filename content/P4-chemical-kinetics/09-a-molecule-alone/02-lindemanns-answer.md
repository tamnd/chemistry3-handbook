---
title: Given, kept, taken back
---

Hits give energy. Hits also *take it away*. A molecule that has much energy is hit by one that has little, and after the hit both have something in between. This is what happens nearly always, because molecules with much energy are rare and those with little are everywhere.

This is the missing thought. Frederick Lindemann put it forward in a discussion on the radiation theory, printed in 1922 [@lindemann1922]. It fits into one sentence. *Between the hit that gives the energy and the moment when the molecule falls apart, there is a wait.*

## Three acts {#sec:alo-three-acts}

Look at it as a film (@fig:alo-energy-comes-from-others).

*First act: given.* A molecule A is hit by some other molecule. The other one can be anything: a second A, nitrogen, helium. We write M for it. After the hit A shakes strongly. It has enough energy to fall apart, and we call it $\ce{A^*}$.

*Second act: kept.* Nothing happens. The energy is in the molecule, but it is not at the right place. It runs about.

*Third act.* Now there are two ends. Either the energy comes together in the bond that must break, and $\ce{A^*}$ falls apart. Or the next M comes first and takes the energy back.

::: figure fig:alo-energy-comes-from-others {fig=p4-09-energy-comes-from-others width=1}
Three acts. A hit gives energy to a molecule. The molecule keeps it for a while and shakes. Then it falls apart, or another hit takes the energy away. Drawings.
:::

As steps, with a constant for each, this is
$$ \ce{A + M -> A^* + M}\;(k_1), \qquad \ce{A^* + M -> A + M}\;(k_{-1}), \qquad \ce{A^* -> P}\;(k_2). $$ {#eq:alo-steps}

::: figure fig:alo-three-steps {fig=p4-09-three-steps-of-lindemann width=1}
The three steps with their constants. The partner M comes in and goes out again, and only its energy has changed.
:::

You know this scheme. It is the hidden substance with a way back from Chapter 6 (@eq:nev-whole). The only new thing is that $\ce{A^*}$ is no new substance. It is the same molecule, with more energy. Such a molecule is called *hot*, or [activated]{.idx}.

## Two clocks {#sec:alo-two-clocks}

Do not compute yet. Imagine that you are the hot molecule. Two clocks run for you. One shows the time until the next hit. The other one shows the time until you fall apart. Which one rings first (@fig:alo-wait-or-lose)?

::: figure fig:alo-wait-or-lose {fig=p4-09-wait-or-lose width=1}
A hot molecule with two clocks. In a dense gas the next hit comes first, nearly always. In a thin gas the molecule falls apart first.
:::

*In a dense gas* the next hit comes soon. Nearly every hot molecule loses its energy again, and only a few fall apart in time. Now take twice as much gas. Twice as many molecules get the energy. But the hits that take it away also come twice as often, so each hot molecule has only half the time. Twice as many, and each with half the chance: nothing changes. *This* is order one.

*In a thin gas* the next hit is far away. Whoever gets the energy falls apart. Now each hit that gives energy counts, and twice as much gas means twice as many of them. The constant doubles.

So the quarrel of the two friends is settled. Hits do the work, and the order is one all the same, because hits also undo it. The third sentence of @sec:alo-nucleus-molecule was wrong. The order did not say that nobody takes part. It said that the partner cancels.

::: figure fig:alo-follow-one-molecule {fig=p4-09-follow-one-molecule width=1 interactive=follow-one-molecule}
The energy of one molecule in time, with its hits. On the web page you choose the pressure, and you follow the molecule hit by hit, until it falls apart. Computed with an invented molecule.
:::

## The law {#sec:alo-law}

Now with letters. It takes four lines.

::: derivation der:alo-lindemann (The law of given and taken back) {lean="none: one balance of flows, and algebra"}
*Step 1. The balance of the hot ones.* The hot ones are rare, so what is made must leave (@def:nev-steady-state). They are made in step 1, and they leave in two ways:
$$ k_1[\mathrm{A}][\mathrm{M}] = k_{-1}[\ce{A^*}][\mathrm{M}] + k_2[\ce{A^*}]. $$

*Step 2. How many are there?*
$$ [\ce{A^*}] = \frac{k_1[\mathrm{M}]}{k_{-1}[\mathrm{M}] + k_2}\,[\mathrm{A}]. $$ {#eq:alo-hot}

*Step 3. The rate.* The product comes from the hot ones only, so the rate is $k_2[\ce{A^*}] = k\,[\mathrm{A}]$, with
$$ k = \frac{k_1k_2[\mathrm{M}]}{k_{-1}[\mathrm{M}] + k_2}. $$ {#eq:alo-k}

*Step 4. The two ends.* For much M the $k_2$ below the line is too small to matter, and M cancels: $k_\infty = k_1k_2/k_{-1}$. For little M the other term is too small, and $k = k_1[\mathrm{M}]$. Call this slope $k_0 = k_1$. Divide above and below by $k_{-1}$, and write everything with the two ends:
$$ k = \frac{k_\infty\,k_0[\mathrm{M}]}{k_\infty + k_0[\mathrm{M}]}, \qquad\text{or}\qquad \frac{1}{k} = \frac{1}{k_\infty} + \frac{1}{k_0[\mathrm{M}]}. $$ {#eq:alo-lindemann}
:::

Look at the last form. $1/k$ is a time, the mean wait of a molecule A. It has two parts: the wait to get the energy, $1/k_0[\mathrm{M}]$, and the wait that remains when hits are cheap, $1/k_\infty$. The two *waits add*. In a dense gas you wait for the second one, and in a thin gas for the first.

::: law law:alo-lindemann (The law of Lindemann) {evidence=lab:alo-fall-off lean="none: algebra from one balance of flows"}
A molecule that gets its energy in hits and can lose it in hits falls apart with the constant
$$ k = \frac{k_\infty\,k_0[\mathrm{M}]}{k_\infty + k_0[\mathrm{M}]}. $$
In a dense gas $k = k_\infty$, and the order is one. In a thin gas $k = k_0[\mathrm{M}]$, and the partner counts. The law is exact if all hot molecules are alike. Real ones are not, and @sec:alo-lower-and-wider shows what this changes.
:::

::: figure fig:alo-two-limits {fig=p4-09-two-limits width=0.97}
The law, on axes of powers of ten. In a thin gas the constant rises in proportion to the gas. In a dense gas it is level. The two straight lines are the limits. Computed.
:::

The constant $k_0$ has the unit of a step of two partners, L/(mol s), and $k_\infty$ has 1/s. Some tables print the product $k_0[\mathrm{M}]$ and call *this* $k_0$. Look at the unit before you use a number.

## One in two thousand million {#sec:alo-one-in}

How rare is the gift? For $\ce{N2O5}$ in nitrogen we can count.

::: example ex:alo-gift (How often is enough given?)
A group of experts recommends for the opening $\ce{N2O5 -> NO2 + NO3}$ at 25 °C, with nitrogen as M, $k_0 = \qty{76}{L/(mol s)}$ and $k_\infty = \qty{0.070}{1/s}$ [@atkinson2004]. *How does a molecule live at 1 bar?*

*Hits.* Take $1.7 \times 10^{11}$ L/(mol s) for all hits, as in Chapter 7. At 1 bar there are 0.0403 mol/L, so a molecule is hit $7.0 \times 10^{9}$ times in a second.

*Gifts.* A gift of enough energy comes $76 \times 0.0403 = 3.1$ times in a second. So only one hit in $2.3 \times 10^{9}$ is good enough.

*Openings.* If the simple law were exact, a molecule would open 0.07 times in a second. So it gets the energy three times in a second, and loses it 43 times out of 44.

*How long is it hot?* The next hit comes after 0.14 ns. If each hit takes the energy away, and 43 of 44 hot molecules lose it, then the opening needs 44 times as long, about 6 ns. A bond in such a molecule swings in less than 0.1 ps. So a hot molecule shakes tens of thousands of times before it opens.
:::

This last number should make you curious. The molecule has enough energy, and it does not use it for tens of thousands of swings. What does it do all this time? @sec:many-springs is about this.

::: figure fig:alo-helium-helps {fig=p4-09-helium-helps width=0.97}
The constant of the opening of $\ce{N2O5}$ in a thin gas, when helium is added. Helium counts here as half a nitrogen. Computed.
:::

## Helium helps {#sec:alo-helium}

Here is the answer to the question at the start of the chapter. In a thin gas the molecules wait for the gift. Helium can give. It has no chemistry, but it flies fast and it hits. So the step gets *faster*.

How much faster? In the thin gas of the question, 1.4 Pa, a molecule opens $1.9 \times 10^{-4}$ times in a second. Add 1000 Pa of helium, and it is 29 times as much (@fig:alo-helium-helps). (We count helium as half a nitrogen and $\ce{N2O5}$ as 5.5 of them. @sec:alo-good-partner says where this comes from.) Add helium to a *dense* gas, and nearly nothing happens, because there the partner cancels. If you wrote "it stays as it is", you thought of the dense gas. That is the usual flask, and the usual sentence in the books.

Each partner has its own $k_0$. In a mixture the gifts of all partners add:
$$ k_0[\mathrm{M}] = \sum_i k_{0,i}\,[\mathrm{M}_i]. $$ {#eq:alo-mixture}

::: pitfall pit:alo-order-of-what (Order in what?)
A flask holds 1 Pa of A in 1000 Pa of nitrogen. A falls apart in the thin region, where $k = k_0[\mathrm{M}]$. What is the order? During *one run* M does not change, because nitrogen stays. So A falls off as an ordinary $\mathrm{e}^{-kt}$, and the order in A is *one*. Only when you compare runs with different amounts of nitrogen do you see the second partner. Without nitrogen, M is A itself, it gets less during the run, and the order is two. So "second order at low pressure" is a sentence about all partners together.
:::

::: check chk:lindemanns-answer
1. In a dense gas you double the number of molecules M. What happens to the number of gifts, to the number of hot molecules, and to the rate?
2. In @fig:alo-check-limit, what is the order at each of the three marked pressures, about?
3. A gas has $k_\infty = \qty{2}{1/s}$ and $k_0 = \qty{100}{L/(mol s)}$. What is $k$ for 0.02 mol/L of M? What for 2 mol/L?
4. "At low pressure the first step is the slow one." Which wait is meant, and is it right?
:::

::: figure fig:alo-check-limit {fig=p4-09-check-limit width=0.97}
For the check question 2. The constant of an invented gas against the pressure, with three marks.
:::

The law has two ends and something between them. Now we look at the middle, with real numbers.
