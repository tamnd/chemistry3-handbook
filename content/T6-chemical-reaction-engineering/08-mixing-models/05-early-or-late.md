---
title: Early or late
---

At a dance fifty couples are to be formed. Anna's plan is to let everybody into one hall at once. Bashir lets the guests wait in a crowded corridor first, and opens the large hall later. Each guest spends the same time at the party in both plans. Are there as many couples at the end? You feel that there are not. In the crowded corridor people meet more often. What counts is not only how long you stay, but *with whom, and when*.

## The tank and the tube once more {#sec:mdl-tank-and-tube-again}

Here is the solution of the opening question. Put a tank and a tube in a row, each with the space time $\tau$. You can build this in two ways, the tank first or the tube first. Then ask for the curve. In the tube each molecule spends exactly $\tau$. In the tank it spends a time by chance. The sum of the two does not depend on which came first. So both vessels have one curve: nothing until $\tau$, and then an exponential (@fig:mdl-early-or-late). No tracer test can tell them apart.

::: figure fig:mdl-early-or-late {fig=t6-08-early-or-late width=1}
A tank before a tube, and a tank behind a tube. The curve at the outlet is the same. The place where the liquid is mixed is not.
:::

::: example ex:mdl-order-of-two (The order of two vessels)
*What we know.* A second-order reaction with $kc_0\tau = 1$ in each of the two vessels. We write $y$ for the share of A that is left. A tank obeys $y_\mathrm{in} - y = y^2$, and a tube gives $y = y_\mathrm{in}/(1+y_\mathrm{in})$.

*Tank first.* From $1-y = y^2$ we get $y = 0.618$. The tube makes $0.618/1.618 = 0.382$ of it. So $X = 0.618$.

*Tube first.* It leaves $1/2$. Then the tank: $0.5-y = y^2$, and $y = 0.366$. So $X = 0.634$.

*First order,* with $k\tau = 1$ in each: $\tfrac12\times\mathrm{e}^{-1} = 0.184$ is left in both cases. $X = 0.816$ both ways.

*Look back.* One curve and two conversions! The difference is small, 0.016, but it is no error of measurement. The right answer of the opening question is the second one. The size of the vessels has nothing to do with it.
:::

Why is the tube better as the first? The rate goes with the *square* of the concentration. At the inlet A is dense, and there a second-order reaction is fast. In a tube the liquid stays dense at first, and it reacts at full speed. A tank thins it at once with liquid that has reacted already, and the rate falls to a quarter when the concentration halves. A textbook does the same with a tank four times as large as the tube, and it finds two different outlets as well [@davis2003].

## Who meets whom {#sec:mdl-who-meets-whom}

For first order the question *with whom* never comes up. A molecule of A decides by itself, as in @der:mdl-sum-over-ages. This gives a rule that you can lean on.

::: proposition prop:mdl-first-order-needs-only-the-curve (First order needs only the curve) {lean="none: the argument is a sentence on single molecules, given in the text"}
If each molecule of A reacts with the same constant chance $k$ in each unit of time wherever it is in the vessel, then the conversion depends on $k$ and on $E(t)$ only. How and when the molecules mix has no influence.
:::

The reason is short. The chance of one molecule to survive is $\mathrm{e}^{-kt}$, and only its own time $t$ is in it. Take the mean over all molecules, and you have @eq:mdl-sum. Nowhere did we ask who its neighbours were. Look at the words *the same constant chance wherever it is*. If one corner of the vessel is warmer, $k$ is larger there, and the rule is gone. A curve says how long, and not where.

For any other order you must know more. Two extremes are easy to state.

- **As late as possible.** The bags stay closed up to the outlet. This is segregated flow (@def:mdl-segregated-flow), and the sum over the bags is exact for each order.
- **As early as possible.** Molecules that will leave together are mixed as soon as the curve allows it.

::: figure fig:mdl-mixed-or-in-bags {fig=t6-08-mixed-or-in-bags width=1}
A second-order reaction in a vessel with the curve of an ideal tank. It gives more when the bags stay closed. The tube stands above both.
:::

