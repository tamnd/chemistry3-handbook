---
title: Where the curve crosses
---

Up to now more floors always gave a purer product. For ethanol and water this is wrong. You may build a tower as high as a mountain, and at the top come 90 percent of ethanol, and not one percent more. Why?

## A curve with a wall in it {#sec:dst-wall}

Here $\alpha$ is no constant any more. So the curve must be measured. In 2026 a group in Las Palmas published 43 points for ethanol and water at 101 kPa [@susialbadajoz2026]. We have put them into @fig:dst-curve-crosses.

::: figure fig:dst-curve-crosses {fig=t2-09-curve-crosses width=1}
Ethanol and water at 101 kPa. The points are measured [@susialbadajoz2026]. On the right the upper corner, enlarged. The curve meets the diagonal at $x = 0.90$ and goes on below it.
:::

At the left the curve is steep. The liquid with 1 percent of ethanol has a vapour with nearly 10 percent. There $\alpha$ is about 10. In the middle it is 1.9. At 80 percent it is 1.14, and at 90 percent the curve meets the diagonal. There $\alpha = 1$.

Now step upward from 5 percent with everything sent back, so with the largest steps that exist. After 6 stages you are at 80 percent. You reach 85 after 9 or 10 stages, 88 after 15, and 89 after 19 or 20. And 90 percent never comes. Each step is smaller than the one before, just as in the pinch. But this pinch does not go away with more reflux. It sits in the *curve*, and no line can move it.

::: definition def:dst-azeotrope (Azeotrope) {lean="none: a definition"}
An **azeotrope** is a liquid mixture whose vapour has the same composition as the liquid. At this place the curve meets the diagonal, and $\alpha = 1$.
:::

You have met it in Volume P3, where the total pressure has a highest or a lowest point (@sec:mix-azeotrope). For a tower it is a wall. On the left of it ethanol is the more volatile one. On the right of it *water* is, and the order is turned round. A column can come near the wall from both sides. It cannot go through.

By mass this mixture has 95.6 percent of ethanol, as Sydney Young wrote already in 1903, and it boils at 78.15 °C [@young1903, p. 218]. Do not mix up the two numbers: 90 percent of the *molecules* are 96 percent of the *mass*, because a molecule of water is so light.

## Low points and high points {#sec:dst-hill-valley}

::: figure fig:dst-hill-and-valley {fig=t2-09-hill-and-valley width=1}
Three lenses. On the left two alike liquids. In the middle two that push each other away: a lowest boiling point. On the right two that hold each other: a highest boiling point. Computed for invented pairs with one simple model.
:::

An azeotrope sits where the boiling point is lowest or highest (@fig:dst-hill-and-valley).

*Two that push each other away* leave the liquid more easily in a mixture than each one by itself. The mixture boils lower than each of the two. This is ethanol with water. In a column the azeotrope climbs, because it boils lowest, and it comes out at the *top*. The pure substance stays at the bottom. Which of the two it is depends on the side from which you start.

*Two that hold each other* boil higher in a mixture than each one by itself. Chloroform and acetone do this. Then the azeotrope stays at the *bottom*, and a pure substance leaves at the top.

::: figure fig:dst-azeotrope-in-table-29 {fig=t2-09-azeotrope-in-table-29 width=1}
Chloroform and acetone at 35.17 °C, measured in 1900 [@zawidzki1900]. On the left vapour against liquid, on the right the total pressure. Where the curve crosses the diagonal, the pressure is lowest. The two dotted lines show the place between 58 and 66 percent.
:::

@fig:dst-azeotrope-in-table-29 shows measured points of the second kind. At 58.1 percent of chloroform in the liquid the vapour has 56.3 percent, a little less. At 66.1 percent it has 68.2 percent, a little more. In between the two are equal, and a straight line between the points puts the place near 62 percent. This table is at one temperature. A lowest *pressure* at one temperature belongs to a highest *boiling point* at one pressure.

*How does one see it in a table before one builds?* Compute $\alpha$ for each row. If it goes through 1, you have your answer, and you have saved a tower.

## Three ways round {#sec:dst-ways-round}

A wall that you cannot climb you can walk round. Here are three ideas (@fig:dst-ways-round). They are ideas for a map and no instructions.

::: figure fig:dst-ways-round {fig=t2-09-ways-round width=1}
Three ways round an azeotrope: two towers at two pressures, a third substance, and a skin that sorts by another property. Each picture shows only the idea.
:::

1. **Move the wall.** The azeotrope sits at another composition when the pressure is different. So take two towers at two pressures. What the first one cannot pass lies on the *other* side of the wall in the second. This works only if the wall moves far enough. For tetrahydrofuran and water it does. A computation puts the wall at 83 percent of tetrahydrofuran molecules at 1 bar, and at 63 percent at 10 bar [@mtogo2021]. For ethanol and water it hardly moves. A computation gives 89 percent at 101 kPa and still 87 percent at 700 kPa [@susialbadajoz2026].
2. **Bring in a third one.** Add a substance that holds one of the two much more than the other. Then $\alpha$ changes everywhere. The price is that this helper must be taken out again, in a second tower, and used again. And it must not stay in the product.
3. **Ask another question.** Boiling asks: who leaves more easily? Ask instead: who fits through a small hole? A skin or a grain with holes can tell a small water molecule from a larger one, and it does not care about an azeotrope at all. This is the subject of Chapter 12.

The third way has a lesson for the whole volume. *When a separation gets hard, do not pull harder. Look for another difference.*

## One tower for a whole oil field {#sec:dst-crude}

Up to now there were two substances. Crude oil has many thousands. Nobody wants to get them out one by one. One wants *groups*: what boils low, what boils higher, and what does not boil at all.

::: figure fig:dst-crude-oil-tower {fig=t2-09-crude-oil-tower width=1}
The first tower of a refinery, as an idea. The hot oil comes in near the bottom. Naphtha leaves at the top, kerosene and two gas oils leave at the side, and the residue leaves at the bottom. The order is that of the boiling points.
:::

Such a tower has pipes at the side (@fig:dst-crude-oil-tower). Each of them takes liquid from a floor where the right group has gathered. Naphtha leaves at the top, then come kerosene, light gas oil and heavy gas oil at the side, and the residue at the bottom [@epacleanfuels2005, p. A-3]. What the residue still holds would fall apart before it boils at one bar. So it goes into a second tower with a low pressure [@eparefineries2012, p. 2-4], for the reason of @sec:dst-vacuum.

A side stream is never as clean as a top product. All that is lighter must climb *past* this floor, and a part of it is in the liquid there. For fuel this is good enough. Fuel is a group and not a substance.

::: check chk:where-the-curve-crosses
1. You boil a mixture of 95 percent of ethanol molecules and 5 percent of water in a tower at 101 kPa. What comes out at the top, and what at the bottom?
2. In a table $\alpha$ runs from 3.1 through 1.4 to 0.8. What do you say to the person who wants 99 percent of A?
3. An azeotrope boils *higher* than both pure liquids. At which end of the tower does it come out?
4. Why does more reflux help against the pinch at the feed and not against an azeotrope?
:::
