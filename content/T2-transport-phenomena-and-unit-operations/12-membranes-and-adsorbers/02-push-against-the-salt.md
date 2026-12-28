---
title: Push against the salt
---

You press on the sea with 10 bar, and you wait for fresh water on the other side. What did you write down?

## Three ways for the water {#sec:mbr-three-ways}

::: figure fig:mbr-osmosis-three-ways {fig=t2-12-osmosis-three-ways width=1}
Sea water on the left, fresh water on the right, and three pressures. The arrow shows the water. At 26 bar it stands still.
:::

The water goes *into the sea water*. It does so at 10 bar as it does with no pressure at all, only more slowly. At 26 bar the flow stops. Only beyond 26 bar does it turn round, and fresh water comes out (@fig:mbr-osmosis-three-ways). This is **reverse osmosis**.

Why does a push that is too small not give at least a few drops? The pressure is not what counts, but the chemical potential of the water on both sides. The salt has lowered it in the sea water. The first 26 bar only lift it back to where the fresh water stands.

::: figure fig:mbr-push-against-the-salt {fig=t2-12-push-against-the-salt width=1 interactive=mbr-push-against-the-salt}
The flow through a membrane against the pressure, computed with the model of this section. Below zero the water runs into the sea water. In the web edition you move the pressure and the salt.
:::

The line in @fig:mbr-push-against-the-salt goes through zero at the osmotic pressure and not at the origin. That is the whole difference between a membrane and a filter. The water of a well with little salt has a small osmotic pressure, and its line begins far to the left.

## Dissolve, walk, leave {#sec:mbr-dissolve-and-walk}

Between the two waters lies a skin of plastic. It has no holes that you could see, not even with the best microscope. How does water get through?

::: figure fig:mbr-dissolve-walk-leave {fig=t2-12-dissolve-walk-leave width=1}
The model of the skin. Water dissolves in it on the left, walks by the coin of Chapter 1 and leaves on the right. Salt does the same, but nearly no salt gets in.
:::

Think of the skin as a liquid that stands still. Water dissolves in it a little. On the side with the pressure there is a little more water in the skin than on the other side, so there is a slope, and the water walks down (@fig:mbr-dissolve-walk-leave). Salt could walk as well. But an ion is bound strongly to the water around it, and only weakly to a plastic. So nearly no salt dissolves in the skin.

::: figure fig:mbr-pores-of-four-sizes {fig=t2-12-pores-of-four-sizes width=1}
What each type of membrane holds back, on an axis in powers of ten. A filter with pores works by size. At the left end no pore is left, and the model of this section takes over. Sizes from [@wikipediareverseosmosis2026].
:::

Other membranes do have pores, and they work by size (@fig:mbr-pores-of-four-sizes). They hold back sand or germs. Table salt goes through most of them, and the finest ones hold back only a part of it.

Both walks are Fick's law with a jump at each face, as in Chapter 4. If you put all that you do not know into two numbers, two short rules are left.

