---
title: Reading the Rate Backwards
---

Now to the curve of the opening. We will derive it, and it takes four lines. Then we turn it round and use it as a witness.

## One that waits, one that works {#sec:hyg-waits-works}

::: law law:hyg-rate-with-phosphine (The speed when a part has to leave) {evidence=lab:hyg-more-is-less lean="none: a result for a model, with its derivation in the text"}
Let a complex W wait with a phosphine P, and let A be what is left when P has gone. The two change into each other quickly, with $K = [\mathrm{A}][\mathrm{P}]/[\mathrm{W}]$. Only A makes product, with the rate constant $k$. Then

$$\text{rate} = \frac{k\,[\mathrm{Rh}]}{1 + [\mathrm{P}]/K}$$ {#eq:hyg-rate}

where $[\mathrm{Rh}]$ is all the rhodium in the flask and $[\mathrm{P}]$ the free phosphine.

*Where it stops.* The law needs a fast exchange, only these two forms, and one phosphine that leaves. A pair of two metals beside the road changes it.
:::

::: derivation der:hyg-rate-with-phosphine (Who has a phosphine, and who has none) {lean="none: the four lines are given in full"}
All rhodium is in one of the two forms:
$$[\mathrm{Rh}] = [\mathrm{W}] + [\mathrm{A}].$$

The fast exchange ties the two together, so $[\mathrm{W}] = [\mathrm{A}][\mathrm{P}]/K$. Put this in:
$$[\mathrm{Rh}] = [\mathrm{A}]\left(1 + \frac{[\mathrm{P}]}{K}\right).$$

So the share that can work is
$$\frac{[\mathrm{A}]}{[\mathrm{Rh}]} = \frac{1}{1 + [\mathrm{P}]/K}.$$

Only A makes product, and it does so with the rate $k[\mathrm{A}]$. This is @eq:hyg-rate.
:::

Read the law at its two ends (@sec:nev-two-ends). Let the free phosphine be far below $K$. Then the bracket is 1, all metal works, and a little more phosphine changes nothing. Let it be far above $K$. Then the 1 does not matter, and

$$\text{rate} \approx \frac{k\,K\,[\mathrm{Rh}]}{[\mathrm{P}]}.$$

Twice the phosphine, half the speed. The exponent of $[\mathrm{P}]$ is −1. This is **an order of minus one**, and you now know what it says: before the slow step *one phosphine has to go*.

::: figure fig:hyg-slide {fig=i3-10-more-phosphine-less-speed width=1 interactive=more-phosphine-less-speed}
On the left the speed, on the right the share of the metal that waits and the share that works. In the moving picture you add phosphine. Computed from @eq:hyg-rate.
:::

Is the curve of the opening seen in a real flask? That more phosphine slows this reaction down is known. But a real curve can first go *up*. A trace of free phosphine keeps two rhodium atoms from closing up into a pair, and this helps [@orocarmona2007]. We did not find a measured curve that we may print. So we say "computed" each time.

## The answer to your prediction {#sec:hyg-prediction}

::: example ex:hyg-one-in-ten-thousand (One in ten thousand)
*The question.* 9999 of 10,000 rhodium atoms have three phosphines, and each of them takes hydrogen at the rate 1. One has two, and it takes hydrogen at the rate 10,000. Who does more?

*Count.* The many do $9999 \times 1 \approx 10\,000$. The one does $1 \times 10\,000 = 10\,000$. It is a draw!

*Now add phosphine,* until the free phosphine is twice as much. The share of the rare one falls to half, because it is far below 1. It does 5000 now. The many still do 10,000. The sum goes from 20,000 to 15,000.

*Look back.* Two things are worth keeping. A single species in ten thousand, which no usual spectrum shows, can carry half of the work. And with much phosphine the slow road is all that is left. Then the curve does not go to zero. It levels off.
:::

What did you write to the third question? A machine that needs one part in a hundred sees 9999 idle atoms and reports: "Here is your catalyst."

::: example ex:hyg-ten-thousand-times (Ten thousand times, in energy)
*The question.* How much lower is the wall for the complex with two phosphines, if it is ten thousand times as fast at 25 °C?

*Compute.* A factor $f$ in the speed is a difference of $RT \ln f$ in the height (@sec:pas-same-height). So
$$2.479 \times \ln 10^4 = 2.479 \times 9.21 = 22.8\ \mathrm{kJ/mol}.$$

*And the price?* To be one in ten thousand means that the rare form stands 22.8 kJ/mol higher than the common one, at this amount of free phosphine. The rare form gains at the pass just what it paid at the door. That is the draw, seen as a map.

*Look back.* Each factor of ten is 5.7 kJ/mol at 25 °C. It is a number worth knowing by heart.
:::

## Straighten the curve {#sec:hyg-straight}

A curve that falls is hard to judge by eye. Turn @eq:hyg-rate over:

$$\frac{1}{\text{rate}} = \frac{1}{k[\mathrm{Rh}]} + \frac{[\mathrm{P}]}{k K [\mathrm{Rh}]}$$ {#eq:hyg-straight}

Now it is a straight line in $[\mathrm{P}]$. Where the line meets the upright axis, there is no free phosphine, and all the metal works. The slope divided by this value is $1/K$.

::: figure fig:hyg-straight {fig=i3-10-straight-in-another-way width=1}
The same curve, and one divided by the speed. The dots are computed with small errors. The line goes on to the left and meets the axis at $-K$.
:::

Look at the place where the line meets the axis. If nearly all metal waits, this value is tiny against the others, and a small error of the points makes it uncertain. Then you know $kK$ well, and neither $k$ nor $K$ by itself. It is an honest result: "one phosphine leaves, and its door constant is below this and that."

## What the order says, in one sentence {#sec:hyg-one-sentence}

There is a rule behind all this, and it holds far beyond hydrogen.

> The orders tell what has to come to the *waiting* species, and what has to leave it, until the highest pass is reached.

- Order 1 in something: one of it has to come.
- Order −1: one of it has to leave.
- Order 0: it does not matter. Either the waiting species *already has it*, or it comes only *after* the pass.

So take two flasks with the same wheel. In flask one $\ce{RhClL3}$ waits, and hydrogen is slow to add. The road from there to the pass is: L goes, $\ce{H2}$ comes. The orders are −1 in phosphine, 1 in hydrogen, 0 in the alkene. In flask two $\ce{RhH2ClL3}$ waits, and the slow step is that hydrogen goes over to the alkene. The road is: L goes, S comes. The orders are −1 in phosphine, *0 in hydrogen*, 1 in the alkene. The wheel is the same, and the law is not.

The red complex with cyclohexene and enough hydrogen is flask two, as far as one knows [@orocarmona2007; @watsonhydrogenation2013]. If you double the pressure of hydrogen there, little changes. Somebody who reads carelessly would say: "Then hydrogen has nothing to do with it."

::: figure fig:hyg-tests {fig=i3-10-three-tests-one-step width=1}
Tests, what comes out, and what one may conclude. The last column is the one to read twice.
:::

## A line of phosphines {#sec:hyg-line-of-phosphines}

::: example ex:hyg-slope-of-the-phosphines (More electrons, more speed)
Put a group on each of the three rings of the phosphine, opposite phosphorus. The relative speeds for cyclohexene are 1.8 with chlorine, 41 with hydrogen, 86 with $\ce{CH3}$ and 100 with $\ce{OCH3}$ [@orocarmona2007]. The constants $\sigma$ of the groups are 0.23, 0, −0.17 and −0.27 (@eq:ham-equation). What is the slope?

*Logarithms.* 0.26, 1.61, 1.93, 2.00.

*The best line* through the four points has the slope $\rho = -3.5$. There are three rings on each phosphine, so it is −1.2 for each ring.

*What it means.* The sign is negative: groups that push electrons make the reaction faster (@sec:ham-read-the-slope). The metal must be rich.

*Look back.* Four points and a line that misses them by up to a factor of two: that is a trend and not a law. And it has an end. Phosphines with $\ce{C2H5}$ groups push still more, and their complexes hardly work at all [@orocarmona2007]. A phosphine that holds on too well does not leave. We say this as the likely reason. The four points cannot show it.
:::

::: figure fig:hyg-phosphines {fig=i3-10-line-of-the-phosphines width=1}
The logarithm of the relative speed against the constant of the group. The line is the best one through the four points.
:::

## Fewer groups go first {#sec:hyg-fewer-groups}

And the alkene? In one table the rate constants at 25 °C, all in the same unit, are 32 for cyclohexene, 30 for an alkene with one group, 27 with two groups at one end, 10 for the *cis* form, 2 for the *trans* form and 0.6 for a ring with three groups. An alkene with four groups did not react at all [@watsonhydrogenation2013].

::: figure fig:hyg-alkenes {fig=i3-10-alkenes-in-order width=1}
Rate constants for six kinds of alkene with the red complex, on a ladder of factors of ten. R is a chain of carbon atoms.
:::

From the first to the last it is a factor of 50, or 9.9 kJ/mol. Cyclohexene has two groups and still stands first. In a ring the two groups are tied back, and we take this as the likely reason. What do the slow ones have in common? Room, or the want of it. The alkene has to lie down between two large phosphines, and each group on it is in the way. A chemist can use this. If a molecule has two double bonds, one with few groups and one with many, hydrogen goes to the first one, and the second stays.

But do not say "the smaller, the faster". Ethene has no groups at all, and it is slow [@watsonhydrogenation2013]. It sits down so firmly on $\ce{RhClL2}$ that hydrogen gets no place. The complex with ethene is a guest beside the road. Here you see the same thing for the third time: what holds too well, waits.

::: figure fig:hyg-styrene {fig=i3-10-styrene-has-a-second-road width=1}
A case where one wheel is not enough. With styrene, the alkene that has a benzene ring as its group, a second road was found that needs two styrene molecules on the metal [@orocarmona2007].
:::

::: check chk:hyg-order-of-minus-one
@fig:hyg-check-order has three curves of the speed against something that was added.

1. Which one is an order of minus one? Look at the numbers and not at the shape.
2. Which curve says that something has to come?
3. Which one says that the waiting species has it already?

::: figure fig:hyg-check-order {fig=i3-10-check-order-of-minus-one width=1}
Three times the speed for one, two and four parts of three different things.
:::
:::
