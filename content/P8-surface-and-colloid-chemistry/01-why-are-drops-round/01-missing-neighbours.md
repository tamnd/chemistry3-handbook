---
title: Missing neighbours
---

Take a glass of water and go down to the molecules in your mind. Each one is pulled by the ones around it. In the middle of the glass a molecule has neighbours on every side. At the top it has none above it. That is all the difference there is. Can this small lack round a drop?

## Inside and at the edge {#sec:dro-inside-and-edge}

::: figure fig:dro-look-here-first {fig=p8-01-look-here-first width=1}
A cut through a simple liquid. The dark molecule in the middle touches six others in this flat drawing. The one at the edge touches four. The two missing lines are what a surface costs.
:::

In @fig:dro-look-here-first count the lines, and not the arrows of a force. Each line is a pair of neighbours that attract each other. To pull a pair apart takes energy. So a molecule with many neighbours sits low, and a molecule with few neighbours sits higher. A molecule at the edge sits higher than one inside.

Now make the surface larger. A drop that is pulled out flat has more edge than before. The new edge needs molecules, and they come from the inside. Each one that comes up gives up a part of its neighbours. Somebody has to pay for that. If nobody pays, the drop does not get flatter.

Turn it round. A drop that makes its surface smaller sends molecules back inside. They find neighbours again, and energy is set free. So a drop gets rid of edge whenever it can. It ends in the shape that has the least surface for its volume. That shape is the ball. *No force points at the middle of the drop and calls the molecules in. The ball is what is left when no more edge can be saved.*

You may have read that the molecules at the surface are "pulled inwards". For a moment, a molecule at the edge does feel a pull towards the liquid when it moves out. But the surface of a quiet glass of water does not sink. The molecules there are at rest on average, so the mean force on them is zero. The price is an energy, and it is better to think of it as a count of neighbours.

