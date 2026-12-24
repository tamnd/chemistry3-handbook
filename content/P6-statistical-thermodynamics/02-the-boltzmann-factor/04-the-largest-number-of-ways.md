---
title: The largest number of ways
---

The store was a comfortable helper. But what if there is none? Take a closed crowd of molecules with a fixed energy. Which distribution has the most ways? Chapter 1 said that this one is enough (@sec:thr-largest-term). If our picture is right, we must find the same factor again, and this time nobody pays.

We climb to the top of $W$ without a formula for the top. We make a small move, and look if $W$ grows.

## Two molecules move {#sec:bol-two-moves}

Take the ladder 0, 1, 2 with equal steps. A single molecule cannot move, because the energy is fixed. But two can. One goes up from level 1 to level 2, and another one goes down from level 1 to level 0. The energy is the same as before (@fig:bol-move-two).

::: figure fig:bol-move-two {fig=p6-02-move-two-molecules width=1}
Two molecules leave the middle level. One goes up and the other goes down, so the energy stays. The number of ways changes by a factor that you can read from the three numbers.
:::

::: derivation der:bol-two-moves (The top for three equal steps) {lean="none: the exact quotient is in step 1, and the limit of a large crowd is taken in step 2"}
1. The two molecules leave the level with $n_1$. By @eq:thr-one-move, used twice, the number of ways changes by the factor
$$ \frac{n_1(n_1-1)}{(n_0+1)(n_2+1)}. $$
2. If this is larger than one, the move finds more ways, so we were not at the top. If it is smaller than one, the move back finds more ways. At the top neither of them does, and for large numbers this means
$$ n_1^2 = n_0\,n_2. $$ {#eq:bol-two-moves}
3. Divide by $n_0n_1$:
$$ \frac{n_1}{n_0} = \frac{n_2}{n_1}. $$
The same factor for the first step and for the second one.
:::

No store, no temperature, no exponential, and there is the law of equal shares. It came from the question whether a small exchange opens more ways.

::: example ex:bol-climb (Thirty molecules climb)
Put 30 molecules with 30 units on the ladder 0, 1, 2. Start with all of them on level 1. That has one way. The first move gives the distribution 1, 28, 1 and the factor $30\times29/(1\times1) = 870$. The next one gives $28\times27/(2\times2) = 189$, then $26\times25/(3\times3) = 72$. The factors fall: 34.5, 18.5, 10.6 and so on.

When does it end? At 9, 12, 9 the factor is $12\times11/(10\times10) = 1.32$, so one move more is good. At 10, 10, 10 it is $10\times9/(11\times11) = 0.74$. Stop. The top is 10, 10, 10, and $10^2 = 10\times10$.

*Look back.* Three equal levels at the top? Yes, for this energy. The mean is one unit, which is the middle of the ladder. This is as hot as the ladder 0, 1, 2 can be in a store.
:::

## The ladder with a gap {#sec:bol-gap-top}

Now the levels 0, 1 and 3. Which exchange keeps the energy? One molecule goes from 1 to 3 and needs two units. Two others go from 1 to 0 and give one unit each. So three molecules leave the level 1, and the condition for the top is
$$ n_1^3 = n_0^2\,n_3. $$

It looks different from @eq:bol-two-moves. But write $x$ for the share of one unit. With $n_1 = x\,n_0$ and $n_3 = x^3n_0$ both sides are $x^3n_0^3$. The condition is the Boltzmann distribution in another coat.

::: figure fig:bol-climb {fig=p6-02-climb-to-the-top width=1}
Three hundred molecules with 300 units on the levels 0, 1 and 3. Left: the logarithm of the ways of each distribution, with a flat top at 130, 105 and 65 molecules. Right: the factor by which one more exchange changes the ways.
:::

In @fig:bol-climb the top is at 130, 105 and 65 molecules. The share for one unit is $105/130 = 0.81$ from the first step and $\sqrt{65/105} = 0.79$ from the second. The full count of the section before gave 0.7937 for a crowd without end. Two roads, one factor.

On the right side of @fig:bol-climb the factor passes through one. At the top a small exchange costs nothing and brings nothing. You know this from P3. At the lowest Gibbs energy a small step of a reaction changes nothing either, and the reaction rests.

## A straight line, and its slope {#sec:bol-slope}

Take any three levels of any ladder, and exchange molecules so that the energy stays. At the top this must bring nothing. When you write the conditions with logarithms, they all say one thing: the points $\ln n_i$ against $\varepsilon_i$ lie on a *straight line*. A point above the line would be too full, and an exchange with its neighbours would find more ways.

A straight line has a slope. What is it? The exchanges cannot tell, since they never change the energy. So change it. Lift one molecule from state $i$ to state $j$, and bring the energy from outside.

::: derivation der:bol-one-lift (The slope of the line) {lean="none: a small change at a maximum, with a large crowd"}
1. By @eq:thr-one-move the lift changes the ways by the factor $n_i/(n_j+1)$. For large numbers the logarithm grows by
$$ \ln n_i - \ln n_j. $$
2. The energy of the crowd grew by $\varepsilon_j - \varepsilon_i$. By @eq:bol-temperature the logarithm of the ways then grows by
$$ \frac{\varepsilon_j - \varepsilon_i}{kT}. $$
3. At the top an exchange brings nothing. So it makes no difference which molecule was lifted, and both expressions are the same number:
$$ \ln n_i - \ln n_j = \frac{\varepsilon_j - \varepsilon_i}{kT}. $$
This is @eq:bol-ratio.
:::

::: figure fig:bol-two-roads {fig=p6-02-two-roads-one-factor width=1}
Two roads to the Boltzmann factor. On the first one a store pays for one molecule. On the second one a closed crowd looks for the distribution with the most ways.
:::

Why two roads? @fig:bol-two-roads shows that they start in different places. The road with the store is exact for *one* molecule, or for one large thing such as a protein, if only the store is large. The road over the top needs a large *crowd* of equal molecules and no store at all. Most samples have both. When you are not sure about one of them, try the other.

::: check chk:bol-is-it-the-top
@fig:bol-check-top shows three distributions on the ladder 0, 1, 2. Test each with one exchange. Which one is at the top for its energy?
:::

::: figure fig:bol-check-top {fig=p6-02-check-is-it-the-top width=1}
Three distributions on a ladder with equal steps. One of them has the most ways for its energy.
:::
