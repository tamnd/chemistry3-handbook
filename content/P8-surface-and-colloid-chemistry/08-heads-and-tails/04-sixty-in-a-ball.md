---
title: Sixty in a ball
---

Imagine a room full of people who like to dance, but only in rings of sixty. With forty people nothing happens. With seventy there is one ring, and ten stand at the wall. With two hundred there are three rings. How many stand at the wall now? Nearly always a few dozen, however many come in. A soap does it like that, and in this section you compute it.

## How many are they? {#sec:mcl-how-many}

::: definition def:mcl-aggregation-number (Aggregation number) {lean="none: a definition, with nothing to prove"}
The **aggregation number** $N_\mathrm{agg}$ of a micelle is the number of surfactant molecules in it. For a solution it is a mean, because the micelles are not all alike.
:::

Nobody can count them by eye. But waves can. Send X-rays or neutrons through the solution. Each molecule in a ball scatters a little, and all of them do it in step, so the ball shines much brighter forwards than its members would one by one (@fig:mcl-number-from-scattering). The brightness gives the number. How fast it falls to the side gives the size.

::: figure fig:mcl-number-from-scattering {fig=p8-08-number-from-scattering width=1}
What a ball does to X-rays, computed for a simple round ball with a radius of 1.7 nm. The brightness forwards grows with the number of molecules in one ball, and the width of the hill tells the size.
:::

For sodium dodecyl sulfate a neutron study found about 59 molecules in a ball at half a percent of soap, 65 at one percent and 84 at two, all at 21 °C [@hammouda2013]. In hot water the number falls: at one percent and 87 °C it is about 34. So "sixty" is no constant of nature. It is a good round number for a thin solution at room temperature, and we use it from here on.

Other molecules have other numbers. In a study with eleven surfactants each carbon more in the tail brought about 16 molecules more [@oliver2013].

## One big equilibrium {#sec:mcl-big-equilibrium}

You know how to write the balance between a pair and two singles. This one is no different, only the numbers are large:
$$ N\ \text{singles} \rightleftharpoons \text{one ball} . $$

For the moment we take a head without a charge, so that nothing else takes part. We measure the soap in the balls in mmol of *soap* and not of balls.

