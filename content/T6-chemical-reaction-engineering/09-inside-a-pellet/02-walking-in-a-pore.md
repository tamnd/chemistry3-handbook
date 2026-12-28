---
title: Walking in a pore
---

A molecule stands at the mouth of a pore. The middle of the bead is 2 mm away. It does not know this. It is hit from one side and from the other, and it goes where the last blow sends it. Three things make its walk in the bead slower than a walk outside: most of the room is taken, the way has bends, and the walls stand close. We take them one after the other.

## Bends and dead ends {#sec:pel-bends}

::: figure fig:pel-ways-with-bends {fig=t6-09-ways-with-bends width=1}
A straight pore and a real one through the same thickness. The real one is about twice as long, and it has a narrow place and a dead end.
:::

*The room.* Half of our bead is solid. Where solid is, nobody walks. So through each square millimetre of a cut goes only half of what would go through free fluid.

*The bends.* The pore on the right in @fig:pel-ways-with-bends is twice as long as the piece is thick. This costs twice. First, the level falls over twice the way, so the slope is half as steep, and by Fick's law each pore carries half. Second, a long pore takes up twice the volume, so the same volume of pores makes only half as many of them. Two halves are a quarter.

*Narrow places and dead ends.* A narrow place holds back the crowd behind it. A dead end can fill up, but nothing passes through it.

How much does a real net of pores lose? Have a look at one. In @fig:pel-pore-in-space each pore goes from one knot to the next, and chance has closed 40 of each 100.

::: figure fig:pel-pore-in-space {fig=t6-09-pore-in-space width=1 interactive=pel-pore-in-space}
A block of 63 knots with 138 pores. Of each 100 pores, 40 are closed. The shortest way from left to right has nine steps in place of six. Computed for a model. On screen you can turn the block and close more pores.
:::

You have lost 40 percent of the pores, and *70 percent* of what went through before. The loss is larger than the share of the closed pores, because a closed pore also spoils its neighbours. On screen, go on closing. Long before the last pore is shut, nothing passes any more.

All of this goes into one number, the *factor of the bends*. It says how many times less gets through than through straight pores with the same volume. Nobody can read it off from a picture. It is measured, and for many catalysts it lies between 2 and 7 [@davis2003]. If nothing is known about a bead, the same book proposes 4 for the bends and one half for the share of the pores.

## When the wall is closer than the neighbour {#sec:pel-walls-close}

For a gas there is one more thing. In the air around you a molecule flies about 60 nm before it hits another one. Now put it into a pore of 10 nm.

::: figure fig:pel-wall-or-neighbour {fig=t6-09-wall-or-neighbour width=1}
A gas in a wide pore and in a narrow one. In the wide pore the molecule turns when it meets a neighbour, in the narrow one when it meets the wall.
:::