::: definition def:dro-surface-energy (Surface energy) {lean="none: a definition of a measured quantity"}
Work is needed to make a new surface at a fixed temperature. The work for each unit of new area is the surface tension $\gamma$:
$$ \mathrm{d}G = \gamma\,\mathrm{d}A. $$ {#eq:dro-price-of-area}
The product $\gamma A$ is the part of the Gibbs energy that belongs to the surface. In this volume we call it the **surface energy** of a piece of matter.
:::

Volume P1 has the tension of three liquids in a table. Here we ask what sets it. The definition speaks of the Gibbs energy, because temperature and pressure are fixed, and then the Gibbs energy is what falls by itself (P3 Chapter 6). There is also heat in the bill. We leave it out until @sec:dro-a-surface-takes-heat, and there it repairs something.

## The skin that is not there {#sec:dro-trade-places}

The word "tension" makes one think of a skin. A drum has a skin, and so has a balloon. It is made of another stuff than the inside, it stays at its place, and it gets tighter when you stretch it. None of this is true for water.

::: figure fig:dro-trade-places-at-the-edge {fig=p8-01-trade-places-at-the-edge width=1}
Four moments of the same few molecules. The marked one is inside, comes to the edge, stays there for a while and goes back. In each picture the number of missing neighbours at the edge is nearly the same. Drawn by hand.
:::

@fig:dro-trade-places-at-the-edge follows one molecule. In a liquid all molecules wander, and the ones at the edge are no exception. A molecule of the "skin" is in the next moment a molecule of the inside. What stays is only the count: so many molecules for each square metre stand at the edge, and each of them lacks a part of its neighbours. It is like the last row in a full theatre. The people in it change, and the row stays.

So the surface of a liquid does not get tighter when it grows. A film of twice the size has twice the molecules at its edge, and each new square metre costs the same as the first one. A rubber skin is different, because in rubber the same molecules get stretched more and more.

## Cut a block {#sec:dro-cut-a-block}

What is the price in numbers? Cut a block of liquid in two, with a knife that exists only on paper. Along the cut each molecule loses the neighbours of the other side.

::: figure fig:dro-price-of-one-square {fig=p8-01-price-of-one-square width=1}
One cut makes two faces. The energy of the broken pairs is shared by both. In a stack like this one each molecule loses one neighbour out of six.
:::

We know how strongly a molecule is held in all, because that is what evaporation costs. A molecule that goes from the liquid to the gas loses all its neighbours. A molecule that goes from the inside to the edge loses a share of them. If it loses a sixth of its neighbours, it should cost a sixth of the energy.

One small correction comes first. The 44.0 kJ that a mole of water takes at 25 °C [@webbook2026] do two things. They separate the molecules, and they push the air aside to make room for the vapour. The second part is $RT$, about 2.5 kJ/mol. It has nothing to do with neighbours, so we take it off. 41.5 kJ/mol are left.

::: example ex:dro-price (What should a square metre cost?)
Estimate the tension of water at 25 °C from the energy that holds its molecules, 41.5 kJ/mol.

*One molecule.* $41{,}500/(6.022\times10^{23}) = 6.89\times10^{-20}$ J.

*Its place.* One molecule has 0.0300 nm³ of the liquid. A cube of this size has a face of 0.0966 nm², or $9.66\times10^{-20}$ m².

*The share.* In a stack of cubes a molecule has six neighbours and lacks one at the edge. This gives
$$ \gamma \approx \frac16\times\frac{\qty{6.89e-20}{J}}{\qty{9.66e-20}{m^2}} = \qty{0.119}{J/m^2} = \qty{119}{mJ/m^2}. $$
A molecule in ice has only four neighbours. If it lacks one of the four, the result is 179 mJ/m².

*Measured* are 72.0 mJ/m² [@iapws2014]. The estimate has the right size, and it is too high by a factor of 1.7 or 2.5.
:::

That is not bad for a method with no measurement of a surface in it. It tells you at once that the surface of a liquid costs tenths of a joule and not a hundred joules, and that the price has to do with evaporation. How does it do for other liquids?

::: figure fig:dro-estimate-against-measured {fig=p8-01-estimate-against-measured width=1}
Estimate and measured tension for five liquids. The bar goes from a sixth to a quarter of the energy that holds a molecule. The dot is the measured tension. Nitrogen at 77 K, the others at 25 °C. Computed from the tables of NIST.
:::

| Liquid | holds a mole, kJ | place of one, nm² | a sixth, mJ/m² | measured, mJ/m² |
| ------------------ | ------------ | ------------ | ------------ | ------------ |
| nitrogen, 77 K | 4.94 | 0.149 | 9.1 | 8.9 |
| hexane | 29.1 | 0.363 | 22 | 17.9 |
| benzene | 31.4 | 0.280 | 31 | 28.2 |
| methanol | 35.0 | 0.166 | 58 | 22.1 |
| water | 41.5 | 0.0966 | 119 | 72.0 |

Table: The energy that holds a mole of molecules, without the work against the air, and what the rule of one sixth makes of it. All at 25 °C but nitrogen. Computed from [@webbook2026].

For nitrogen, hexane and benzene the rule is good to about a quarter. For methanol it is wrong by more than a factor of two. Methanol has two ends, and P1 Chapter 14 has shown what it does with them. It turns the end without a hydrogen bond to the air and keeps the good end in the liquid. So it reaches the edge and loses little. *A molecule that can turn makes its own surface cheap.* Water does a little of this too. In Chapter 4 a soap does it so well that it changes the surface of the water that it swims in.

The good agreement of nitrogen is partly luck. A liquid is no stack of cubes, and we have left out the heat. Keep the rule as an estimate: *the surface energy of a molecule is a tenth to a sixth of what it costs to take the molecule out*, if the molecule cannot hide its good side.

## Three views of one drop {#sec:dro-three-views}

::: figure fig:dro-three-views-drop {fig=p8-01-three-views-drop width=1}
A falling drop, the molecules at its edge, and the sentence in symbols. All three say that edge costs energy.
:::

In this volume you will move between these three views all the time. You see a round drop. You think of molecules at the edge that lack neighbours. You write $\gamma A$ and look for the way in which the system makes it small.

::: figure fig:dro-check-corner {fig=p8-01-check-corner width=0.8}
A small cube of 27 balls for the question below. Three of them have a letter.
:::

::: check chk:missing-neighbours
1. In the cube of @fig:dro-check-corner each ball inside touches six others. How many does each of the lettered balls touch? Which one is the easiest to take away?
2. A friend says: "Mercury is heavy, so its drops are round because of their weight." What does weight do to a drop?
3. You estimate the tension of a liquid from its heat of boiling and get 60 mJ/m². The measured value is 24. What do you guess about its molecule?
4. The energy in @ex:dro-price came down from 44.0 to 41.5 kJ/mol. What was the rest for?
:::
