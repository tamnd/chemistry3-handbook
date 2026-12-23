---
title: Three numbers and many nodes
---

A state of hydrogen has a long name with three numbers. But you can read all three from a picture, when you know what to count. Count the places where the function is *nothing*.

## Two kinds of nodes {#sec:hat-two-kinds}

The function is a product, $R(r)\,Y(\theta, \varphi)$. A product is zero when one of its factors is zero. So there are two kinds of nodes (@fig:hat-nodes-as-surfaces).

- *Nodes at a distance.* Where $R(r)$ is zero, the function is zero in all directions. The node is a ball around the nucleus.
- *Nodes in a direction.* Where $Y$ is zero, the function is zero at all distances. The node goes through the nucleus. It is a plane, or a pair of cones as for $\mathrm{d}_{z^2}$.

::: figure fig:hat-nodes-as-surfaces {fig=q1-05-nodes-as-surfaces width=1}
The surfaces where the function is zero, for 2s, $2\mathrm{p}_z$, $3\mathrm{p}_z$, $3\mathrm{d}_{xz}$ and $3\mathrm{d}_{z^2}$. Balls come from the distance, planes and cones from the direction.
:::

How many are there? The last section has the answer in it. The function $u$ is the tail $\mathrm{e}^{-\kappa r}$ times a sum of powers from $r^{\ell+1}$ to $r^n$. Take $r^{\ell+1}$ out, and a polynomial of the degree $n - \ell - 1$ is left. It can be zero at $n - \ell - 1$ places at most, and here it is zero at exactly so many. The direction adds $\ell$ nodes (@sec:hat-what-they-count).

::: law law:hat-nodes (Counting nodes) {lean="none: a count of zeros, with the derivation in the text"}
A state of hydrogen with the numbers $n$ and $\ell$ has $n - \ell - 1$ round nodes and $\ell$ nodes through the nucleus. Together that is $n - 1$.
:::

The rule holds for the standing functions, with $\cos$ and $\sin$. A function that turns, with $\mathrm{e}^{\mathrm{i}m_\ell\varphi}$, has no planes through the axis. Its phase runs around in their place.

::: figure fig:hat-node-count-table {fig=q1-05-node-count-table width=0.95}
The two kinds of nodes for the first six states. A filled ring is a round node, a line is a node through the nucleus. Each level has one node more than the level below it.
:::

::: example ex:hat-find-nodes (Where are the nodes of 3s, 3p and 3d?)
Take the brackets of the table in @sec:hat-all-levels, with $x = r/a_0$.

- *3s.* The bracket is $1 - \frac23x + \frac2{27}x^2$. It is zero for $x = \frac{9 \pm 3\sqrt3}{2}$, which is 1.90 and 7.10. So there are two balls, at 101 and 376 pm.
- *3p.* The bracket is $x - \frac16x^2$. It is zero for $x = 6$, a ball at 318 pm. (It is zero for $x = 0$, too, but this is the plane through the nucleus and is counted there.)
- *3d.* The function $x^2\mathrm{e}^{-x/3}$ has no node at a distance. Both nodes are planes, or a pair of cones.

Each of the three has two nodes.
:::

## Why the lowest level has none {#sec:hat-why-none}

More nodes mean a higher level: this was so in the box, on the spring and on the ring, and it is so here. A function that goes from plus to minus has to bend more, and bending is energy of motion. The lowest state of one electron has no node at all, in each problem of this book.

In the atom a round node and a node through the nucleus cost the same. This is the surprise of @sec:hat-three-ladders in other words. The two kinds have nothing in common, one belongs to going out and in, the other to going around. The pull with $1/r$ gives them one price.

## Through a cloud {#sec:hat-slice}

A cloud hides its inside. So cut it. @fig:hat-slice-through-a-cloud has three states of the third level with a cut through the nucleus. On the web page you can move the cut away from the middle and watch how the pattern changes. A round node looks like a ring in each cut that meets it. It gets smaller and vanishes, as a slice of an onion does near its end. A plane stays a line.

::: figure fig:hat-slice-through-a-cloud {fig=q1-05-slice-through-a-cloud width=1 interactive=slice-through-a-cloud}
A cut through 3s, $3\mathrm{p}_z$ and $3\mathrm{d}_{xz}$ of hydrogen. Blue is plus and orange is minus, and strong colour means a large value of the function. The dashed lines are nodes.
:::

## Sixteen states and their squares {#sec:hat-count-states}

How many states has a level? For each $\ell$ from 0 to $n - 1$ there are $2\ell + 1$ functions of the direction. The sum of the first $n$ odd numbers is $n^2$. P1 has the drawing that shows why (@der:orb-count). So the first four levels have 1, 4, 9 and 16 states (@fig:hat-sixteen-states).

::: figure fig:hat-sixteen-states {fig=q1-05-sixteen-states width=0.95}
The states of the first four levels. In each square the boxes with one letter belong to one $\ell$, with one box for each $m_\ell$. With two spins the numbers become 2, 8, 18 and 32.
:::

The numbers 2, 8, 18 and 32 are the lengths of the shells that the periodic table is made of. They are twice the squares, because the electron has a spin with two values. That is the subject of the next chapter. What we have here is the larger part of the pattern, and it came from a wave that has to fit around a point.

## Has anybody seen a node? {#sec:hat-seen-node}

For a long time the nodes of an atom were a thing on paper. In 2013 a group with its laboratory in Amsterdam put hydrogen atoms into an electric field of 808 V/cm. Laser light lifted the electron into states near $n = 30$, so high that the field could pull it off. The electrons flew half a metre to a detector, and there the group collected a picture, spot after spot [@stodolna2013].

In a field the direction and the distance are no longer the right letters. One uses other sums of the $n^2$ states of a level, and one of their numbers, $n_1$, counts the nodes along one of the new letters. The picture has rings with dark circles between them. For $n_1$ = 0, 1, 2 and 3 it has none, one, two and three dark circles. @exr:hat-rings-on-a-screen lets you count them.

The atoms themselves were not photographed. What reached the detector was the wave of electrons that had left their atoms, and this wave carries the same number of nodes. The group says so in its first lines, and a good report about it should, too.

::: check chk:hat-nodes
1. How many nodes has 5d, and how many of them are balls?
2. Name the state in each cut of @fig:hat-check-nodes. All of them go through the nucleus, and none is above $n = 3$.
3. Which states of hydrogen have no round node? Give a rule.
4. Is there a state with $n = 4$ that has four nodes? With $n = 4$ and no node through the nucleus?
:::

::: figure fig:hat-check-nodes {fig=q1-05-check-nodes width=1}
For the second question. Three cuts, all on the same scale.
:::
