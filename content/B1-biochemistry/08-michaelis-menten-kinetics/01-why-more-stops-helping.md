---
title: Why more stops helping
---

Watch one pocket for a while. It is empty, then a sugar molecule comes in. For a moment the pocket is full. Then the sugar leaves, split or whole, and the pocket is empty again. An enzyme has only these two states, *empty* and *full*, and it makes product only while it is full.

## Count the full pockets {#sec:mmk-count-seats}

Think of twelve enzymes in a drop, each with one pocket. In a thin solution a pocket is empty most of the time. It "waits", if you like, but nothing in it has got tired. Double the sugar, and a molecule comes by twice as often. Now go to the other end. In a thick syrup a new sugar slips in as soon as the pocket is free. Nearly all twelve are full. Double the sugar again, and what can change? There is hardly an empty pocket left to fill (@fig:mmk-seats).

::: figure fig:mmk-seats {fig=b1-08-seats-and-queue width=1}
The same twelve enzymes at three amounts of substrate (a computed picture; the places are drawn by chance). From left to right 3, 6 and 10 pockets are full. Below each box is its point on the curve.
:::

The picture and the curve are one thing. Move to the right on the curve, and pockets fill. The height of the curve is the *share of pockets that are full*. Many learners know the picture and know the curve, and still do not see that they belong together, as interviews with students showed [@rodriguez2019a]. So say it each time you look at such a curve: *up means full*.

## The law {#sec:mmk-law}

How many pockets are full? Four things are in the drop: the enzyme with an empty pocket E, the substrate S, the full enzyme ES, and the product P (@fig:mmk-scheme).

::: figure fig:mmk-scheme {fig=b1-08-scheme-of-four width=0.95}
The scheme. There is one way in and there are two ways out. On each arrow stands its rate constant.
:::

