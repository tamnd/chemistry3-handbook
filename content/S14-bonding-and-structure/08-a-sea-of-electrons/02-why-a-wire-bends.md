---
title: Why a wire bends
---

A picture is worth something when it explains more than it was made for. We made the pool to say what holds copper together. Now let us push.

## The same push twice {#sec:met-same-push}

@fig:met-pool-and-salt has two solids, and the upper layers of both move sideways by one place. Look at one particle of the upper layer in each solid. Who are its neighbours below, before the push and after it?

::: figure fig:met-pool-and-salt {fig=s14-08-pool-and-salt width=1 interactive=slide-a-layer}
The upper layers of a metal and of a salt move by one place. In the metal nothing has changed for a core. In the salt each ion meets an ion with its own sign.
:::

In salt a plus stood above a minus. After the push it stands above a plus. The hold turns into a push, and the crystal opens.

In copper a core stood above cores, with the pool in between. After the push it stands above other cores, and the pool is still in between. No core has a wrong neighbour, because there is only one kind of core. So the layers hold as before, and the wire has a new shape.

That is the answer to the question of the opening. Salt needs an order of plus and minus, and a push spoils the order. A metal needs cores with a pool between them, and a push does not spoil that.

::: pitfall pit:met-all-at-once (A real layer does not jump in one piece)
The picture lets a whole layer move at once. In a real wire the slide starts at a fault in the lattice and runs on from row to row, as a fold runs through a carpet. That is why your fingers are strong enough. The start and the end are those of the picture.
:::

## Four neighbours or six {#sec:met-four-or-six}

How do equal balls lie in a layer? Coins are a good model, and the home lab of this chapter uses them. @fig:met-two-ways-to-lay-coins shows two ways.

::: figure fig:met-two-ways-to-lay-coins {fig=s14-08-two-ways-to-lay-coins width=1}
Equal coins in square rows and in packed rows. The marked coin touches four others on the left and six on the right.
:::

In square rows each coin lies beside a coin of the next row. In packed rows each coin lies in the hollow between two coins of the next row. A coin has more neighbours then, and less of the table is left free. How much less?

::: example ex:met-coins (How much of the table is covered?)
*Square rows.* Give each coin its own square tile. The tile is as wide as the coin. With the width $w$ the tile has the area $w \times w$. The coin has the area $\pi/4 \times w \times w$. So the covered share is
$$ \frac{\pi}{4} = \qty{0.785}{}. $$

*Packed rows.* The rows are closer. From one row to the next it is only $0.866\,w$, because the centres of three coins make a triangle with equal sides. The tile is as wide as before but less high.
$$ \frac{\qty{0.785}{}}{\qty{0.866}{}} = \qty{0.907}{} $$

So 78.5 percent of the table is covered in square rows, and 90.7 percent in packed rows. @exr:met-covered-share asks for the exact number.
:::

A core in a pool is pulled from all sides, so the cores of most metals come as close as they can. Packed layers are common. The next step is to lay one layer on the other.

## Twelve {#sec:met-twelve}

Lay a second packed layer on the first. Its balls do not stand on top of balls. They sit in the hollows, and each ball touches three balls of the layer under it. @fig:met-layer-on-layer builds it up.

::: figure fig:met-layer-on-layer {fig=s14-08-layer-on-layer width=1}
One ball and its neighbours, from above. First six in its own layer, then three in the layer under it, then three in the layer above it.
:::

Count them: six beside it, three under it and three above it. That makes 12. No way of packing equal balls gives a ball more neighbours that touch it. Copper, silver, gold and aluminium have 12 neighbours [@swanson1953a]. In copper all 12 are 256 pm away. Iron at room temperature is less crowded, and @exr:met-density-of-iron looks at it.

The third layer has a choice. Its balls can sit exactly above the balls of the first layer, or above hollows of the first layer that are still free. Turn the stack in @fig:met-stack-three-layers and look for the difference.