::: example ex:mdl-second-order (A tank with closed bags)
*What we know.* A vessel with the curve of an ideal tank, and a second-order reaction with $kc_0\tau = 2$.

*All mixed at once.* This is the stirred tank of Chapter 1: $1-y = 2y^2$, so $y = 0.500$ and $X = 0.500$ (@ex:tnk-second-order).

*Closed bags.* A bag with the time $t$ keeps $1/(1+kc_0t)$. The sum over the exponential curve, done on a computer, leaves 0.461. So $X = 0.539$.

*The tube* gives $2/3$. With $kc_0\tau = 10$ the three are 0.730, 0.799 and 0.909.

*Look back.* The curve is the same for the first two. The stirred tank has mixed the bags, the other vessel has not, and this is worth four to seven points in a hundred.
:::

## The two limits for a measured curve {#sec:mdl-two-limits}

For the pulse of ten rows you can compute both limits by hand. Take second order with $kc_0 = \qty{0.6}{min^{-1}}$.

*Late.* Take the table of @fig:mdl-sum-in-a-table and put $1/(1+0.6\,t)$ in place of $\mathrm{e}^{-0.6t}$. The sum is 0.378.

*Early.* Sort the molecules by the minutes that they *still have to go*. Those with eight minutes to go start by themselves. After one minute they have seven to go, and now the fresh ones with seven to go join them. Mix, let them react for one minute, and go to the next row:

| Minutes to go | Joins | Stream | A before the minute | A after it |
| --: | --: | --: | --: | --: |
| 8 | 0.025 | 0.025 | 1.000 | 0.625 |
| 7 | 0.050 | 0.075 | 0.875 | 0.574 |
| 6 | 0.075 | 0.150 | 0.787 | 0.535 |
| 5 | 0.100 | 0.250 | 0.721 | 0.503 |
| 4 | 0.150 | 0.400 | 0.689 | 0.488 |
| 3 | 0.200 | 0.600 | 0.658 | 0.472 |
| 2 | 0.250 | 0.850 | 0.627 | 0.456 |
| 1 | 0.150 | 1.000 | 0.537 | 0.406 |

The row for seven minutes shows how it goes. The stream of 0.025 brings the strength 0.625, and 0.050 come in fresh. Mixed, they have $(0.025\times0.625+0.050\times1)/0.075 = 0.875$. One minute of the reaction leaves $0.875/(1+0.6\times0.875) = 0.574$.

So 0.378 is left if the mixing is late and 0.406 if it is early. The conversion lies between 0.594 and 0.622. The real vessel lies somewhere between the two, and you know that without one look inside. Do the same table with first order, and both ways give 0.212, the number of @ex:mdl-ten-bags. It is a good test of your arithmetic.

::: figure fig:mdl-order-decides {fig=t6-08-order-decides width=1}
Tank with everything mixed against tank with closed bags, for three orders. Above order one the closed bags win, below it they lose, and at one they are equal.
:::

Below order one all is turned round. Then the rate falls more slowly than the concentration, and thin liquid works better than its share. With order one half and one chance, the mixed tank gives 0.618 and the bags give 0.568. An order below one is no curiosity. On a surface that is nearly full of A the rate hardly depends on A at all.

How much does all this matter? In our examples it is worth between two and seven points in a hundred. For thin liquids that a stirrer moves well the tank is close to *early*. For a syrup, or for a liquid that is spread as drops in another one, it can be close to *late*. When two reactions compete for A, the mixing can also decide what you get, and not only how much. Chapter 3 shows for tanks and tubes why the level of A decides there (@sec:sel-level-decides).

::: figure fig:mdl-check-does-it-care {fig=t6-08-check-does-it-care width=1}
For the first question below. Four reactions, all in vessels with the same measured curve.
:::

::: check chk:early-or-late
1. For which reactions in @fig:mdl-check-does-it-care is the curve enough?
2. You have a tank and a tube of equal size and a reaction of order one half. Which one do you put first?
3. For second order the two limits of a vessel are 0.71 and 0.73. The buyer needs at least 0.70. Do you have to find out how the vessel mixes?
:::
