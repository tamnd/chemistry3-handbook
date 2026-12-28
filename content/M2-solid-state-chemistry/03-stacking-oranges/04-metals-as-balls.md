---
title: Metals as balls
---

You have a picture of a metal that needs one length. Now ask it something that it can get wrong.

## Which metal has which stack? {#sec:ccp-which-stack}

Three patterns cover nearly the whole block of metals: hcp, ccp and bcc (@fig:ccp-metals-in-the-table).

::: figure fig:ccp-metals-in-the-table {fig=m2-03-metals-in-the-table width=1}
The stacks of the metals at room conditions [@wikipediametalstructures2026]. Lanthanum and its neighbours repeat after four layers, samarium after nine. Polonium is the only one of its kind. A metal without a colour has another pattern.
:::

Do you see an order? Columns often agree. The metals of the first column are all body-centred. The next columns begin with hexagonal ones, then comes a body-centred stretch, then a hexagonal one, and copper, silver and gold end the row with cubic close packing. The number of electrons that an atom gives to the common pool seems to matter more than its size. The reason lies in the bands of Chapter 7 (@sec:rtb-fill), and a picture of hard balls cannot give it.

So be modest. The model of balls says *that* a close packing saves space. It does not say *which* metal takes which stack. And it has no word at all for the body-centred ones.

## What a radius is {#sec:ccp-what-a-radius-is}

::: remark rem:ccp-radius (Half a distance)
The metal radius $r$ is half the distance between two nearest neighbours in the metal. Nobody has measured the edge of an atom, because it has none. What an X-ray measures is the distance of two middles. We cut it in half and call the half "radius".
:::

The clouds of two neighbours do not end at the point of touch. They run into each other, and in a metal some electrons belong to nobody in particular. The "empty" quarter of copper is full of them. It is empty of balls and not of electrons.

So a radius belongs to an atom *in a place*. With twelve neighbours it is a little larger than with eight, as iron has shown (@ex:ccp-same-atoms-other-stack). An ion has yet another one (@sec:cyc-sizes).

What is it good for? It carries a length from one substance to another. Chapter 4 does this with ions.

## The axis ratio {#sec:ccp-axis-ratio}

The hexagonal cell has two edges, $a$ in the layer and $c$ along the stack. Hard balls leave no freedom: $a$ is two radii, and $c$ is two layers high.

::: derivation der:ccp-axis-ratio (The ratio that balls ask for)
A layer has the height $h=\sqrt{2/3}\,d$ (@eq:ccp-layer-height). The neighbours in the layer touch, so $d=a$. The stack A B repeats after two layers, so $c = 2h$:
$$ \frac{c}{a} = 2\sqrt{\tfrac23} = \sqrt{\tfrac83} = \qty{1.633}{} . $$ {#eq:ccp-axis-ratio}
:::

This is a number that you can carry to the metals. Nothing in it can be adjusted. What do they say?

::: figure fig:ccp-axis-ratio-of-metals {fig=m2-03-axis-ratio-of-metals width=1}
The ratio $c/a$ of eight hexagonal metals at 25 to 27 °C, computed from the cells in an old collection of powder patterns [@swanson1953a; @swanson1953; @swanson1954; @swanson1955]. The line is the ratio of hard balls, 1.633.
:::

Magnesium comes closest, and it misses by 0.6 percent (@fig:ccp-axis-ratio-of-metals). Most of the others are a little flat: the layers lie closer than balls would allow. Zinc and cadmium are far too tall. There the six neighbours in the layer are near, and the six in the layers above and below are much farther away.

No one of the eight hits the line. So in a hexagonal metal the twelve neighbours are only nearly equal. The cubic stack is different. There the symmetry forces all twelve to one distance, because the axes of order 3 turn one neighbour into another. A ratio of its own is not possible.

::: example ex:ccp-magnesium (Twelve neighbours that are six and six)
The cell of magnesium at 25 °C has $a = 320.93$ and $c = 521.03$ pm [@cod9012001]. How far away are the neighbours, and is the metal denser or less dense than balls would say?

*Axis ratio.* $521.03/320.93 = 1.6235$. Balls ask for 1.633, so magnesium is flat by 0.6 percent.

*In the layer.* Six neighbours at $a = 320.9$ pm.

*In the next layers.* The place above the middle of a triangle lies $a/\sqrt3 = 185.3$ pm to the side and $c/2 = 260.5$ pm higher. The distance is
$$ \sqrt{\qty{185.3}{}^2+\qty{260.5}{}^2} = \qty{319.7}{pm} . $$
Three neighbours above and three below. They are 1.2 pm nearer than those in the layer, or 0.4 percent.

*Density.* Two atoms in the volume $\frac{\sqrt3}{2}a^2c = 4.647\times10^7$ pm³ give $2\times24.31/(4.647\times10^7\times6.022\times10^{-7}) = 1.737$ g/cm³. The table has 1.740 [@hubbell2004].

Is it hcp? The arrangement is, and everybody calls it so. In the strict sense of @def:ccp-close-packing only a crystal with the ratio 1.633 would be one. Words of chemistry are often a little wider than their definitions.
:::

## From a radius to a density {#sec:ccp-density}

Turn the sum round. Give yourself a radius, a molar mass and a pattern. The density follows:
$$ \varrho = \frac{\varphi\,M}{N_\mathrm{A}\cdot\frac43\pi r^3} . $$ {#eq:ccp-density}

One ball weighs $M/N_\mathrm{A}$, and it owns its own volume divided by the filled share. That is all that this formula says.

::: figure fig:ccp-radius-to-density {fig=m2-03-radius-to-density width=1}
Twenty-three metals. Along the axis below: the density from half the distance of neighbours, the molar mass and the pattern [@swanson1953a; @swanson1953; @swanson1954; @swanson1955; @swanson1955a]. Along the upright axis: the density in a table [@hubbell2004]. The line means "both are equal".
:::

All 23 points lie on the line, from magnesium to osmium, over a factor of thirteen (@fig:ccp-radius-to-density). The largest difference is one percent, for titanium. Is this a triumph for the balls? Look at it twice. The radius was taken from the cell of the same metal. So the picture does not test whether atoms are round. It tests whether a real piece of metal, which somebody weighed, is built from this cell *all the way through*, without large holes and with nothing in between. It is.

The real test of balls was the one before, with the ratio 1.633. And there the metals did not fully obey.

Do you want to go the other way? From the edge and the density you can count the atoms in the cell, and the count tells you the pattern. That is how one tells a face-centred cube from a body-centred one without a picture (@fig:ccp-check-which-metal).

::: figure fig:ccp-check-which-metal {fig=m2-03-check-which-metal width=1}
Three metals with a cubic cell. The edge, the molar mass and the density of each are given. The pattern is missing.
:::

::: check chk:metals-as-balls
1. Count the atoms in the cell of each metal in @fig:ccp-check-which-metal, and name the pattern.
2. A book says: "The radius of copper is 127.8 pm." Which measurement stands behind this number, and what was done to it afterwards?
3. In a hexagonal metal $c/a$ is 1.58. Which neighbours are nearer, those in the layer or those in the next layers?
:::
