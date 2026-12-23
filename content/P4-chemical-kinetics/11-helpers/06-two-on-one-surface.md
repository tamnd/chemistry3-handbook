---
title: Two on one surface
---

So far more was never worse. More of S, more of the gas: the rate goes up, or it stays. Now we need *two* guests who must meet on the surface. And suddenly more can be much worse.

## Two that need two places {#sec:hel-two-places}

A and B land on the same places. They can react only when an A sits beside a B. @fig:hel-two-need-two-places has three pictures. Count the neighbours in each.

::: figure fig:hel-two-need-two-places {fig=p4-11-two-need-two-places width=1}
Two kinds of guests on 36 places, with the same amount of B in the gas. Left: little A. Middle: as much A as fits. Right: a lot of A. The marks show the pairs of neighbours that can react.
:::

In the right picture the surface is crowded, and nearly nothing happens. The A sit side by side with other A. B does not get in.

P2 has the derivation (@der:cat-two-guests). Each of the three, A, B and an empty place, has its share. Write $a = K_\mathrm{A}p_\mathrm{A}$ and $b = K_\mathrm{B}p_\mathrm{B}$.

::: law law:hel-two-on-one (Two guests on one surface) {lean="none: two filled shares multiplied, derived in P2"}
If A and B sit on the same kind of places and must be neighbours to react, then
$$ r = k\,\theta_\mathrm{A}\theta_\mathrm{B} = \frac{k\,ab}{(1 + a + b)^2}. $$ {#eq:hel-two-on-one}
For a fixed $b$ the rate is highest at $a = 1 + b$. More A than that makes the reaction slower.
:::

::: example ex:hel-two-on-one (More of A, less of the product)
Let B hold on weakly, so that $b$ is small beside 1. Then @eq:hel-two-on-one becomes $r = kb\,a/(1+a)^2$. What does A do?

| $a$ | $a/(1+a)^2$ | Compared with the top |
| --- | --- | --- |
| 0.1 | 0.083 | 33 percent |
| 0.5 | 0.222 | 89 percent |
| 1 | 0.250 | 100 percent |
| 2 | 0.222 | 89 percent |
| 10 | 0.083 | 33 percent |

*At small A* the rate goes with A, order one. *At much A* the square wins, and the rate goes as $1/a$, order *minus one*. Ten times too much is as bad as ten times too little.
:::

## A curve with a top {#sec:hel-a-top}

@fig:hel-too-much-of-one has the curve. Carbon dioxide and hydrogen on platinum at 1,000 °C behave in this way. With 100 mm of hydrogen the rate goes up with the carbon dioxide, reaches a top and falls again (page 219 of [@hinshelwood1929]).

::: figure fig:hel-too-much-of-one {fig=p4-11-too-much-of-one width=1}
The rate against the pressure of A, for three amounts of B. Each curve has a top, and the top moves to the right when there is more B. Computed from @eq:hel-two-on-one.
:::

How do you think about this in terms of time? The surface waits for the partner that is *missing*. When A is everywhere, each place spends its time with an A on it, and what is rare is a free place for B. So the way to more product is to take A away.

An order that changes its sign looks mad if you believe that a rate law is a list of things that help. It is not. It is an account of where the helper spends its time.

Exhaust pipes know this problem. A cold catalyst is covered with carbon monoxide, and oxygen cannot land. When it gets warm enough, the monoxide leaves, places get free, and then it starts all at once (@sec:cat-two-guests in P2). And some enzymes know it too. With too much S, a second S can sit in the way of the first. Then the curve of Section 4 has a top as well.

## A product that stays {#sec:hel-product-stays}

There is one guest that you did not invite: the product. If it leaves at once, good. If it likes the place, it stays, and it blocks it. Then the reaction slows down *because it runs*.

Nitrous oxide on platinum at 741 °C does this. It falls apart into nitrogen and oxygen, and the oxygen stays on the platinum. @fig:hel-product-that-stays has the run, 95 mm at the start.

::: figure fig:hel-product-that-stays {fig=p4-11-product-that-stays width=1}
Nitrous oxide on hot platinum. Points from [@hinshelwood1929], page 208. Dashed: how it would go on if the first point set the pace, with the order one. Full line: @eq:hel-product-brake with two constants.
:::

The first 10 mm take 315 seconds. With the order one, 60 mm would need 2,830 seconds. In truth they need 5,150. Something puts a foot on the brake, more and more. Give the product a share of the places. The nitrous oxide holds on weakly, and the oxygen strongly, so with $x$ for what is gone,
$$ r = \frac{k(a - x)}{1 + b\,x}. $$ {#eq:hel-product-brake}
Two constants, $k = \qty{4.15e-4}{s^{-1}}$ and $b$ = 0.033 per mm, put the line through all six points to within 4 percent. Half of the places are blocked when about 30 mm are gone. When 60 mm are gone, only a third of the platinum still works. (Here $a$ is the pressure at the start.)

You met this brake before. The hydrogen bromide of 1907 slowed its own reaction (@law:whl-1907), and the formula had a sum under the line too. There a product took hydrogen atoms out of the chain. Here it takes places. The formula does not tell you which.

*Before you believe a brake, you do one run more.* Put some product in at the *start*. If the product is the brake, the reaction is slow from the first minute. If the rate is as before, then the helper is dying, and that is another story (@sec:war-dying). This was done with ammonia on platinum at 1,138 °C. With 50, 75, 100 and 150 mm of hydrogen put in, 33, 27, 16 and 10 mm of the ammonia were gone after two minutes. Three times the hydrogen, a third of the ammonia: the order in the product is about minus one.

::: pitfall pit:hel-slows-because-dies (It slows down, so the catalyst is dying)
Three things make a curve go flat: the partners get used up, the product stays on the places, or the helper is spoiled. They look alike in one run. Two more runs tell them apart, one with product at the start, and one with fresh partners on the old helper.
:::

::: check chk:two-on-one-surface
1. Take $b$ = 1 in @eq:hel-two-on-one. At which $a$ is the rate highest? Compute the rate there, and at ten times as much.
2. What is the order in A far to the right of the top?
3. In @fig:hel-check-too-much you see four surfaces. Put them in the order of their rates. Count pairs, not guests.
4. A reaction slows down more than the order one allows. Name two causes, and the run that decides.
:::

::: figure fig:hel-check-too-much {fig=p4-11-check-too-much width=1}
For check question 3. Sixteen places, two kinds of guests.
:::