::: figure fig:met-stack-three-layers {fig=s14-08-stack-three-layers width=1 interactive=turn-the-stack}
Two ways to lay the third layer. In A it lies exactly above the first one. In B it lies above hollows that the second layer has left free.
:::

Magnesium takes the first way, and copper takes the second [@swanson1953a]. Chemists call both of them *[close packing]{.idx}*. In both ways each ball has 12 neighbours, and in both ways the layers can slide.

## From a bar to a wire {#sec:met-bar-to-wire}

Nobody finds a wire in nature. People pull it. They start with a thick bar and pull it through a hole that is a little too small. The bar comes out thinner and longer. Then comes the next hole. What do the crystals do?

A bar of copper is not one crystal. It is made of many small crystals that grew into each other when the metal became solid. @fig:met-drawn-to-a-wire shows what the holes do to them.

::: figure fig:met-drawn-to-a-wire {fig=s14-08-drawn-to-a-wire width=1}
A bar goes through a hole and becomes thinner and longer. The crystals in it become long too. The crystals are drawn much too large.
:::

In each crystal many layers slide, a little here and a little there. The crystals become long and thin. None of them has to split. With salt you cannot do this, and nobody has ever sold salt as a wire.

## One step further

Can we check that copper takes the way with 12 neighbours? A balance can do it. X-rays give a small cube that repeats in all directions. You saw such a cube for salt in Chapter 3. For copper its edge is 361.5 pm [@swanson1953a], and @fig:met-cube-of-copper shows what is in it.

::: figure fig:met-cube-of-copper {fig=s14-08-cube-of-copper width=1}
The small cube that repeats in copper. Eight corners with one eighth of an atom, and six faces with one half: together four atoms.
:::

::: example ex:met-density-from-the-cube (Foretell a density)
*How many atoms?* An atom at a corner lies in eight cubes, so one eighth of it counts. An atom on a face lies in two cubes, so one half counts.
$$ 8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4 $$

*Mass.* One atom has the mass 63.55 u. Four atoms have $4 \times 63.55 \times 1.6605 \times 10^{-24}$ g, and this is $4.2210 \times 10^{-22}$ g.

*Volume.* The edge is 361.5 pm, or $3.615 \times 10^{-8}$ cm. The cube has $4.7242 \times 10^{-23}$ cm³.

*Density.*
$$ \frac{\qty{4.2210e-22}{}\ \mathrm{g}}{\qty{4.7242e-23}{}\ \mathrm{cm^3}} = \qty{8.93}{}\ \mathrm{g/cm^3} $$
:::

With two atoms in the cube the result would be 4.47, and with five it would be 11.2. @fig:met-density-from-the-cell compares these numbers with the balance.

::: figure fig:met-density-from-the-cell {fig=s14-08-density-from-the-cell width=1}
The density of copper from counting, for one, two, four and five atoms in the cube, and the densities that people found with a balance.
:::

Now the balance. In pieces of copper that people weighed, one cubic centimetre had between 8.83 and 8.94 g, and mostly about 8.89 g [@nbs1918a]. A real piece has tiny flaws and a little oxygen in it, so it is a bit lighter than a perfect crystal. So four atoms in the cube are right, and our picture of the packing passes the test.

::: check chk:why-a-wire-bends
1. @fig:met-check-neighbours shows two patterns. How many neighbours touch the marked ball in each of them?
2. In a layer of a metal the cores push each other, because they are all positive. Why does the layer not fly apart when it slides?
3. Somebody hits a lump of sulfur, and it breaks into bits. Somebody hits a lump of lead, and it becomes flat. Which of the two has a pool? (Lead is poisonous. Nobody needs to do this again: the answer is in the question.)
:::

::: figure fig:met-check-neighbours {fig=s14-08-check-neighbours width=1}
For the first question of the check. Two patterns of equal balls.
:::
