---
title: Half Full and Nearly Full
---

Molecules land and molecules leave, all the time. *So why does the number on the surface stand still?*

## Two crowds, one number {#sec:sts-two-crowds}

Look at one board of 36 seats at two moments (@fig:sts-same-share). Each time 12 are taken. Now compare the seats one by one. Only three of them are taken in both pictures.

::: figure fig:sts-same-share {fig=p8-05-same-share-other-molecules width=1}
Two moments of one surface. The number is the same, and the faces are other ones. A balance under the solid shows no change.
:::

It is like a café at noon. A third of the chairs is taken for an hour, and still nobody has sat there for the whole hour. The share stands still because as many come as go. This is an equilibrium, and it is a busy one.

## Two rates cross {#sec:sts-two-rates}

Now we put this into two lines. The number of molecules that come to a seat in a second goes up with the pressure. Only an empty seat can take one. So the landings, counted per seat, are $k_\mathrm{on}\,p\,(1-\theta)$. To leave, somebody must sit there first, so the leavings are $k_\mathrm{off}\,\theta$ with $k_\mathrm{off} = 1/\tau$.

::: figure fig:sts-two-rates {fig=p8-05-two-rates-cross width=1}
Landing gets rarer when the surface fills, and leaving gets more frequent. The two lines must cross, and they cross once. With half the pressure the crossing moves to the left, but not half the way.
:::

