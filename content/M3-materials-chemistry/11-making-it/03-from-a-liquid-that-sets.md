---
title: From a liquid that sets
---

Jelly in a bowl was a liquid an hour ago. Now it stands and trembles, and it is still nearly all water. It did not freeze. It has set.

## A net in the water {#sec:rte-net}

In a jelly long chains hold each other and form a net. In the liquids of this section tiny solid particles or small molecules do this. They swim, they meet, and some of them stay together. The groups grow. At one moment a single group reaches from wall to wall, and the liquid can flow no more (@def:gel-gel-point). M2 has told how this becomes an oxide (@def:mks-sol-gel). Here we ask what form it gets.

::: figure fig:rte-net {fig=m3-11-net-in-water width=1}
From single units to a net. In the third picture one group reaches from the left to the right. The number of units is the same in all three. A flat model.
:::

It is a wonderful way for a form. The liquid runs into each corner of a mould, and nothing has to be hot. A second gift is the mixing, for in a liquid the partners are near each other from the beginning. But count how much solid there is.

## A shrinking body {#sec:rte-gel-shrinks}

::: example ex:rte-gel (From a wet gel to a dense solid)
*Given.* A wet gel has 5 percent of its volume as solid net. The rest is liquid. The liquid leaves, and in the end all pores are gone, too. How long is a rod that was 100 mm long at the start?

*Think of the solid.* Its volume does not change. At the start it is 0.05 of the body, and at the end all of it. So the volume of the body falls to 0.05.

*The length.* It shrinks equally in all three directions, so the length goes with the third root:
$$ \frac{L}{L_0} = \qty{0.05}{}^{1/3} = \qty{0.37}{} . $$
The rod is 37 mm long.

*Look back.* Only a twentieth of the volume is left, and still more than a third of the length. The third root makes large changes look small. When you see that a thing got shorter by a tenth, more than a quarter of its volume is gone.
:::

::: figure fig:rte-gel-shrinks {fig=m3-11-gel-that-shrinks width=1}
Length of a body without pores against the share of solid at the start. A gel stands far left, a pressed powder in the middle.
:::

A body that must become a third as long, and evenly at all places, asks for trouble.

## The water pulls {#sec:rte-water-pulls}

Why does the net not stay as it is and let the water go? Because the water does not go quietly. When the surface of the water gets into the pores, it is curved in each of them, and a curved surface pulls (@eq:crv-laplace).

::: figure fig:rte-water-pulls {fig=m3-11-water-pulls-the-walls width=1}
A pore that dries. The surface of the water hangs between the walls and draws them together. In a narrow pore the pull is stronger.
:::

Take a round pore with a radius of 10 nm and water with $\gamma = \qty{0.072}{N/m}$ that wets the wall. The pull is
$$ \Delta p = \frac{2\gamma}{r} = \frac{2\times\qty{0.072}{N/m}}{\qty{10e-9}{m}} = \qty{14}{MPa} . $$ {#eq:rte-pull}
This is 140 times the pressure of the air. A steel net would laugh at it. A net of loosely joined particles gives way and folds up.

If all of the gel folded up at the same speed, no harm would come. But it dries from outside. The outer skin wants to be short, while the wet inside is still long. So the skin is in tension. You have seen the result on the ground of a dry pond.

## Thick cracks, thin holds {#sec:rte-thick-cracks}

Now a strange fact: a thin film of the same gel on glass often stays whole. It also shrinks, and the glass holds it fast, so it is in tension, too. Why does it not crack?

Remember who pays for a crack. A crack costs energy for each square metre of its faces, and the tension in the piece has to pay @eq:tou-k-and-g. In a film of the thickness $h$ under the stress $\sigma$, each square metre of film holds the energy $h\,\sigma^2/(2E)$. A thinner film holds less. A crack can free only what is near it, about as far as the film is thick. Below a certain thickness the film cannot pay.

::: derivation der:rte-crack-thickness (How thin is thin enough?) {lean="none: an estimate with a chosen factor"}
1. Take a crack that runs through a film on a stiff ground. It frees the stress on both sides of itself, over a width of about $h$ on each side.
2. For each metre of crack, the volume that gets free is $2h\times h$. With the energy $\sigma^2/(2E)$ in each cubic metre this gives $h^2\sigma^2/E$.
3. The crack costs $h\,G_\mathrm{c}$ for each metre.
4. It can run when the gain is larger than the cost:
$$ h > \frac{E\,G_\mathrm{c}}{\sigma^2} . $$ {#eq:rte-thin-enough}
5. *Test.* For a strong pull $\sigma$ the film must be thinner. For a tougher film it may be thicker. The factor in front is only of the order of one, because the width in step 1 is a guess.
:::

With $E = \qty{1}{GPa}$ and $G_\mathrm{c} = \qty{0.1}{J/m^2}$ as chosen numbers for a weak gel, and the pull of 14 MPa from above, $h$ comes out as half a micrometre. So the way through a gel is good for skins, threads and powders. If somebody needs a block, the pores must stay open and the surface of the liquid must be avoided. The bet of Kistler and Learned was won in this way, and the result was the first aerogel [@wikipediaaerogel2026].

::: figure fig:rte-check-crack-or-powder {fig=m3-11-check-crack-or-powder width=1 kind=table}
For the first question below. Four pieces of the same wet gel.
:::

::: check chk:from-a-liquid-that-sets
1. Which pieces of @fig:rte-check-crack-or-powder will crack when they dry, and which will not? Put them in order of the danger.
2. A wet gel has 10 percent of solid. After drying and heating it is dense. By what factor is it shorter? Is it half as short as the gel with 5 percent?
3. Somebody lets a gel dry in a closed box with a small hole, so that the drying is slow. What gets better by this? Think of the skin and the inside.
:::
