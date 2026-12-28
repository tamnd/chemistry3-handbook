---
title: The cube inside the stack
---

The record of copper gives a cube with an atom at each corner and one in the middle of each face. The last section gave a stack of layers with three letters. How can both be the same crystal?

## Stand the cube on a corner {#sec:ccp-cube-in-stack}

Take the cube of copper and stand it on one corner, so that the opposite corner is straight above. Now go up and note which atoms you meet at which height. First the lowest corner, one atom. Then six atoms at one height: three corners and three middles of faces. Then six again. Then the top corner. That is $1+6+6+1$, all fourteen of them (@fig:ccp-cube-in-the-stack).

::: figure fig:ccp-cube-in-the-stack {fig=m2-03-cube-in-the-stack width=1 interactive=cube-in-the-stack}
The cube of copper with small balls, standing on a corner. Its atoms lie at four heights, in the layers A, B, C and A. The six atoms of one height form a triangle, a piece of a packed layer.
:::

Look at one group of six. The three middles of faces and the three corners form a triangle with three atoms on each side, and all neighbours in it are equally far apart. This is a piece of a packed layer. The next group is the same triangle, turned. And the letters go A, B, C, A.

So the diagonal of the cube is the axis of the stack. You can check it with a ruler made of numbers. The space diagonal of copper has $\sqrt3\times361.5 = 626.1$ pm, and there are three steps on it: 208.7 pm for each layer. Neighbours in copper touch along the diagonal of a face, at $361.5/\sqrt2 = 255.6$ pm. With @eq:ccp-layer-height a layer has the height $0.8165\times255.6 = 208.7$ pm. The two numbers agree. If they did not, the cube would not be a close packing.

That is what "cubic" in *cubic close packing* means. A name of a crystal with this cell and one atom for each lattice point is *face-centred cubic*, fcc. For a metal the two names say the same thing. One of them looks at the layers and the other at the box.

A cube has four space diagonals. So the packed layers run through copper in *four* directions, and none of them is special. In the stack A B A B there is only one such direction. This is a large difference for a metal that somebody bends, because layers slide along themselves (@sec:met-same-push). M8 goes on from here.

::: remark rem:ccp-the-symmetry (The names from the last chapter)
The two stacks are two of the 230 groups. The cubic one is $Fm\bar3m$, and the hexagonal one is $P6_3/mmc$. Read the second one: after half an edge and a sixth of a round the crystal is itself again (@sec:rpt-screws). That is the step from A to B. In a hexagonal stack the lattice has only every second layer, and two atoms belong to each lattice point. In the cubic one each atom is a lattice point.
:::

## Seventy-four percent {#sec:ccp-seventy-four}

Now use the rule with three steps on the cube.

::: derivation der:ccp-seventy-four (The share of a close packing)
*The balls.* A face-centred cube has $8\cdot\frac18+6\cdot\frac12 = 4$ of them.