::: derivation der:sts-langmuir (The law from two rates) {lean="none: two lines that cross, solved for the share"}
At rest the two are equal:
$$ k_\mathrm{on}\,p\,(1-\theta) = k_\mathrm{off}\,\theta. $$ {#eq:sts-balance}
Divide by $k_\mathrm{off}$ and by $1-\theta$, and write $K = k_\mathrm{on}/k_\mathrm{off}$:
$$ \frac{\theta}{1-\theta} = Kp. $$ {#eq:sts-odds}
On the left stands "taken seats for each empty one". This is the simplest form of the law, and it is the one to remember. Solve it for $\theta$ and you have the usual form.
:::

::: law law:sts-langmuir (The law of Langmuir) {evidence=lab:sts-butane-three-ways lean="none: derived from the balance of two rates, with four assumptions about the surface"}
On a surface whose seats are all alike, with one molecule at most on each seat and no force between neighbours, the share of the taken seats at rest is
$$ \theta = \frac{Kp}{1+Kp}. $$ {#eq:sts-langmuir}
$K$ belongs to the pair of solid and gas and to the temperature. Its unit is one over a pressure. The curve of $\theta$ against $p$ at one temperature is the **Langmuir isotherm**.
:::

Langmuir himself was careful. In his Nobel lecture he says that the simple law holds with reasonable accuracy in a surprisingly large number of cases. He adds that nobody should look upon it as a general equation [@langmuir1932].

In @fig:sts-sliders you set the pressure and the temperature. Then move the third slider, the moment, and watch single seats.

::: figure fig:sts-sliders {fig=p8-05-seats-with-sliders width=1 interactive=seats-with-sliders}
A board of 100 seats at three pressures. In the reader you move pressure, temperature and moment. Seats that were taken a moment ago have their own mark. The gas is a model with a hold of 30 kJ/mol.
:::

## Half, and what comes after {#sec:sts-half}

Two simple cases are in the law. When $Kp$ is small, the 1 below the line wins, and $\theta \approx Kp$. Twice the pressure gives twice the molecules. When $Kp$ is large, $\theta$ goes to 1, and more pressure gives next to nothing. Between the two is a point that you can read from each curve.

::: theorem thm:sts-half-full (Half full) {lean="none: put one half into the law"}
A surface that follows @law:sts-langmuir is half full at the pressure $p = 1/K$.
:::

Put $Kp = 1$ into @eq:sts-odds: one taken seat for each empty one. So $1/K$ is a pressure with a meaning. A solid with a strong hold has a large $K$ and is half full at a low pressure (@fig:sts-three-k). An enzyme has the same law, and there the half stands at $K_\mathrm{M}$ (@eq:hel-theta).

::: figure fig:sts-three-k {fig=p8-05-three-k-three-curves width=1}
Three solids, or one solid with three gases. All curves have the same shape. They differ only in the pressure at which they are half full.
:::

::: example ex:sts-share (How far is nearly full?)
*Question.* $K = 1$ per bar. What share is taken at 0.1, 1, 2, 9 and 99 bar?

*Work.* In @eq:sts-langmuir $Kp$ is 0.1, 1, 2, 9 and 99:

| Pressure, bar | 0.1 | 1 | 2 | 9 | 99 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Taken seats for each empty one | 0.1 | 1 | 2 | 9 | 99 |
| Share, percent | 9 | 50 | 67 | 90 | 99 |

*What it means.* From 50 to 90 percent you need nine times the pressure. From 90 to 99 percent you need eleven times more. No pressure gives 100 percent.
:::

And this is the answer to the forecast. At 1 bar one seat is taken for each empty one. At 2 bar there are two for each empty one, so two of three seats are taken (@fig:sts-check-two-bar). Whoever said "all" thought of a glass that is filled with water, where twice a half is a whole. But the second portion of gas finds only half of the seats empty.

::: figure fig:sts-check-two-bar {fig=p8-05-check-two-bar width=1}
The answer to the forecast. At 1 bar the share is 1/2, at 2 bar it is 2/3 and at 3 bar it is 3/4. At 9 bar it is 9/10.
:::

## The same law without a clock {#sec:sts-count}

Here is a doubt. We spoke of rates, of sticking and of leaving. Yet the result is an equilibrium, and an equilibrium does not care how one gets there. So the law must also come out when we only *count*.

Take $M$ seats and $N$ molecules on them. In how many ways can they sit? For three on six seats there are 20 (@fig:sts-ways).

::: figure fig:sts-ways {fig=p8-05-count-the-ways width=1}
All ways to put three equal molecules on six seats. Each row is one way.
:::

::: derivation der:sts-counting (The law from counting) {lean="none: the ratio of two binomial numbers"}
*One more molecule.* Start with $N$ on the surface. A new one can take any of the $M-N$ empty seats. Then $N+1$ molecules sit there. Each of them could be the one that came last, so we have counted each picture $N+1$ times. Hence
$$ \frac{W(N+1)}{W(N)} = \frac{M-N}{N+1} \approx \frac{1-\theta}{\theta}. $$ {#eq:sts-ways}

*The price of leaving the gas.* A molecule that sits down wins the energy $q$. But it gives up the wide space of the gas. The more gas there is in this space, the less it loses. In an ideal gas this factor goes up with $p$ in proportion. We put all the rest into one number $K$ that depends on the temperature only.

*At rest* one molecule more or less makes no difference to the chances. So $Kp\,(1-\theta)/\theta = 1$. This is @eq:sts-odds once more.
:::

No rate is in it, and no sticking share. So the law does not depend on how a molecule lands. It depends on the *seats*: how many there are, and that each takes one. For six seats and three molecules the exact ratio is 3/4 and not 1. For $10^{20}$ seats nobody can see the difference. In Exercise @exr:sts-sum-over-states you do the sum in full, with the tools of P6.

## What each assumption costs {#sec:sts-four}

Four sentences are in the law. Each of them can be wrong, and each error has its own mark in the data (@fig:sts-four-assumptions).

::: figure fig:sts-four-assumptions {fig=p8-05-four-assumptions width=1}
The four assumptions. Below each one stands where it breaks.
:::

1. *One seat, one guest.* When a gas is near the point where it becomes a liquid, a second layer comes on top. The curve does not get flat. It goes on. This is Chapter 6.
2. *All seats alike.* A real solid has flat places, steps and narrow holes. The best seats go first. The curve begins steep and then climbs for a long time (@sec:sts-strong-first).
3. *No talk at the side.* If neighbours like each other, a full place makes the next one better, and the curve begins flat and then bends *up*. If they hinder each other, the curve gets flat too early.
4. *Both ways, in balance.* With a hold of 120 kJ/mol nobody leaves on the day of the measurement. Then the amount depends on the history, and there is no equilibrium that a law could describe.

::: check chk:sts-half
1. A gas on a solid is half full at 0.4 bar. What is $K$? What share is taken at 1.6 bar?
2. Somebody measures a share of 0.80 at 2 bar. Which pressure gives 0.90?
3. A seat is twice as large as we thought, so it is hit twice as often. Does the *shape* of the curve change?
4. Which of the four assumptions is in doubt when a curve begins flat and then bends up?
:::