::: law law:mbr-solution-diffusion (Two fluxes through a dense skin) {lean="none: a model of a skin, with limits; not a statement of mathematics"}
In the *solution-diffusion model* water and salt cross the skin without helping each other:
$$ J_\mathrm w = A\,(\Delta p - \Delta\Pi) , \qquad J_\mathrm s = B\,(c_\mathrm w - c_\mathrm p) . $$ {#eq:mbr-two-fluxes}
$J_\mathrm w$ is the volume of water for each square metre and hour, and $J_\mathrm s$ is the mass of salt. $\Delta p$ and $\Delta\Pi$ are the differences of the two sides. $c_\mathrm w$ is the salt at the wall on the side of the sea, and $c_\mathrm p$ is the salt in the fresh water.
:::

$A$ and $B$ belong to one membrane at one temperature. They are measured. The model says nothing about how large they are, and it fails when the skin has a crack.

Now look at what is *not* in the second rule. There is no pressure in it.

::: figure fig:mbr-water-up-salt-same {fig=t2-12-water-up-salt-same width=1}
The two fluxes and the salt in the fresh water against the pressure, for the membrane of @ex:mbr-flux. The water grows, the salt stays, and so the fresh water gets purer.
:::

## More push, purer water {#sec:mbr-purer}

A filter that is pressed harder lets more dirt through. A membrane does the opposite. The same salt walks through in each hour, and more water comes to thin it (@fig:mbr-water-up-salt-same).

::: example ex:mbr-flux (Four pressures)
A membrane has $A$ = 1.0 L/(m² h bar) and $B$ = 0.050 L/(m² h). These are our round numbers. The sea has 35 g/L and 26 bar. How much water comes through at 30, 40, 55 and 60 bar, and how much salt is in it?

*Water.* At 30 bar $J_\mathrm w = 1.0\times(30 - 26)$ = 4 L/(m² h). The others go the same way. We leave out the osmotic pressure of the fresh water, which is less than half a bar.

*Salt.* $J_\mathrm s = 0.050\times35$ = 1.75 g/(m² h), at each pressure.

*Salt in the water.* The fresh water is made of what comes through: $c_\mathrm p = J_\mathrm s/J_\mathrm w$, or 1.75/4 = 0.44 g/L.

| Pressure in bar | 30 | 40 | 55 | 60 |
| --- | ---: | ---: | ---: | ---: |
| water in L/(m² h) | 4 | 14 | 29 | 34 |
| salt in g/L | 0.44 | 0.13 | 0.060 | 0.051 |

*What does it say?* From 30 to 60 bar the pressure doubles, and the water grows 8.5 times. Only the part above 26 bar counts.
:::

At 60 bar the membrane holds back 99.85 percent of the salt. Real plants for sea water work between 40 and 82 bar, and those for water with less salt between 2 and 17 bar [@wikipediareverseosmosis2026].

## A roll, and the energy in the brine {#sec:mbr-roll}

A plant for a small town needs a thousand cubic metres each day. At 14 L/(m² h) this takes 3000 m² of membrane, close to half a football field. Nobody lays this flat on the floor. Two sheets with a net between them make a pocket, and the pocket is rolled up (@fig:mbr-roll-of-sheets).

::: figure fig:mbr-roll-of-sheets {fig=t2-12-roll-of-sheets width=1}
A module, cut open. Sea water goes in at the end and runs along the sheets. What passes the skin runs in the pocket, round and round, to the tube in the middle.
:::

The sea water never gets through as a whole. Plants take up to half of it as fresh water [@wikipediareverseosmosis2026]. The rest is *brine*. It leaves the roll with nearly all of its pressure, so it carries work away. In a good plant it gives this work back to the new sea water (@fig:mbr-brine-gives-back).

::: figure fig:mbr-brine-gives-back {fig=t2-12-brine-gives-back width=1}
One pump, one membrane, one exchanger of pressure. The brine leaves with 52 bar and pushes the new sea water before it goes back to the sea.
:::

How much does this save? Take half of the water. At the end of the roll the salt is twice as strong, so the last drop needs 52 bar. One pump gives this pressure to all the water, from the first drop on.

- *Without the return* you press two cubic metres to 52 bar for each cubic metre of fresh water. That is 2.89 kWh.
- *With the return* you pay only for what goes through, 1.44 kWh.
- *The least* is 1.00 kWh. It would need a pressure that grows along the roll, always a hair above $\Pi$.

::: figure fig:mbr-price-against-recovery {fig=t2-12-price-against-recovery width=1}
The work for a cubic metre of fresh water against the share of the sea water that is taken. Computed without losses in the pumps. The lowest curve is the least work.
:::

The two upper curves in @fig:mbr-price-against-recovery tell why plants stop near one half. If you take less, you must clean and press a lot of sea water for little. If you take more, the last drops need a huge pressure. And a real plant with 3 kWh also pays for flow above the balance, for pumps, for the cleaning of the sea water and for the way to the town. In one open study the stage with the membranes needs less than 3 kWh, and the whole plant more [@aumesquet2022].

::: check chk:push-against-the-salt
1. The water of a well has $\Pi$ = 3 bar. You press with 10 bar and then with 17 bar. How many times more water do you get?
2. A membrane in a plant gives water with more and more salt, and the flow *grows* as well. Which part of the model has failed?
3. At night a plant runs with 35 bar in place of 55 bar to save electricity. What happens to the salt in the fresh water?
4. Why does no plant take 90 percent of the sea water as fresh water? @fig:mbr-price-against-recovery helps.
:::

## A thin skin on a thick back {#sec:mbr-history}

In the middle of the 1950s sheets were known that held salt back. But so little water came through that nobody could use them [@wikipediareverseosmosis2026]. The flux of a dense sheet goes with one over its thickness, and a sheet that is thin enough breaks.

::: figure fig:mbr-history-thin-skin {fig=t2-12-history-thin-skin width=1}
Two sheets with the same thickness. On the left it is dense all through. On the right only the skin at the top is dense, and below it is full of pores. The sizes are not to scale.
:::

At the University of California in Los Angeles there was a student, Sidney Loeb, who had worked in industry before. With Srinivasa Sourirajan he made a sheet that was not the same on both sides. At the top it had a skin, and the rest was a sponge that only carried the skin. The sheet was as thick as before, and the way through the dense part was short (@fig:mbr-history-thin-skin). In 1965 a small town, Coalinga in California, got water from such membranes. Before that its drinking water had come by train [@wikipediasidneyloeb2026]. Their paper [@loebsourirajan1963] we know by its title only.
