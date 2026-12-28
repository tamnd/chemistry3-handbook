---
title: Index a Cube
---

Now the other way round. You have a list of lines, and nobody tells you the edge or the numbers $hkl$. Can you find both? For a cube you can, with a pencil.

## Squares that add {#sec:pdr-squares-that-add}

Put @eq:pdr-cube-distance into @eq:pdr-bragg-indices and square it:
$$ \sin^2\theta = \frac{\lambda^2}{4a^2}\,(h^2 + k^2 + l^2). $$ {#eq:pdr-sine-square}

The first factor is the same for all lines of one pattern. So the numbers $\sin^2\theta$ of the lines stand to each other like whole numbers. And not every whole number is possible: each is a sum of three squares. Write $N$ for the sum $h^2+k^2+l^2$.

::: figure fig:pdr-squares-that-add {fig=m2-05-squares-that-add width=1}
All sums up to 16. The dots tell which cubic lattice has the line: P simple, I body-centred, F face-centred. For 7 and 15 there are no three squares.
:::

Try to make 7 from three of the squares 0, 1, 4 and 9. It does not work, and it does not work for 15 either. These two holes are arithmetic, and no crystal can fill them.

The table has more holes than that. A lattice with a further point in the middle of the cube has lines only when $h+k+l$ is even. A lattice with further points in the middle of the faces has lines only when $h$, $k$ and $l$ are all even or all odd. Section 5.4 says why. Here we use it.

- *Simple* (P): 1, 2, 3, 4, 5, 6, 8, 9, ...
- *Body-centred* (I): 2, 4, 6, 8, 10, 12, 14, 16, ...
- *Face-centred* (F): 3, 4, 8, 11, 12, 16, ...

::: figure fig:pdr-ladder-of-three-lattices {fig=m2-05-ladder-of-three-lattices width=1 interactive=ladder-of-three-lattices}
The three lattices with one edge, 400 pm. Move the edge: all lines walk together, and the row of numbers does not change.
:::

The rows have a look that you learn fast. F has pairs: two lines close together, then one, then two again. I has equal steps. P has equal steps with one step missing.

::: example ex:pdr-copper (Three lines of copper)
A red metal has its first lines at 43.3°, 50.4° and 74.1°, for rays of 154.06 pm. Find its lattice and its edge.

| $2\theta$ | $\sin\theta$ | $\sin^2\theta$ | divided by the first | times 3 |
| --: | --: | --: | --: | --: |
| 43.3° | 0.3689 | 0.1361 | 1.00 | 3.0 |
| 50.4° | 0.4258 | 0.1813 | 1.33 | 4.0 |
| 74.1° | 0.6025 | 0.3630 | 2.67 | 8.0 |

The fourth column is not made of whole numbers. Times 3 it is: 3, 4, 8. This is the row of a face-centred cube, and the lines are 111, 200 and 220. The edge comes from the last one, where $d = 154.06/(2 \times 0.6025) = \qty{127.8}{pm}$:
$$ a = d\sqrt{N} = \qty{127.8}{} \times \sqrt{8} = \qty{361.6}{pm}. $$
The table of 1953 has 361.50 pm at 26 °C [@swanson1953a].
:::

::: figure fig:pdr-index-copper {fig=m2-05-index-copper width=1}
The measured lines of copper up to 100°, with their numbers and sums.
:::

Three steps, then. Square the sines. Divide by the first. Look for a small number that makes all of them whole. Then name the row.

## A trap in the row {#sec:pdr-trap-in-the-row}

The row 2, 4, 6, 8, 10, 12 divided by its first number is 1, 2, 3, 4, 5, 6. The simple lattice begins in the same way. With six lines or fewer you cannot tell body-centred from simple. The seventh line decides: 14 divided by 2 is 7, and the simple lattice has no 7.

So count before you speak. "Six lines in equal steps" fits two lattices. A cube with *seven* equal steps is not simple.

The other row that needs care is one with a hole that you did not notice. Suppose the first line is so weak that you overlook it. Then you divide by the wrong number, and the whole row is wrong. This is not rare: in salt the first line has 13 % of the strength of the strongest one [@swanson1953]. When no small number works, ask whether a line is missing at the start, or whether the solid is no cube.

## The last line is the best {#sec:pdr-last-line}

Each line gives its own value of the edge. For copper there are eight of them. Do they agree?

::: figure fig:pdr-edge-from-each-line {fig=m2-05-edge-from-each-line width=1}
The edge of copper from each measured line. The dashed curves show the values that come out when every angle is wrong by 0.02°. The error is large on the left and small on the right.
:::

They agree to 0.2 pm, and the first two lie highest. The reason stands in the curve of @fig:pdr-angle-against-distance. At small angles the curve is steep, so a small error of the angle makes a large error of the distance. At large angles it is flat.

::: derivation der:pdr-last-line (Why large angles are better) {lean="none: the slope of one function, a step of school mathematics"}
From $d = \lambda/(2\sin\theta)$ the slope is
$$ \frac{\mathrm{d}d}{\mathrm{d}\theta} = -\frac{\lambda\cos\theta}{2\sin^2\theta} = -d\,\frac{\cos\theta}{\sin\theta}. $$
The edge is $d$ times a fixed number, so for a small error $\Delta\theta$ in radians
$$ \frac{\Delta a}{a} = -\frac{\Delta\theta}{\tan\theta}. $$ {#eq:pdr-error-edge}
At $\theta = 90^\circ$ the tangent has no bound, and the error of the edge goes to zero.
:::

Take an error of 0.02° in $2\theta$. For copper the line at 43.3° then gives an edge that is wrong by 0.16 pm. The line at 144.7° gives one that is wrong by 0.02 pm. The people who made the tables knew this: they took the mean of the last five lines [@swanson1953a].

Remember it as a rule. *Index with the first lines, and measure with the last ones.*

## What the edge is good for {#sec:pdr-what-edge-is-good-for}

An edge and a lattice are not yet a structure. They say how large the box is and how it repeats. They do not say what is in it. But with the density of the solid the edge tells how many atoms are in the box, and Chapter 1 does that. For copper it is four, one for each point of the lattice, and then nothing is left to find.

For salt there are eight ions in the box and two kinds of place. Which ion sits where? For this we have to look at the thing that we have ignored so far: some lines are strong, and some are weak.

::: check chk:index-a-cube
A cubic metal has the lines of @fig:pdr-check-index, for rays of 154.06 pm. Which lattice is it? What is the edge? The sines are 0.3264, 0.3770, 0.5329 and 0.6259.
:::

::: figure fig:pdr-check-index {fig=m2-05-check-index width=1}
For @chk:index-a-cube. The first four lines of a cubic metal.
:::