::: theorem thm:mcl-mass-action (Free soap and soap in balls) {lean="none: mass action with one size of ball, an idealization"}
Let single molecules with the concentration $c_1$ be in balance with balls of $N$ molecules each, and let $c_\mathrm b$ be the soap that is in balls. Then there is a concentration $c_0$ with
$$ c_\mathrm b = c_0\left(\frac{c_1}{c_0}\right)^{N}, \qquad c = c_1 + c_\mathrm b , $$ {#eq:mcl-mass-action}
where $c$ is all the soap in the water. At $c_1 = c_0$ half of the soap is in balls.
:::

::: derivation der:mcl-mass-action (Two lines) {lean="none: algebra with one definition"}
The law of mass action (@law:far-mass-action) says that the concentration of balls is $K c_1^{\,N}$ with a constant $K$. Each ball has $N$ molecules, so $c_\mathrm b = N K c_1^{\,N}$. Now give the constant another name. Choose $c_0$ so that $N K c_0^{\,N} = c_0$. Divide the two lines, and @eq:mcl-mass-action stands there. For $c_1 = c_0$ it gives $c_\mathrm b = c_0$, and so $c = 2c_0$.
:::

A constant with the unit (L/mol)⁵⁹ says nothing to anybody. $c_0$ is a concentration, and you will see that it is nearly the cmc.

::: example ex:mcl-switch (Where does each portion go?)
*The question.* Take $N = 60$ and $c_0 = \qty{8.0}{mmol/L}$. How much soap is single when there are 4, 7, 8, 9, 10, 16 and 40 mmol/L in all?

*One of them by hand.* Take 10 in all, and guess that 7.8 is free. Then in balls there is $8.0 \times (7.8/8.0)^{60} = 8.0 \times 0.219 = 1.75$. Together 9.55, a little too low. With 7.83 free it is $8.0 \times 0.276 = 2.2$, and together 10.0. That is it.

*All of them,* with a small program:

| All soap, mmol/L | 4 | 7 | 8 | 9 | 10 | 16 | 40 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| single | 4.0 | 7.0 | 7.6 | 7.8 | 7.8 | 8.0 | 8.2 |
| in balls | 0.0 | 0.0 | 0.4 | 1.2 | 2.2 | 8.0 | 31.8 |

*Look back.* From 10 to 40 we added 30 mmol/L, and the single molecules grew by 0.4. Here is the answer to your prediction at the beginning: of 10 mmol/L about 8 stay single. Not 10, and not 2.
:::

::: figure fig:mcl-free-stays-flat {fig=p8-08-free-stays-flat width=1}
Single molecules and soap in balls against all the soap, computed with @eq:mcl-mass-action. The dashed line shows what a head with a charge does.
:::

## Why is it almost a switch? {#sec:mcl-switch}

Look at the exponent. Raise the free soap by one percent, and the soap in balls grows by the factor $1.01^{60} = 1.8$. Raise it by five percent, and it is 19 times as much. Go down by ten percent, and only two thousandths are left. *So the free soap cannot rise.* If it goes up by a hair, the balls take everything that is too much.

::: figure fig:mcl-sixty-or-none {fig=p8-08-sixty-or-none interactive=mcl-sixty-or-none width=1}
The share of the soap that is in balls, for groups of 5, 20 and 60. The larger the group, the sharper the corner. On the website you choose the number and the amount of soap.
:::

With groups of five there is no corner at all (@fig:mcl-sixty-or-none). The balls begin early and grow slowly, and nobody would speak of a critical concentration. *The cmc is a child of the large number.*

But why sixty at once? Why no pairs, no groups of ten? Think of the first two tails that meet (@fig:mcl-why-a-switch). Side by side they hide a small part of their length from the water, and they bring two heads with a minus together. That is a bad trade. With ten it is still not good: most of each tail is wet. Only when a crowd is large enough to have an *inside* does each new member find a dry place. So there are single molecules and there are full balls, and between them nearly nothing.

::: figure fig:mcl-why-a-switch {fig=p8-08-why-a-switch width=1}
Two, ten and sixty. Blue marks the part of the tails that still touches water. Only the large group has a dry inside.
:::

## Why not six hundred? {#sec:mcl-why-not-larger}

If more is better, why does the ball stop at some sixty? Two things hold it (@fig:mcl-why-not-larger).

::: figure fig:mcl-why-not-larger {fig=p8-08-why-not-larger width=1}
Two reasons to stop. Left: the heads push each other. Right: a round ball cannot be thicker than two tails, or it has a hole in the middle.
:::

*The heads push.* In a larger ball the surface for each head is smaller. The minus signs come closer, and this costs more than the tails win.

*The tails are too short.* A tail of 12 carbons reaches 1.67 nm, not more: 0.126 nm for each carbon (@ex:soa-size), and 0.15 nm for the end. A round ball with a larger radius would have an empty middle, and there is no such thing. How many tails go into a ball with this radius? One tail takes up 0.350 nm³, about as much as in a liquid oil, so
$$ N_\text{max} = \frac{\tfrac{4}{3}\pi\,(\qty{1.67}{nm})^3}{\qty{0.350}{nm^3}} = 56 . $$
Sixty are already too many for a round ball! So the balls must be a little flat, and this is what the neutrons see: at one percent and 40 °C the half axes of the inside are 1.4 and 2.1 nm [@hammouda2013]. If the heads allow a still larger crowd, the shape has to change. That is where Chapter 9 of this volume begins.

## What it looks like inside {#sec:mcl-real-ball}

The books draw a star: sixty straight rays, all from one point. You have seen it a hundred times, and we have drawn it too. It is a sign, as a stick figure is a sign for a person.

::: figure fig:mcl-real-ball {fig=p8-08-real-ball interactive=mcl-real-ball width=0.95}
A model of a ball with sixty molecules, each tail bent in its own way. We made it with random numbers. It is no measurement. On the website you can turn it.
:::

::: figure fig:mcl-drawing-against-ball {fig=p8-08-drawing-against-ball width=1}
Left the star of the books, right a ball closer to the real one. Three things are wrong with the star.
:::

What is different in the real one?

- *The inside is a liquid.* The tails are bent and move, as in a drop of oil. In a study with X-rays the inside is as thick as 80 to 90 percent of a stretched tail, so it is "flexible" and still closely packed [@oliver2013].
- *There is no point in the middle.* Sixty tails cannot all end there. Some end near the surface.
- *The surface is rough.* Heads cover only a part of it. A ball with 60 heads has some 0.6 nm² for each of them, about three times the end of a tail. Between the heads the water touches tail. The inside itself is dry: the neutrons find no water there [@hammouda2013].

So the tails do not leave the water completely. They leave it for the most part, and that is enough.

## And with a charge? {#sec:mcl-free-falls}

Our guide has a charge, and its sodium goes along (@sec:mcl-price). In @thm:mcl-energy the *product* of free soap and free sodium is fixed. Above the cmc each new portion brings sodium, and a part of it stays free. So there is more and more free sodium, and the free soap must get *less*.

::: remark rem:mcl-even-falls (More soap, fewer singles)
For $c_1\,c_\mathrm{Na}^{\,0.69} = 8.2^{1.69}$ and with 31 percent of the sodium of the balls free, we compute 8.2 mmol/L of single molecules at the cmc, 7.2 at 16 mmol/L in all and 5.2 at 40. This is the dashed line in @fig:mcl-free-stays-flat. It is a model with ideal ions, so trust the direction more than the second digit.
:::

"The free soap stays where it is" is thus a good first sentence, and for a soap with a charge the second one is "or it falls a little". It never rises much. This simple fact comes back twice in this volume, in Chapter 12.

::: figure fig:mcl-check-count {fig=p8-08-check-count width=0.95}
For question 1. A cup with 16 mmol/L of soap. Count the singles as 8 mmol/L and the balls with sixty members.
:::

::: check chk:mcl-sixty
1. Look at @fig:mcl-check-count. How many mmol of *balls* are in one litre, and how many singles are there for each ball?
2. Compute $0.95^{60}$ and $0.95^{5}$. What do the two numbers say about the corner in the curve?
3. Somebody dilutes a solution with 16 mmol/L to twice its volume. What happens to the balls?
4. Why can a round ball of tails with 12 carbons not have a thickness of 5 nm?
:::
