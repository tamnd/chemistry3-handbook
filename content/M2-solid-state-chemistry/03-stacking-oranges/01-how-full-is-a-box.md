---
title: How full is a box?
---

A shop sells a box of chocolate balls. The box looks full. How much of it is chocolate, and how much is air? You do not need to open the box. You need the pattern in which the balls lie, and you need one piece of it that repeats.

## A square and a hexagon {#sec:ccp-two-layers}

Begin with one layer, seen from above. The balls become circles, and there are two tidy ways to lay them: in squares, or shifted, so that each row lies in the hollows of the row before (@fig:ccp-square-and-hexagon).

::: figure fig:ccp-square-and-hexagon {fig=m2-03-square-and-hexagon width=1}
Two layers from above, with one piece of each that repeats. The square holds one circle. The rhombus holds one circle too, in four parts, but its area is smaller.
:::

Take circles with the radius $r$, so neighbours lie $d = 2r$ apart. In the left picture one circle belongs to a square with the side $2r$. The filled share is
$$ \frac{\pi r^2}{(2r)^2} = \frac{\pi}{4} = \qty{0.785}{} . $$

In the right picture the piece that repeats is a rhombus with the side $2r$ and an angle of 60°. Its height is $\sqrt3\,r$, so its area is $2\sqrt3\,r^2$. It holds four parts of circles that make one. The share is
$$ \frac{\pi r^2}{2\sqrt3\,r^2} = \frac{\pi}{2\sqrt3} = \qty{0.907}{} . $$

You may know both numbers from coins on a table (@sec:met-four-or-six). Look at what fell out on the way: the radius. Coins of one centimetre and atoms of one hundred picometres give the same share. The share belongs to the *pattern* and not to the ball.

## The same in a box {#sec:ccp-share}

Now the balls get their third dimension back. The question stays, and so does the way to answer it.

::: definition def:ccp-packing-fraction (Packing fraction) {lean="none: a definition of a word"}
The **packing fraction** $\varphi$ is the share of the space that is filled by balls. For a pattern that repeats it is the volume of the balls in one cell, divided by the volume $V$ of the cell:
$$ \varphi = \frac{Z\cdot\frac43\pi r^3}{V}, $$ {#eq:ccp-fraction}
where $Z$ is the number of balls in the cell and $r$ is their radius. [[packing-fraction]]
:::

What is not filled is called the empty share, $1-\varphi$. In a box of chocolate it is air. In a metal it is not "nothing", and we come back to that in @sec:ccp-what-a-radius-is.

Try it with the simplest box. Lay a square layer. Lay the same layer exactly on top, ball over ball, and go on. This is the *simple cubic* pattern. The cell is a cube, and the balls touch along its edge, so $a = 2r$. There is one ball in the cell, eight times an eighth (@fig:ccp-a-cube-of-balls). So
$$ \varphi = \frac{\frac43\pi r^3}{(2r)^3} = \frac{\pi}{6} = \qty{0.524}{} . $$

::: figure fig:ccp-a-cube-of-balls {fig=m2-03-a-cube-of-balls width=1}
Left: the simple cubic cell with touching balls, cut at its faces. Eight eighths make one ball. Middle: the same cell with small balls, as cells are often drawn. Right: a bar with the filled share.
:::

Nearly half of the box is air, and yet no ball can move sideways. Does this surprise you? The layer from above was full to 78.5 percent. But the balls are thick in the middle and thin at the top and at the bottom, and between two layers there is much room.

Would any atom choose such a wasteful pattern? One metal does.

::: example ex:ccp-polonium (The metal that is half empty)
Polonium has a simple cubic cell with $a = 334.5$ pm at 10 °C [@cod1509138]. (It is highly radioactive, and less than a millionth of a gram in the body can kill [@wikipediapolonium2026]. We take its cell from a record, and nobody needs the metal.) Its molar mass is 209 g/mol. How large is the radius, how dense is the metal, and how full is its space?

*Radius.* The atoms touch along the edge: $r = 334.5/2 = 167.3$ pm.

*Density.* One atom in a cell of $334.5^3 = 3.743\times10^7$ pm³:
$$ \varrho = \frac{209}{\qty{3.743e7}{}\times \qty{6.022e-7}{}} = \qty{9.27}{g/cm^3} . $$

*Share.* It is $\pi/6 = 0.524$, as for every simple cubic pattern.

So a metal can be heavier than iron or copper although nearly half of its space is free. A density has two parents: how heavy one ball is, and how the balls lie. Whoever knows only the density cannot tell one from the other.
:::

Check the example with your own eyes: the number 0.524 did not use the edge at all, and the density used it with the third power. An error of one percent in the edge does nothing to the share and changes the density by three percent.

## A rule for every pattern

You now have a way that works for each pattern in this chapter:

1. Find the cell and count its balls, $Z$.
2. Find the line along which balls *touch*. It says how $r$ and the edge belong together.
3. Put both into @eq:ccp-fraction. The length must cancel. If it does not, something went wrong.

The second step is the one where most mistakes happen. In the simple cube the balls touch along the edge. In the next two cubes they do not, and there the edge is longer than two radii.

::: figure fig:ccp-check-how-full {fig=m2-03-check-how-full width=1}
Two layers of equal circles. In layer P the rows lie as in a brick wall, half a circle shifted, but the rows are as far apart as in the square layer. Layer Q is the packed one.
:::

::: check chk:how-full-is-a-box
1. A friend fills the same box first with peas and then with grains of sand, both in the simple cubic pattern. Which box is fuller?
2. Look at @fig:ccp-check-how-full. Which layer is fuller, and what is the share of layer P? Compute it before you trust your eyes.
3. The cell of a pattern has the edge $a$, one ball at each corner and nothing else, but the balls do not touch: their radius is $0.4\,a$. What is $\varphi$?
:::
