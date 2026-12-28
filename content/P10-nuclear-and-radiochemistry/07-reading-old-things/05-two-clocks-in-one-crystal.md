---
title: Two clocks in one crystal
---

Radiocarbon is silent after 50,000 years. A granite is a hundred thousand times older. What can you use there? You need a mother that decays slowly enough. You need something that began to hold it at a definite moment. And you need a way to know whether it has lost anything. One small, hard crystal offers all three.

## A guest list with one name on it {#sec:old-guest-list}

Zircon is zirconium silicate, $\ce{ZrSiO4}$. It grows in cooling melts, often in grains no longer than the width of a hair. A zirconium ion in it has the charge 4+ and a certain size. A uranium ion, also 4+, is a little larger, but it fits. A lead ion has the charge 2+ and is much larger. It does not get in (@fig:old-zircon-takes-uranium).

::: figure fig:old-zircon-takes-uranium {fig=p10-07-zircon-takes-uranium width=1}
A growing crystal of zircon. Uranium takes a place of zirconium here and there. Lead stays in the melt. So all lead that is found inside later was made inside.
:::

So the crystal starts with some uranium and with no lead [@wikipediauraniumlead2026]. Uranium decays through a long chain of steps, and at its end stands lead, which is stable. The steps between are short compared with the first one. After a few million years as much leaves each step as comes in, and one may write simply "uranium becomes lead". @sec:clk-staircase goes down this chain step by step.

*Lead in a zircon is a strange thing to find, like a snowman in a locked greenhouse.* It cannot have come in as lead.

## An age from daughter and mother {#sec:old-daughter-and-mother}

Radiocarbon needed the amount at the start. Here nobody knows how much uranium there was. Do we need to?

::: derivation der:old-daughter-to-mother (The age from a ratio) {lean="none: algebra with a model of decay"}
Let $M$ be the number of mothers now and $D$ the number of daughters now. Each daughter was once a mother. If nothing got out, the number at the start was
$$ N_0 = M + D . $$
From the law of decay, $M = N_0\,\mathrm e^{-\lambda t}$. So
$$ \frac{M+D}{M} = \mathrm e^{\lambda t}, \qquad\text{and with it}\qquad 1+\frac DM = \mathrm e^{\lambda t} . $$
Take the logarithm:
$$ t = \frac1\lambda\,\ln\!\left(1+\frac DM\right) . $$ {#eq:old-daughter-to-mother}
The unknown start has gone out. Both numbers can be counted today, in the same crystal.
:::

Check it with a simple case. When as many daughters as mothers are there, $D/M = 1$, and $t = \ln 2/\lambda$. That is one half-life, as it should be. *The daughter remembers what the mother has forgotten.*

## Two clocks with one door {#sec:old-two-clocks-one-door}

Uranium comes in two kinds, and each has its own chain.

| Mother | Last daughter | Half-life |
| :--- | :--- | ---: |
| uranium-238 | lead-206 | 4,468 million years |
| uranium-235 | lead-207 | 704 million years |

Both kinds are in each zircon, for the crystal cannot tell them apart. So there are two hourglasses side by side, a slow one and a fast one. They were turned over at the same moment.

::: figure fig:old-two-hourglasses {fig=p10-07-two-hourglasses width=1}
The number of daughters for each mother, for both clocks, against the time since the crystal grew. The left axis is for the slow clock and the right one for the fast clock. A model.
:::

::: example ex:old-zircon (One crystal, two ages)
*The question.* In an invented zircon there are 0.500 atoms of lead-206 for each atom of uranium-238, and 12.11 atoms of lead-207 for each atom of uranium-235. How old is it?

*The slow clock.* $\tau = 4468/\ln 2 = 6446$ million years, so $t = 6446\ln 1.500 = 2614$ million years.

*The fast clock.* $\tau = 704/\ln 2 = 1015.7$ million years, so $t = 1015.7\ln 13.11 = 2614$ million years.

*Look back.* The ratios have nothing in common. One is a half, the other is twelve. The two half-lives were measured in laboratories, one apart from the other. Yet the same age comes out twice. *A crystal that has lost something could hardly do this by accident.*
:::

And if it has lost something? Uranium throws out alpha particles, and each of them damages the lattice a little. After a long time an old zircon is full of small wounds, and lead does not sit well in it. Heat, water or a crack can let some of it out. Say a tenth of all lead leaves today. It is a tenth of both kinds, since chemistry hardly sees a difference between lead-206 and lead-207. The ratios are then 0.450 and 10.90, and the clocks say 2,395 and 2,515 million years.

*They do not agree, and that is the good news.* One clock with a hole tells a lie, and you do not notice. Two clocks of different speed with the same hole tell two different lies. You see at once that something is wrong.

## The line of agreement {#sec:old-line-of-agreement}

It pays to draw both ratios in one figure. Take the ratio of the fast clock to the right and that of the slow clock upward. For each age there is one point, and all the points together form a curve. It is called the *concordia*, from the Latin word for agreement.

::: figure fig:old-line-of-agreement {fig=p10-07-line-of-agreement width=1 interactive=old-line-of-agreement}
Both ratios in one figure. A crystal that lost nothing lies on the curve, at its age in thousand million years. A crystal that lost lead lies below it. On screen a slider lets lead out. A model.
:::

Now lead gets lost. If a third goes out, both ratios fall by a third. The point moves straight toward the corner where both are zero. It leaves the curve and comes to lie below it.

This gives you a gift. *The direction of the straight line is not changed by the loss.* So draw a line from the corner through your bad point and go on until it meets the curve. There stands the true age, in spite of the loss. It works if the lead went out a short time ago, all at once. After an old loss the clocks have gone on running, and the line starts from another point of the curve, at the time of the loss. Several crystals of one rock that lost different parts lie on one straight line. Its upper end is the birth of the crystals [@wikipediauraniumlead2026]. How one works with it is told in Volume E10.

A chemist can also help the crystal beforehand. The damaged parts dissolve more easily than the sound ones. So the laboratory takes away the bad skin and measures only what is left. A piece that has kept its lead gives two clocks that agree.

::: check chk:clocks-in-a-crystal
1. Four crystals are drawn in @fig:old-check-agree-or-not. Which of them can you trust, and what are their ages? Which lost lead? One does something that a loss of lead cannot explain. Which one, and what could have happened?
2. In a zircon the ratio of lead-206 to uranium-238 is 1. How old is it by this clock? Why do you know at once that something is wrong?
3. Why do two clocks with two *different* doors, for example uranium in a zircon and potassium in a mica of the same granite, tell even more than two in one crystal?
:::

::: figure fig:old-check-agree-or-not {fig=p10-07-check-agree-or-not width=1}
Four invented crystals W, X, Y and Z, and the line of agreement.
:::
