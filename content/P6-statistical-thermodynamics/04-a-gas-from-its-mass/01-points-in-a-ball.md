---
title: Points in a ball
---

In Chapter 1 we cut a room into small cells and counted places. The size of a cell was up to us. It did not matter, because we only asked by which *factor* the ways grow (@sec:thr-more-room). Now we ask how *many* there are, and now it matters.

## A box without an end {#sec:mon-why-h}

How many places are there for an atom in a box? If a place is a point, there is no end. Between two points there is always another one. The speed has no end either. So the number of ways would be without end, and so would be the entropy.

::: figure fig:mon-why-h {fig=p6-04-count-states-in-a-box width=1}
Left: a box in which each point is a place of its own. You can never finish counting. Right: the same box with the levels of Q1. They have numbers, and you can count them.
:::

You need something that says when two ways are different. In @fig:mon-why-h Planck's constant does it. An atom in a box is a wave, and a wave between two walls fits only with whole numbers of half waves. The states have the numbers 1, 2, 3 and so on. Without $h$ there is nothing to count. This is the only place in the chapter where quantum theory comes in, and we need only one formula of it.

## One direction {#sec:mon-one-direction}

Begin with one direction, from wall to wall. For an atom with the mass $m$ and a box with the length $L$ the levels are (@eq:box-levels)
$$ \varepsilon_j = \frac{j^2h^2}{8mL^2}, \qquad j = 1, 2, 3, \ldots $$ {#eq:mon-one-level}

::: figure fig:mon-levels-one {fig=p6-04-levels-one-direction width=1}
The first eight levels of one direction, and beside them their Boltzmann factors. In this drawing the lowest step is much too large, so that you can see single levels. In a real box they lie so close that no paper can show them.
:::

In @fig:mon-levels-one the distances grow, as the squares do. How many states lie below an energy $\varepsilon$? In one direction this is the number of the last one. Solve @eq:mon-one-level for $j$, and you get $j = L\sqrt{8m\varepsilon}/h$.

::: example ex:mon-one-direction (The number of a flying atom)
An atom of argon has the mass $m = \qty{39.95}{u} = \qty{6.634e-26}{kg}$. Its box has the length $L = \qty{1.0}{cm}$. At $T = \qty{298.15}{K}$ the mean energy of one direction is $\tfrac12kT = \qty{2.058e-21}{J}$. Which state has this energy?
$$ j = \frac{L\sqrt{8m\varepsilon}}{h} = \frac{\qty{0.010}{m}\times\sqrt{8\times\qty{6.634e-26}{kg}\times\qty{2.058e-21}{J}}}{\qty{6.626e-34}{J.s}} = \qty{4.99e8}{}. $$

*Look back.* It is the state with the number five hundred million. The lowest level has $8.3\times10^{-39}$ J, and this is $2\times10^{-18}$ of $kT$. So the steps of an atom that flies are nearly nothing against $kT$. (Here we count the energy from the atom at rest, and not from the lowest level. The difference is this same nothing.) The molecules of Chapter 3 had one or two open doors. This one has hundreds of millions, in one direction.
:::

## Two directions {#sec:mon-two-directions}

Now let the atom fly on a floor. It has a number for each direction, $j_x$ and $j_y$, and the energies add. For a square floor
$$ \varepsilon = \frac{h^2}{8mL^2}\,(j_x^2 + j_y^2). $$

Draw each state as a point on squared paper, with $j_x$ to the right and $j_y$ up. The sum $j_x^2 + j_y^2$ is the square of the distance from the corner. So *all states with the same energy lie on a circle*, and all states below it lie inside.

::: figure fig:mon-plane {fig=p6-04-points-in-a-plane width=1}
The states of a square floor as points. The quarter circle has the radius 10. Each point owns the little square to its lower left. The 69 squares of the points inside fill most of the quarter, whose area is 78.5.
:::

Why only a quarter of a circle? The numbers begin at 1. A negative number would give the same wave with the other sign, and that is no new state.

Each point owns one square of the paper, with the area 1. So the number of points is nearly the *area*. In @fig:mon-plane there are 69 points, and the area of the quarter is $\tfrac14\pi\times10^2 = 78.5$. The count is smaller, because a square that the curve cuts is left out. For the radius 100 a program counted 7754 points, and the area is 7854. The two differ by 1.3 %. The curve gets longer in step with the radius, but the area grows as its square.

## Three directions {#sec:mon-three-directions}

Put one more number on top, and the points fill the corner of a room. The states below $\varepsilon$ lie in *one eighth of a ball*. Its radius $r$ comes from $r^2 = 8mL^2\varepsilon/h^2$, and each point owns a cube with the volume 1.

::: figure fig:mon-ball {fig=p6-04-points-in-a-ball width=1 interactive=points-in-a-ball}
The states of a cube as points. Those with a distance of at most 6 from the corner are drawn. They fill an eighth of a ball. In the moving figure you can turn it and change the radius.
:::

@fig:mon-ball has the radius 6. How good is the volume for the count? @fig:mon-count-volume has the answer from 3 to 200. For the radius 10 the count is 410, and the volume is $\tfrac18\times\tfrac43\pi\times10^3 = 524$. For 100 the two are 511,776 and 523,599. They differ by 2.3 %, and for 200 by 1.1 %. Twice the radius means half the error.

::: figure fig:mon-count-volume {fig=p6-04-count-against-volume width=1}
Counted points divided by the volume of the part of the ball, and by the area of the part of the circle. Both go to one when the radius grows. The points were counted by a program.
:::

::: law law:mon-states-below (The states below an energy) {lean="none: a volume in place of a count, good when the radius is large; the text gives the error"}
An atom with the mass $m$ is in a box with the volume $V$. The number of its states with an energy of at most $\varepsilon$ is
$$ \frac{\pi}{6}\,\frac{V\,(8m\varepsilon)^{3/2}}{h^3}, $$ {#eq:mon-states-below}
when this number is large.
:::

::: derivation der:mon-states-below (An eighth of a ball) {lean="none: geometry, with the volume of a ball from F1"}
1. The volume of an eighth of a ball is $\tfrac18\times\tfrac43\pi r^3 = \tfrac{\pi}{6}\,r^3$.
2. Its radius is $r = L\sqrt{8m\varepsilon}/h$. So $r^3 = L^3\,(8m\varepsilon)^{3/2}/h^3$.
3. The cube has the volume $V = L^3$.

A box with three different sides gives the same. Then each direction has its own scale, and the ball becomes an egg with three different half axes. The volume of an eighth of it is $\tfrac{\pi}{6}$ times their product. The product of the sides is again $V$.
:::

The form of the box is gone. Only its volume is left. Double the volume, and there are twice as many states. This is the room in proportion to $V$ that we put in by hand in Chapter 1.

::: example ex:mon-litre-states (One litre of argon)
How many states has one atom in our litre below $\tfrac32kT$, the mean energy of an atom that flies? With $\varepsilon = \tfrac32kT = \qty{6.175e-21}{J}$ and $V = \qty{1.0e-3}{m^3}$
$$ \frac{\pi}{6}\times\frac{\qty{1.0e-3}{m^3}\times(8\times\qty{6.634e-26}{kg}\times\qty{6.175e-21}{J})^{3/2}}{(\qty{6.626e-34}{J.s})^3} = \qty{3.38e29}{}. $$
The litre has $N = pV/(kT) = 2.43\times10^{22}$ atoms. *For each atom there are more than ten million states.*

*Look back.* May we use the volume for the count? The radius is $8.6\times10^9$. The error is about 2 divided by the radius, so it is far below one part in a hundred million.
:::

::: check chk:mon-count-the-points
@fig:mon-check-points shows a quarter of a circle with the radius 5. How many states does it have? Points on the line count too. What does the area say? The point (3, 4) and the point (4, 3) are both on the line. What do they have in common?
:::

::: figure fig:mon-check-points {fig=p6-04-check-count-the-points width=1}
A quarter of a circle with the radius 5 on squared paper. The states are the crossings of the lines, but not those on the two walls.
:::
