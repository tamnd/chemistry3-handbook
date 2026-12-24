---
title: Two layers, two compositions
---

Two people share a room for years. They sleep under one roof and eat at one table, and still each has a life of his own. So it is with a liquid and the vapour above it. They have the same temperature and the same pressure. What they do *not* have in common is the mixture.

::: figure fig:fls-look-here-first {fig=t1-07-look-here-first width=1}
Look here first. A tank with a feed, a vapour that leaves at the top and a liquid that leaves at the bottom. The same two substances are in all three streams, in three different shares.
:::

## Count above, count below {#sec:fls-count}

Look into the cartridge. The liquid is a crowd of two kinds of molecules, propane and butane. They look alike: a chain of three carbon atoms and a chain of four. But the shorter one is held by its neighbours a little less, so it leaves the crowd more often. Above the liquid you therefore meet more propane than below.

::: figure fig:fls-vapour-is-richer {fig=t1-07-vapour-is-richer width=1}
Propane (red) and butane (grey) at 20 °C. In the liquid every second molecule is propane, and in the vapour four of five. The drawing shows the shares and not the distances: the real vapour is much thinner.
:::

Count in @fig:fls-vapour-is-richer. In the liquid it is one to one. In the vapour it is four to one. You will compute the four to one in the next section. For now it is enough to see the *direction*: the vapour is richer in the substance that leaves more easily, and the liquid is richer in the other one.

What if you look at the liquid alone, then at the vapour alone, and forget the feed? Then you cannot know how much of each there is. A bucket of vapour with four fifths of propane can come from a large tank or from a small one. The mixtures tell you *what* is where, and the balance tells you *how much*. This chapter needs both. That is all there is to it, and it is more than it sounds.

## Who leaves more easily? {#sec:fls-who-leaves}

You find the answer in a table. The substance with the higher vapour pressure at your temperature is the one that is richer in the vapour.

| Temperature, °C | Propane $p^*$, bar | Isobutane $p^*$, bar | Butane $p^*$, bar |
| ---: | ---: | ---: | ---: |
| −20 | 2.45 | 0.725 | 0.452 |
| −10 | 3.45 | 1.08 | 0.696 |
| 0 | 4.74 | 1.57 | 1.03 |
| 10 | 6.37 | 2.21 | 1.48 |
| 20 | 8.36 | 3.02 | 2.08 |
| 30 | 10.8 | 4.05 | 2.83 |
| 40 | 13.7 | 5.31 | 3.78 |

The numbers are from the tables of NIST [@nistvapour2026]. Isobutane has the same formula as butane, but its chain has a branch. All pressures here are whole pressures, so the pressure of the air is in them. A gauge that begins at zero in the open air shows 1 bar less.

::: figure fig:fls-two-pure-lines {fig=t1-07-two-pure-lines width=1}
The table as three lines. The dashed line is the pressure of the air at the sea. Where a line drops below it, the pure gas has no push left to leave its cartridge.
:::

::: example ex:fls-winter-gas (Two pure gases in the snow)
*The question.* It is −5 °C, and the air has 1.01 bar. Can a cartridge with pure butane feed a stove? And one with pure propane at −20 °C?

*Butane.* The table has 0.696 bar at −10 °C and 1.03 bar at 0 °C, so at −5 °C it is about 0.85 bar. That is less than the air has. The valve is open, and nothing comes out. If anything moves, it is air that goes in.

*Propane.* At −20 °C it has 2.45 bar. That is 1.4 bar more than the air, and the stove burns.

*Look back.* Then why is not every cartridge filled with propane? Look at the other end of the table. At 40 °C propane has 13.7 bar, and butane has 3.78. A bottle that can hold propane on a hot day has a thick wall and is heavy. The thin wall of a cartridge can carry only a part of it. So the makers mix.
:::

::: pitfall
**"The liquid pushes the gas out."** It does not. What pushes is the vapour. The liquid only refills it: some molecules leave through the valve, and others evaporate and take their places. When the pressure of the vapour is no higher than that of the air, the liquid may slosh as much as it likes.
:::

## What the shops sell {#sec:fls-shops}

@fig:fls-cartridges-of-the-shops has the mixtures of three makers. We asked our table one question about each: at which temperature is the pressure in the full cartridge just as high as that of the air at the sea?

::: figure fig:fls-cartridges-of-the-shops {fig=t1-07-cartridges-of-the-shops width=1}
Four cartridges and the lowest temperature at which gas still leaves the full one, computed from the pure pressures in the next section. The shares are from a page of the maker [@campingazcv300n2026; @primuswintergas2026] or of a shop [@optimusenergy2026]. We take them as shares of the mass. Pure butane is there to compare.
:::

One of these makers sells its mixture for nights down to −22 °C [@primuswintergas2026]. Our sum with three numbers from a table says −23 °C. That the two are so close is partly luck: a stove needs more than a pressure that is just enough, and the cartridge gets colder while it gives gas. But the direction is right. With the same share of propane, isobutane in the place of butane is worth five degrees, and eleven at the end, when the propane is gone.

## One ratio for each substance {#sec:fls-ratio}

"Richer in the vapour" is a word, and an engineer wants a number. Take the share in the vapour and divide it by the share in the liquid:

$$ K_\mathrm{J} = \frac{y_\mathrm{J}}{x_\mathrm{J}} . $$ {#eq:fls-ratio}

For the propane of @fig:fls-vapour-is-richer that is $0.80/0.50 = 1.6$, and for the butane $0.20/0.50 = 0.40$. If $K$ is above 1, the substance prefers the vapour. If it is below 1, it prefers the liquid. Can all the $K$ of a mixture be above 1? No. If every share were larger above than below, the shares of the vapour would add up to more than 1.

Where do you get the $K$? You can take a sample of both layers and measure. For many mixtures people have done it, and there are thick books with the results. For mixtures of similar molecules you can compute them, and this is the work of the next section.

::: figure fig:fls-check-who-is-richer {fig=t1-07-check-who-is-richer width=1}
For the questions. Two closed boxes with the same two kinds of molecules, a light one (open circles) and a heavy one (full circles). One box is the liquid of a tank and the other one the vapour above it, both pressed together so that you can count.
:::

::: check chk:fls-two-layers
1. Which box in @fig:fls-check-who-is-richer is the vapour? The light molecules leave more easily.
2. Compute $K$ for both kinds from the boxes.
3. At 20 °C a liquid has propane and isobutane. Which one is richer in the vapour? Is the answer another one at −20 °C?
4. Somebody takes gas from the *top* of a tank for a week and pours nothing in. In which direction does the mixture at the bottom change?
:::