It will not meet a neighbour (@fig:pel-wall-or-neighbour, right). It flies from wall to wall, and each wall sends it off in a new direction. Its steps are as long as the pore is wide, and no longer. In Volume T2 the coefficient of a gas came from the length of its steps and its speed, $D \approx \tfrac13\lambda\bar v$ (@eq:stw-gas-d). Put the width of the pore $d$ in place of $\lambda$:
$$ D_\text{wall} \approx \tfrac13\,d\,\bar v . $$ {#eq:pel-wall-coefficient}

This is diffusion *with the walls*. It has the name of Knudsen, who studied it. It differs from the usual kind in two ways. A higher pressure does not slow it down, because the neighbours do not matter. And a narrow pore makes it slow by itself.

Often a molecule meets both, neighbours and walls. Each of them is a hindrance, and hindrances add up like resistors in a row:
$$ \frac1D = \frac{1}{D_\text{free}} + \frac{1}{D_\text{wall}} . $$ {#eq:pel-two-hindrances}

*And in a liquid?* There the neighbours touch. A step is shorter than a molecule is wide, and a wall at a distance of 10 nm changes little. Only a molecule that is nearly as large as the pore feels the walls.

## One coefficient for the bead {#sec:pel-one-coefficient}

We do not want to follow each lane. We want to treat the bead as if it were one even stuff in which A diffuses, only more slowly.

::: definition def:pel-effective-diffusivity (Effective diffusivity) {lean="none: a definition"}
The **effective diffusivity** $D_\mathrm{eff}$ of a substance in a porous body is the number that makes Fick's law true for the whole body:
$$ J = -D_\mathrm{eff}\,\frac{\mathrm{d}c}{\mathrm{d}x} . $$ {#eq:pel-fick-in-a-bead}
$J$ is the flux through a cut, counted for its *whole* area, solid and pores together. $c$ is the concentration in the fluid in the pores. The unit of $D_\mathrm{eff}$ is $\mathrm{m^2/s}$.
:::

With the three hindrances we can estimate it:
$$ D_\mathrm{eff} = D\times\frac{\text{share of the pores}}{\text{factor of the bends}} , $$ {#eq:pel-estimate-of-d-eff}
where $D$ is the coefficient in a straight pore, with the walls in it.

::: example ex:pel-way-into-our-bead (The coefficient of our bead)
*The question.* Our bead has half of its volume as pores, 10 nm wide. We give it a factor of the bends of 2, the kind end of what is found. What is $D_\mathrm{eff}$ for a small molecule in warm water, and what is it for a gas?

*In water.* We take $D = \qty{4.0e-9}{m^2/s}$. Water itself wanders as fast as this in water of 50 °C [@dietrich2018]. The walls do not matter. So
$$ D_\mathrm{eff} = 4.0\times10^{-9}\times\frac{0.5}{2} = \qty{1.0e-9}{m^2/s} . $$
Keep this number. It goes with our bead to the end of the chapter.

*In a gas.* We take $D_\text{free} = \qty{1.0e-5}{m^2/s}$ and $\bar v = \qty{475}{m/s}$, the mean speed of nitrogen at 25 °C. The walls give $\tfrac13\times1.0\times10^{-8}\times475 = \qty{1.6e-6}{m^2/s}$. Both together, by @eq:pel-two-hindrances, give $\qty{1.4e-6}{m^2/s}$. A quarter of it is $\qty{3.4e-7}{m^2/s}$.

*Look back.* In the liquid the bead is 4 times slower than the free fluid, and in the gas 29 times. The gas pays for the narrow walls (@fig:pel-three-coefficients). All the same it is still three hundred times faster than the liquid.
:::

::: figure fig:pel-three-coefficients {fig=t6-09-three-coefficients width=1}
How fast A spreads: free, in one narrow pore, and in the bead. Each line of the axis is a factor of ten.
:::

*How far can you trust it?* If you know nothing about the bends, you take 4, and the truth lies between 2 and 7. So the estimate is right to a factor of about two, and if the share of the pores is a guess as well, to a factor of three. That sounds bad. You will see in @sec:pel-one-number that only the *root* of $D_\mathrm{eff}$ counts, and the root of three is 1.7. For a first decision about a bead that is often enough.

## The price of a narrower pore {#sec:pel-narrower-pores}

@eq:pel-wall-of-a-pipe made a promise: narrower pores, more walls. Here is the bill.

::: figure fig:pel-check-smaller-pore {fig=t6-09-check-smaller-pore width=1}
Two beads with the same volume of pores. The right one has five times the walls, and a gas gets on in it more than four times as slowly.
:::

From 10 nm to 2 nm the walls grow from 200 to 1,000 m² in each gram (@fig:pel-check-smaller-pore). But the coefficient of a gas falls from 3.4 to 0.77 times $10^{-7}\ \mathrm{m^2/s}$. You have built five times as many workshops and made the road to them four and a half times worse. Was it worth it? If the reaction is slow, A has time to get everywhere, and it was. If the reaction is fast, it was not. So we must now ask what *slow* and *fast* mean here, and for this we need the race.

::: check chk:pel-walking-in-a-pore
1. A pore goes three times as far as the piece is thick. By which factor does it carry less than straight pores with the same volume?
2. A gas is pressed to ten times the pressure. What happens to its coefficient in free space, and what in a pore of 2 nm?
3. For a bead, $D$ in the liquid is $\qty{1.2e-9}{m^2/s}$, and nobody knows more. Estimate $D_\mathrm{eff}$. Between which two values could it lie if the factor of the bends is between 2 and 7?
4. Look at @fig:pel-check-smaller-pore. Somebody needs the bead for a *liquid* with small molecules. Which bead would you take, and why is the answer easier than for a gas?
:::