*The touch.* The corners are too far apart to touch. Along the diagonal of a face stand a corner, the middle and a corner. That is one radius, two radii and one radius (@fig:ccp-why-seventy-four):
$$ 4r = \sqrt2\,a, \qquad r = \frac{a}{2\sqrt2} . $$ {#eq:ccp-touch-face}

*The share.*
$$ \varphi = \frac{4\cdot\frac43\pi r^3}{a^3} = \frac{16\pi}{3}\cdot\frac{1}{(2\sqrt2)^3} = \frac{\pi}{3\sqrt2} = \frac{\pi}{\sqrt{18}} = \qty{0.7405}{} . $$ {#eq:ccp-seventy-four}
The edge has gone, as it must. And because all close packings are equally dense (@sec:ccp-equally-dense), this is the share of every one of them.
:::

::: figure fig:ccp-why-seventy-four {fig=m2-03-why-seventy-four width=1}
One face of the cube with balls that touch. The diagonal is four radii long. On the right is the sum in four lines.
:::

A quarter of the best pile is still air. No cleverness removes it. If you want less air, you need something else than equal balls: small balls for the gaps, which is the next chapter, or bodies that are not round.

::: example ex:ccp-copper (Copper from one length)
The cell of copper is a cube of 361.5 pm [@cod5000216], and the molar mass is 63.55 g/mol. Find the radius, the density and the empty share.

*Radius.* $r = 361.5/(2\sqrt2) = 127.8$ pm.

*Density.* Four atoms in $361.5^3 = 4.724\times10^7$ pm³:
$$ \varrho = \frac{4\times\qty{63.55}{}}{\qty{4.724e7}{}\times\qty{6.022e-7}{}} = \qty{8.94}{g/cm^3} . $$

*Does it fit?* A table of densities has 8.96 for copper [@hubbell2004]. The difference is 0.3 percent. A piece of copper from the shop is built like this, and no part of it is hollow in a way that a balance would see.

*Empty share.* $1-0.7405 = 0.26$. In a coin of copper a quarter of the space lies outside of all balls.
:::

## The cube that is not a close packing {#sec:ccp-body-centred}

Iron on your table has another cube: atoms at the corners and one in the middle. This is *body-centred cubic*, bcc. The word sounds like the other one, and the two are mixed up more often than anything else in this chapter.

Where do the balls touch? The one in the middle sits between all eight corners. The touch is along the space diagonal (@fig:ccp-body-centred-touch):
$$ 4r = \sqrt3\,a, \qquad \varphi = \frac{2\cdot\frac43\pi r^3}{a^3} = \frac{\sqrt3\,\pi}{8} = \qty{0.680}{} . $$ {#eq:ccp-body-centred}

::: figure fig:ccp-body-centred-touch {fig=m2-03-body-centred-touch width=1}
The body-centred cell with touching balls, and the cut through two opposite edges. The balls touch along the long diagonal. Along the edge there is a gap of 13 percent of the edge.
:::

So iron is a little emptier than copper. Each atom has only eight neighbours that touch it. But look a little farther. Six more atoms lie at the distance $a$, and this is only 15 percent more than $\frac{\sqrt3}{2}a$. In copper the next ones are 41 percent farther than the first. So for an atom of iron one may say eight neighbours or fourteen, and both have a point. The count of neighbours is sharper in a picture than in a metal.

::: figure fig:ccp-four-fractions {fig=m2-03-four-fractions width=1}
The filled share of four patterns of equal balls that touch. Diamond is the emptiest one here: each atom has only four neighbours.
:::

@fig:ccp-four-fractions puts the patterns side by side. Diamond is in it to keep you from a wrong conclusion. It is the *hardest* of all these solids and the emptiest. How full a crystal is says nothing about how strongly it holds together. Carbon in diamond has four neighbours because it has four bonds, and bonds have directions. Balls have none.

::: example ex:ccp-same-atoms-other-stack (Would iron be heavier as a close packing?)
Iron is body-centred with $a = 286.6$ pm. Suppose that the same balls were laid in a close packing. What would the density be?

*With the same radius.* The share would grow from 0.680 to 0.7405, by a factor of 1.089. The density would go from 7.88 to 8.58 g/cm³.

*But is the radius the same?* An atom is not a steel ball. In a close packing each atom has twelve nearest neighbours in place of eight, and it has the same electrons for all of them. Each single bond is a little weaker and a little longer. Suppose the *volume* for each atom stays the same. Then the distance of neighbours has to grow from 248.2 to 255.3 pm, by 2.9 percent, and the density would not change at all.

*What is true?* Iron itself can answer. Above 912 °C it becomes face-centred, and under a pressure of about 10 GPa it becomes hexagonal close packed [@wikipediaironallotropes2026]. Pressure always helps the form that needs less room. So the close packing of iron is the denser one, and its balls are still larger than before. The truth lies between the two sums.

The lesson: "the same balls, laid in another way" is a sentence about oranges. For atoms the way of laying changes the ball.
:::

::: check chk:the-cube-inside-the-stack
1. The space diagonal of the cube of silver has 707.8 pm. How far apart are the packed layers? How far apart are two neighbours?
2. Put in order, from the fullest to the emptiest: bcc, A B A C, simple cubic, A B C, diamond.
3. A drawing shows a cube with balls at the corners and in the middle, and the balls at the corners touch each other. Can this be a pattern of equal balls?
:::
