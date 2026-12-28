---
title: The average neighbour
---

The exact answer for the sheet is hard, and for space nobody has one. So people have long used a short cut. It is one line long, and it is wrong in a way that teaches much.

## Four neighbours become one {#sec:nei-average}

What makes the count hard? Each square looks at four neighbours, and these look at others. Now cut this chain. Do not ask what the four neighbours show at this moment. Give each of them the *mean* mark $m$ of the whole sheet. This is a **mean field**.

::: figure fig:nei-average-neighbour {fig=p6-13-average-neighbour width=1}
Left: a square and its four real neighbours, which change from moment to moment. Right: the same square, and four neighbours that all have the mean mark $m = 0.5$.
:::

::: law law:nei-mean-field (The average of all neighbours) {lean="none: one Boltzmann factor for two states, with a mean in the place of the neighbours"}
If each of the four neighbours has the mean mark $m$, the mark of the square in the middle has the mean
$$ m = \tanh\!\left(\frac{4\,\varepsilon_\mathrm{n}\,m}{kT}\right). $$ {#eq:nei-mean-field}
This is an estimate, and not the exact answer for a sheet.
:::

The reason fits in three lines. Dark in the middle has the energy $-4\varepsilon_\mathrm{n}m$ with such neighbours, and light has $+4\varepsilon_\mathrm{n}m$. With $y = 4\varepsilon_\mathrm{n}m/(kT)$ the two factors are $\mathrm{e}^{y}$ and $\mathrm{e}^{-y}$, so the mean mark is $(\mathrm{e}^{y} - \mathrm{e}^{-y})/(\mathrm{e}^{y} + \mathrm{e}^{-y}) = \tanh y$. And the square in the middle is a square like all others, so its mean mark must be the $m$ with which we began.

The equation has $m$ on both sides. You can solve it with a drawing. The left side is a straight line, the right side is a curve, and the answers are the points where they meet.

::: figure fig:nei-line-meets-curve {fig=p6-13-line-meets-curve width=1}
The two sides of @eq:nei-mean-field against $m$. At $kT = 2.5\,\varepsilon_\mathrm{n}$ they meet three times, at $5\,\varepsilon_\mathrm{n}$ only at zero. At $4\,\varepsilon_\mathrm{n}$ the curve starts with the slope of the line.
:::

::: example ex:nei-average-neighbour (Two temperatures by hand)
*At $kT = 2\varepsilon_\mathrm{n}$.* Begin with $m = 1$ and put it into the right side: $\tanh2 = 0.964$. Put this in again: $\tanh1.928 = 0.959$. Then 0.958, and there it stays. The exact mark is 0.911.

*At $kT = 5\varepsilon_\mathrm{n}$.* Begin with 1 again: 0.664, 0.486, 0.370, and so on. It falls to zero, only more and more slowly.

*Where is the change?* A second meeting point needs a curve that starts more steeply than the line. For small $y$ is $\tanh y \approx y$, so the slope at the start is $4\varepsilon_\mathrm{n}/(kT)$. It is 1 at $kT_\mathrm{c} = 4\,\varepsilon_\mathrm{n}$.

*Look back.* The exact place is 2.269. The short cut puts it too high by the factor 1.76, or by three quarters.
:::

::: figure fig:nei-too-high {fig=p6-13-too-high-by-three-quarters width=1}
The mean mark of a sheet without end: the average neighbour and the exact formula. Both have a change at one temperature. The place and the shape differ.
:::

## Where the short cut goes wrong {#sec:nei-average-wrong}

Put the short cut to the hardest test, a row. There each square has two neighbours. The same steps give a change at $kT = 2\varepsilon_\mathrm{n}$, and you have proved that a row has none (@sec:nei-long-row). So for a row the average neighbour is wrong in the main thing. For a sheet it is right that there is a change, and wrong about its place. In space each square has six neighbours, and there it does better again. The more neighbours a square has, the closer they come to their mean, and the less it matters which of them has turned.

What was lost with the cut? The islands. In a real sheet dark stands beside dark. A square at the edge of an island sees two or three neighbours of its own colour, and the mean mark knows nothing of this. The average neighbour spreads the agreement evenly over the sheet, and that makes it look stronger than it is.

## Near the top of the line {#sec:nei-near-the-top}

Now take the shape. Close to its change the average neighbour gives
$$ m \approx \sqrt3\,\left(1 - \frac{T}{T_\mathrm{c}}\right)^{1/2}. $$ {#eq:nei-half}
So the mark grows like a square root (@exr:nei-one-half). The sheet has the power 1/8, and in space it is 0.3265. What has the tube with carbon dioxide?

::: example ex:nei-carbon-dioxide (The power of the glass tube)
The difference between the two densities takes the place of $m$. From the data of [@nistgas2026], with the top at 304.13 K:

| $T$ in K | below the top, in K | liquid minus vapour in g/cm³ |
| ---: | ---: | ---: |
| 280.04 | 24.09 | 0.761 |
| 303.17 | 0.958 | 0.246 |

*Find the power.* If the difference grows like (distance)$^{p}$, then
$$ p = \frac{\ln(\qty{0.761}{}/\qty{0.246}{})}{\ln(\qty{24.09}{}/\qty{0.958}{})} = \frac{\qty{1.13}{}}{\qty{3.22}{}} = \qty{0.35}{}. $$

*Look back.* This is far from 1/2 and near to 0.33. The grid in space, a toy that knows nothing of carbon and oxygen, comes closer than each theory with an average neighbour.
:::

::: figure fig:nei-shape-near-top {fig=p6-13-shape-near-the-top width=1}
The difference of the densities of liquid and vapour of carbon dioxide against the distance from the top, both in powers of ten. Points: every tenth row of the data of [@nistgas2026]. The two lines have the slopes 0.350 and 1/2.
:::

The equation of van der Waals is an average neighbour, too: each molecule feels the mean pull of all others (@der:fug-critical-constants). It gives the power 1/2 as well. That is why the dome that it draws is not flat enough at the top.

Why is a toy so good here? Far from the top each fluid is a case of its own. Near the top there are drops and holes of all sizes, as in the middle picture of @fig:nei-three-grids. What the single molecule looks like does not count then. It counts that the pull is short, that the room has three dimensions, and that the thing to be decided is one number, more or less dense. All fluids of this kind have the same power [@pelissetto2002].

Do not expect more digits from our data. The points come from an equation that was fitted to measurements, and such an equation has its own shape in the last degree below the top. The data lab of this chapter looks at that (@lab:nei-carbon-dioxide-near-the-top).

::: check chk:nei-which-power
@fig:nei-check-power shows two lines on paper with powers of ten on both sides. One belongs to the average neighbour, the other one to the grid in space.

1. Which line is which?
2. You go to the top, until the distance is 100 times smaller. By which factor does the difference between liquid and vapour shrink in each case?
:::

::: figure fig:nei-check-power {fig=p6-13-check-which-power width=0.9}
For @chk:nei-which-power. Two fluids near the top of the boiling line.
:::