::: theorem thm:mmk-law (The law of Michaelis and Menten) {lean="none: the balance is an approximation, and @der:cat-saturation has the algebra checked by a computer"}
An enzyme has one pocket for one substrate. In a steady state, at the start of a run, and with much more substrate than enzyme, the rate is
$$ r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}. $$ {#eq:mmk-law}
:::

::: derivation der:mmk-law (Where it comes from)
Let $f$ be the share of the pockets that are full. *Filling:* a substrate finds an empty pocket at the rate $k_1[\mathrm{S}]$ for each empty enzyme, and the empty share is $1 - f$. *Emptying:* the substrate goes back out with $k_{-1}$, or it reacts with $k_\mathrm{cat}$.

A moment after the start both are equal. This is the steady state:
$$ k_1[\mathrm{S}]\,(1 - f) = (k_{-1} + k_\mathrm{cat})\,f. $$
Divide by $k_1$ and give the three constants one name, $K_\mathrm{M} = (k_{-1} + k_\mathrm{cat})/k_1$. Then $[\mathrm{S}](1 - f) = K_\mathrm{M}f$, and
$$ f = \frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}. $$ {#eq:mmk-full-share}
Each full enzyme acts $k_\mathrm{cat}$ times in a second. So $r = k_\mathrm{cat}[\mathrm{E}]_0\,f$, and the largest value, with $f = 1$, is $r_\mathrm{max} = k_\mathrm{cat}[\mathrm{E}]_0$.
:::

::: lean der:mmk-law
**A computer checked this.** Lean checked the algebra: filling and emptying are equal when, and only when, the share of the full pockets is $[\mathrm{S}]/(K_\mathrm{M} + [\mathrm{S}])$ with this $K_\mathrm{M}$. That the two are equal a moment after the start went in as it is. This is an assumption on the enzyme.
:::

Read the law as a sentence: *the rate is the highest rate times the share of the pockets that are full.* All the rest is a matter of when it holds. The three conditions stand in the theorem, and @sec:when-the-law-fails breaks each of them.

::: definition def:mmk-michaelis-constant (Michaelis constant) {lean="none: a definition"}
The **Michaelis constant** $K_\mathrm{M}$ of an enzyme for a substrate is the concentration of the substrate at which the rate is half of the highest rate. Its unit is that of a concentration, here mmol/L.
:::

Test the definition on the law: with $[\mathrm{S}] = K_\mathrm{M}$ the fraction is $K_\mathrm{M}/(2K_\mathrm{M})$, one half. So $K_\mathrm{M}$ is a mark on the axis of the *substrate*. It does not say how fast the enzyme is, and it does not change when you take more enzyme. (Most books in English write $v$ and $V_\mathrm{max}$ for our $r$ and $r_\mathrm{max}$. The law is the same.)

::: figure fig:mmk-curve {fig=b1-08-field-saturation-curve width=0.97}
The law without units: the rate as a share of the highest one, against the substrate in multiples of $K_\mathrm{M}$. The curve comes near its limit slowly. At nine times $K_\mathrm{M}$ it is still ten percent below.
:::

## Read it without a calculator {#sec:mmk-multiples}

Count the substrate in multiples of $K_\mathrm{M}$ and call this number $x$. Then the share is $x/(1 + x)$, and for simple numbers you have it at once.

::: example ex:mmk-multiples (Seven numbers to keep)
What part of $r_\mathrm{max}$ does an enzyme reach at 0.1, 0.5, 1, 2, 4, 9 and 99 times $K_\mathrm{M}$?

*Solution.* With $x = 4$ the share is $4/5$, that is, 80 percent. In the same way:

| $[\mathrm{S}]/K_\mathrm{M}$ | 0.1 | 0.5 | 1 | 2 | 4 | 9 | 99 |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- |
| Share of $r_\mathrm{max}$, percent | 9 | 33 | 50 | 67 | 80 | 90 | 99 |

*Check.* What is missing to 100 percent is $1/(1 + x)$: a fifth at 4, a tenth at 9, a hundredth at 99. So each further digit of 9 costs ten times more substrate.
:::

::: example ex:mmk-factor-two (The question from the start)
The substrate goes from $\tfrac12K_\mathrm{M}$ to $2K_\mathrm{M}$. By what factor does the rate rise?

*Solution.* From the table it goes from 33 to 67 percent, so it *doubles*. You used four times the substrate and got twice the rate.

*Check.* If all pockets had been empty at first, the factor would be 4. If all had been full, it would be 1. The answer has to lie between the two, and it does.
:::

If you chose 2, compare your reason with this one. If you chose 4, you thought of a drop with nearly empty pockets, and there it is right. Did you choose 1.3? That is about the factor from $2K_\mathrm{M}$ to $8K_\mathrm{M}$.

## Two straight lines {#sec:mmk-two-lines}

A curve is hard to keep in mind. Two straight lines are easy (@fig:mmk-two-ends).

*Far below* $K_\mathrm{M}$ you may leave out $[\mathrm{S}]$ in the sum below the line. Then
$$ r \approx \frac{r_\mathrm{max}}{K_\mathrm{M}}\,[\mathrm{S}]. $$ {#eq:mmk-low-end}
Twice the substrate gives twice the rate. The pockets are nearly all empty, so *meeting* is what limits the rate.

*Far above* $K_\mathrm{M}$ you may leave out $K_\mathrm{M}$. Then $r \approx r_\mathrm{max}$, a flat line. The pockets are nearly all full, and the *work in the pocket* is what limits the rate.

::: figure fig:mmk-two-ends {fig=b1-08-straight-start-flat-end width=0.97}
The curve between its two lines. The straight start and the flat end cross exactly above $K_\mathrm{M}$, and there the curve is at half of the height.
:::

Here is another way to see it. Follow one enzyme and write down how long it waits and how long it works. In @fig:mmk-one-enzyme each act takes the same time, whatever the amount of substrate. More substrate only makes the waiting shorter. When there is hardly any waiting left, more substrate brings hardly anything.

::: figure fig:mmk-one-enzyme {fig=b1-08-slide-the-substrate width=0.97 interactive=slide-the-substrate}
One enzyme during the same time at three amounts of substrate (computed with mean times, for a substrate that never leaves unchanged). The dark blocks are the acts. They are all equally long, and only the gaps between them shrink.
:::

::: figure fig:mmk-check-read {fig=b1-08-check-read-multiple width=0.95}
For the check below. An enzyme with an invented curve.
:::

::: check chk:why-more-stops-helping
1. Read $r_\mathrm{max}$ and $K_\mathrm{M}$ from @fig:mmk-check-read. What rate do you expect at 6 mmol/L?
2. An enzyme works at 75 percent of its highest rate. How many times $K_\mathrm{M}$ is the substrate? Where would it have to be for 95 percent?
3. You take three times as much enzyme. What happens to $r_\mathrm{max}$, to $K_\mathrm{M}$, and to the time that one act takes?
4. Somebody says: "With more substrate the enzyme works harder." Say it better, in one sentence.
:::
