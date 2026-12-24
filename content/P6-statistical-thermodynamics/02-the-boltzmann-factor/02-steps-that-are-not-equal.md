---
title: Steps that are not equal
---

Squares of paper are all alike, and so are the steps of our players. A molecule has other ladders. The levels of a turning molecule lie at 0, 2, 6 and 12 units (@law:vib-rotor). The levels of an electron in an atom look like a staircase after an earthquake. Does the same factor hold there?

Take the smallest ladder with a gap: the levels 0, 1 and 3, in some unit of energy. @fig:bol-ladder-with-a-gap puts it beside a ladder with equal steps.

::: figure fig:bol-ladder-with-a-gap {fig=p6-02-ladder-with-a-gap width=1}
Left: a ladder with equal steps. Right: the ladder of this section. A molecule can have 0, 1 or 3 units of energy, and it can never have 2.
:::

A molecule that takes energy must now take what the ladder offers. From 0 it can take one unit or three. From 1 it can take two. The question is what one *unit* of energy costs. Is the price the same on the lower step and on the upper one?

## Six molecules, seventy-six ways {#sec:bol-six}

Give six marked molecules six units of energy. Which distributions have this energy? Write them as three numbers: how many molecules are on the level 0, on 1 and on 3.

If nobody is on level 3, all six units are single ones, so all six molecules are on level 1. If one molecule has 3 units, three units are left, and three molecules have one each. If two molecules have 3 units, nothing is left. With three molecules on level 3 the energy would be 9, which is too much. @fig:bol-six-molecules has the three cases.

::: figure fig:bol-six-molecules {fig=p6-02-six-molecules-76-ways width=1}
Six molecules with six units of energy on the levels 0, 1 and 3. There are three distributions, with 1, 60 and 15 ways.
:::

::: example ex:bol-six-molecules (Every way of six molecules)
By @eq:thr-ways the three distributions have
$$ \frac{6!}{0!\,6!\,0!} = \qty{1}{}, \qquad \frac{6!}{2!\,3!\,1!} = \qty{60}{}, \qquad \frac{6!}{4!\,0!\,2!} = \qty{15}{} $$
ways, together 76. All 76 are equally likely. So the mean number of molecules on the lowest level is
$$ \frac{1\times0 + 60\times2 + 15\times4}{76} = \qty{2.37}{}. $$
In the same way you find 2.45 on the level 1 and 1.18 on the level 3.

*Look back.* Check the energy: $2.45\times1 + 1.18\times3 = 6.0$. And note that the level 1 is a little fuller than the level 0. A crowd of six is small, and here the fall is not yet to be seen.
:::

Six molecules are few, and 2.37, 2.45 and 1.18 have no pattern that anybody would call a law. Let the crowd grow, and keep one unit for each molecule. Ten molecules with ten units have four distributions, with 1, 360, 3150 and 840 ways. The means are 4.22, 3.67 and 2.11. Now they fall. For thirty molecules and more nobody wants to write the list, and a program with a loop does it.

## One share for one unit {#sec:bol-one-unit}

Compare two neighbours on the ladder. Level 1 lies one unit above level 0, so $n_1/n_0$ is what remains after *one* unit. Level 3 lies two units above level 1. If each unit costs the same share, then $n_3/n_1$ is that share multiplied twice, and its root is the share for one unit. @ex:bol-more-molecules tests this, and @fig:bol-share-for-one-unit draws the two columns of its table.

::: example ex:bol-more-molecules (Thirty, a hundred, a thousand)
Each crowd has one unit of energy for each molecule. The program counted every distribution.

| Molecules | From the first step, $n_1/n_0$ | From the second step, $\sqrt{n_3/n_1}$ |
| --------: | -----------------------------: | -------------------------------------: |
| 10 | 0.870 | 0.758 |
| 30 | 0.814 | 0.784 |
| 100 | 0.800 | 0.791 |
| 1000 | 0.7943 | 0.7934 |

The two columns come together. For a crowd without end both are
$$ \sqrt[3]{\tfrac12} = \qty{0.7937}{}, $$
and then 43.6, 34.6 and 21.8 % of the molecules are on the three levels.

*Look back.* Why just this number? With one unit for each molecule, each molecule on level 0 lacks one unit, and each on level 3 has two too many. So there must be twice as many below as above: $n_0 = 2n_3$. Three units make the number half as large, so one unit gives the third root of one half.
:::

::: figure fig:bol-share-for-one-unit {fig=p6-02-share-for-one-unit width=1}
The share that is left after one unit of energy, found from the first step and from the second step of the ladder 0, 1, 3. Each point is a full count. The dashed line is the value for a crowd without end.
:::

This is more than F1 could tell you with equal steps. The molecule does not pay for a *step*. It pays for each unit of *energy*, and it does not matter in how many steps the units come. The gap at 2 changes how many molecules are where. It does not change the price of a unit.

Who sets this price? Nobody on the ladder did. The price came out of the count of the whole crowd, and it depends on how much energy the crowd has for each molecule. A crowd with half a unit for each molecule has the price 0.473, and it has more molecules at the bottom. The next section finds out who the seller is.

::: check chk:bol-count-five
Five molecules share five units on the levels 0, 1 and 3. Find all distributions, and count the ways of each. @fig:bol-check-count-five gives you a place to draw them. How many ways are there in all?
:::

::: figure fig:bol-check-count-five {fig=p6-02-check-count-five width=1}
Empty ladders for five molecules with five units of energy. Draw the molecules in. You may not need all the ladders.
:::
