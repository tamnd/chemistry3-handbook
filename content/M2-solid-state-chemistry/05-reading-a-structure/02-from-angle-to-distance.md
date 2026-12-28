---
title: From Angle to Distance
---

## Bragg's rule once more {#sec:pdr-bragg-once-more}

A line stands at 31.7°. Which distance made it? You know the rule from @law:brg-bragg. The lower ray has a longer way, and the extra piece is $2d\sin\theta$. The two rays agree when this piece is a whole number of waves.

::: figure fig:pdr-path-between-planes {fig=m2-05-path-between-planes width=1}
Two planes at the distance $d$. The green pieces are the extra way of the lower ray.
:::

Turn the rule round, and the distance comes out:
$$ d = \frac{\lambda}{2\sin\theta}. $$ {#eq:pdr-distance}

There are two traps in this line. First, the axis shows $2\theta$, so halve the angle before you take the sine. Second, there is no $n$ in it any more. Where did it go?

## Where the $n$ went {#sec:pdr-where-n-went}

Take the planes (100) of a cube with the edge $a$. Bragg's rule allows a first reflection with $n = 1$ and a second one with $n = 2$. In the second one the extra way between two neighbours is two waves long.

Now think of a further plane half way between them, whether atoms sit on it or not. For this stack the distance is $a/2$, and the extra way is one wave. The angle is the same. So the second reflection of (100) and the first reflection of (200) are one and the same line.

::: figure fig:pdr-half-planes {fig=m2-05-half-planes width=1}
One line, two ways to say it. In (a) the planes are one edge apart and the extra way is two waves. In (b) they are half an edge apart and the extra way is one wave.
:::

We always use the second way of speaking. The number $n$ goes into the indices, and each line gets one name: 200 and not "100, second order". A line is written without brackets, and a stack of planes with them. With this habit the rule has one form for all lines:
$$ \lambda = 2d_{hkl}\sin\theta. $$ {#eq:pdr-bragg-indices}

For a cube Chapter 1 finds the distances:
$$ d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}. $$ {#eq:pdr-cube-distance}

## A list becomes a ruler {#sec:pdr-list-becomes-ruler}

::: figure fig:pdr-angle-against-distance {fig=m2-05-angle-against-distance width=1}
Distance against angle for rays of 154.06 pm. The dots are five lines of salt. The curve is steep on the left and flat on the right.
:::

Read three things from this curve. Large distances stand at small angles. At large angles a small change of the distance moves the line a lot, and that will help us in @sec:pdr-last-line. And there is an end. The sine is never larger than 1, so no line can come from a distance below $\lambda/2$, here 77 pm.

::: example ex:pdr-salt-lines (The angles of salt, before anybody measures)
The cell of salt has the edge $a = \qty{564.02}{pm}$ at 26 °C [@swanson1953]. Where should the line 200 stand for rays of 154.06 pm?
$$ d_{200} = \frac{\qty{564.02}{}}{\sqrt{4}} = \qty{282.0}{pm}, \qquad \sin\theta = \frac{\qty{154.06}{}}{2 \times \qty{282.0}{}} = \qty{0.2732}{}, \qquad \theta = \qty{15.85}{}^\circ. $$
So $2\theta = 31.70^\circ$. The other lines go the same way.

| Line | $h^2+k^2+l^2$ | $d$ in pm | $2\theta$, computed | $d$ measured, in pm |
| --- | --: | --: | --: | --: |
| 111 | 3 | 325.6 | 27.37° | 325.8 |
| 200 | 4 | 282.0 | 31.70° | 282.1 |
| 220 | 8 | 199.4 | 45.45° | 199.4 |
| 311 | 11 | 170.1 | 53.87° | 170.1 |
| 222 | 12 | 162.8 | 56.47° | 162.8 |
| 400 | 16 | 141.0 | 66.23° | 141.0 |

The measured column was read in 1953 [@swanson1953]. One edge explains six lines, to a part in a thousand.
:::

The table also has a silent side. The planes (100), (110) and (210) exist in this cube, as they exist in every cube. Their lines should stand at 15.7°, 22.3° and 35.6°. No one has them on the list. Keep this in mind. A missing line is an observation too.

::: check chk:from-angle-to-distance
A powder has a line at 40°, for rays of 154.06 pm. Read its distance from @fig:pdr-check-distance. Then compute it. The sine of 20° is 0.342.
:::

::: figure fig:pdr-check-distance {fig=m2-05-check-distance width=1}
For @chk:from-angle-to-distance. One line of the grid is 10 pm and 2°.
:::
