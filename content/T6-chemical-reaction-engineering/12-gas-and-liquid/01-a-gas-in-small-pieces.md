---
title: A gas in small pieces
---

A litre of air is one litre of air. But you can hand it over in one piece or in a million pieces, and for the water around it this is not the same thing at all.

## Cut a bubble {#sec:bub-cut}

Take one round bubble with a diameter of 6 mm. Its volume is 113 mm³, and its skin has 113 mm². (That both numbers are equal is an accident of the millimetre.) Now make bubbles of 3 mm from the same air. A bubble with half the diameter has an eighth of the volume, so you get eight of them. Each has a quarter of the skin, 28 mm². Eight quarters are two. The skin has doubled, and no air was added (@fig:bub-cut-a-bubble).

::: figure fig:bub-cut-a-bubble {fig=t6-12-cut-a-bubble width=1}
The same air, once in one bubble and once in eight. The eight have twice the surface.
:::

The rule behind this is the same as for sugar in small grains: *each halving of the size doubles the surface.* It holds for balls, for cubes and for drops.

## How much of the vessel is gas {#sec:bub-gas-share}

Size is one half of the story. The other half is how many bubbles are in the water at one time. Look at a glass vessel while air bubbles through. The level is higher than before, because the bubbles need room. Switch the air off, and the level falls. The part that the gas takes is its share $\varepsilon_\mathrm{g}$, a number between 0 and 1. In a column that bubbles gently it is a few hundredths. For our sums we take a tenth.

The share is not a thing that you set with a knob. It is what adjusts itself between coming and going. Twice as much air each second puts about twice as many bubbles into the water. Bubbles that rise slowly stay longer, and so more of them are there at one time. In deep water they have a longer way, and stay longer, too.

::: definition def:bub-interfacial-area (Surface of a bubbling liquid) {lean="none: a definition"}
The *specific surface* $a$ is the surface between gas and liquid in one cubic metre of the bubbling mixture. Its unit is m²/m³, that is 1/m.
:::

A letter can have two jobs. In Volume T2 $a$ was a thermal diffusivity. In this chapter it is always this surface.

::: proposition prop:bub-surface-and-size (Surface from size) {lean="none: a ratio of two volumes and areas of balls"}
When a mixture holds the share $\varepsilon_\mathrm{g}$ of gas in round bubbles that all have the diameter $d$, its surface is
$$ a = \frac{6\,\varepsilon_\mathrm{g}}{d} . $$ {#eq:bub-surface}
:::

*Why.* A ball has the volume $\pi d^3/6$ and the skin $\pi d^2$. So the skin for each volume of gas is $6/d$. In one cubic metre of the mixture there are $\varepsilon_\mathrm{g}$ cubic metres of gas. Multiply. $\square$

Bubbles are never all equal. Then the formula still holds, if $d$ is the right kind of mean, and the right kind is not the one that you learned at school. The lab @lab:bub-count-the-bubbles finds it with a ruler.

::: example ex:bub-half-the-size (Half the size)
*The question.* One tenth of a mixture is gas. How large is the surface with bubbles of 6 mm, of 3 mm and of 1 mm, and how many bubbles are in one cubic metre?

*The surface.* For 6 mm it is $a = 6\times0.10/\qty{0.0060}{m}$ = 100 m²/m³. *The number* is the volume of the gas over the volume of one bubble: $\qty{0.10}{m^3}/(\qty{1.13e-7}{m^3})$, and that is 0.9 million.

| bubble | surface in 1 m³ | number in 1 m³ |
| ---: | ---: | ---: |
| 6 mm | 100 m² | 0.9 million |
| 3 mm | 200 m² | 7.1 million |
| 1 mm | 600 m² | 190 million |

*Look back.* This answers the question of the opening page: half the size, twice the surface. The first answer there counts one bubble, the last one counts bubbles and forgets that each one is smaller. Both are half right, and $8\times\frac14 = 2$ is the whole.

*Is it much?* A litre of the mixture with bubbles of 3 mm has a skin of 0.2 m². That is the area of three sheets of writing paper, folded away in a bottle.
:::

A computer simulation of a large industrial column gives about 300 m² in each cubic metre [@link2026]. So our numbers are of the right order.

::: figure fig:bub-bubble-size {fig=t6-12-bubble-size width=1 interactive=bub-bubble-size}
Surface against size, with a tenth of the mixture as gas. Towards small bubbles the curve climbs steeply. On screen a slider changes the size and shows a small piece of the mixture, with its surface and its number.
:::

## Large bubbles are no balls {#sec:bub-shapes}

Watch a glass of sparkling water and then a diver under water. Small bubbles are round. Larger ones are flat and wobble. The largest look like an umbrella or a cap (@fig:bub-shape-by-size).

::: figure fig:bub-shape-by-size {fig=t6-12-shape-by-size width=1}
Three kinds of rising bubbles. The skin pulls a small one into a ball. On a large one the push of the water wins.
:::

The skin of a liquid pulls inwards from all sides, and a ball has the smallest skin. In a small bubble nothing can beat this pull. A large bubble pushes against much water on its way up, and it gives way [@fakhari2023]. So the formula for balls is exact only for the small ones. For the others $d$ is the diameter of a ball with the same relation of volume to skin.

There is a second difference, and it helps the small ones once more. Fine bubbles need longer to reach the top [@wikipediawateraeration2026]. With the same air, more of them are in the water at one time. Half the size may bring more than twice the surface, because the share $\varepsilon_\mathrm{g}$ goes up as well.

## The stone, measured {#sec:bub-stone-measured}

Does this hold outside of our formula? A group in Turkey sent the same air through three small vessels [@uyar2024]. One, a column, had a plate with fine pores at the bottom. Another, a stirred vessel, had one hole of 0.8 mm. They took close-up pictures, and measured 100 to 120 bubbles on them for each case. The fine plate gave bubbles of 1.6 mm on average, the hole gave 4.2 mm. With the same air, the water in the column with the fine plate took up oxygen more than five times as fast.

From the sizes you expect a factor of 2.7, for $4.2/1.6 = 2.7$. The measured factor is larger. That is no contradiction. The two vessels had other shapes, too, and a simple mean of the diameters is not the mean that counts for the surface. But the direction and the order of size are right, and the authors give the fine bubbles as the reason.

::: figure fig:bub-check-same-air {fig=t6-12-check-same-air width=1}
Three stones, P, Q and R. All three mixtures have the same share of gas.
:::

::: check chk:a-gas-in-small-pieces
1. The bubbles of @fig:bub-check-same-air have 2, 4 and 8 mm. How large are the three surfaces, compared with the smallest?
2. A mixture has bubbles of 3 mm, and a twentieth of it is gas. How large is $a$?
3. Somebody turns the air up to twice as much, and the bubbles get twice as large by it. What has happened to the surface?
:::
