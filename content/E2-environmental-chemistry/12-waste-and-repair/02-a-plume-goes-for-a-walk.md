---
title: A Plume Goes for a Walk
---

## There is no river down there {#sec:wst-no-river}

Draw ground water. Take a piece of paper, draw a meadow with grass on it, and show where the water is. Do it before you read on.

Austrian researchers asked 177 pupils of about 13 years to do this, and 73 students who wanted to become teachers. 47 percent of the pupils drew a river under the ground, and 15 percent a lake. Among the students 30 percent drew the river and 31 percent the lake. Water between grains and in cracks, the right answer, came from 3 percent of the pupils and 11 percent of the students [@unterbruner2016]. So if you have a river on your paper, you are in good company.

::: figure fig:wst-between-grains {fig=e2-12-water-between-grains width=1}
Left: a handful of wet sand, enlarged. The water fills the gaps, and it has to go around every grain. Right: the picture that many people have in mind. A drawing.
:::

Below a certain depth all the gaps of the ground are full of water. That is ground water, and there is nothing more to it (@fig:wst-between-grains). In sand the gaps are about 30 percent of the room. So one cubic metre of this ground holds 300 litres of water. If it is a lake, it is one that is full of stones.

This is why it is slow. The Geological Survey of the United States calls 1 foot in a day, or 30 cm, a high speed for ground water, and at the slow end it names 1 foot in ten years. Rivers go about 1 foot in a *second* [@usgsgroundwater1998].

## Slope, soil, gaps {#sec:wst-water-speed}

What makes it faster? Three things, and you could guess all of them. Take a garden hose that is full of sand. Lift one end higher, and more comes out. Take gravel in place of sand, and more comes out. And the third one is a little odd: the same amount of water goes *faster* when there is less room between the grains, as a river does in a narrow place.

::: law law:wst-water-speed (How fast ground water walks) {evidence=xp:wst-borden lean="none: an empirical law"}
$$ v = \frac{K\,i}{\varepsilon} $$ {#eq:wst-water-speed}
Here $v$ is the speed of the water, $i$ is the slope of the water table (how many metres it falls for each metre of way), $\varepsilon$ is the share of the room that is gaps, and $K$ is the conductivity of the soil, in m/s. It says how easily this soil lets water through.
:::

The capital $K$ is an unlucky letter, because it looks like $K_\mathrm{d}$ and has nothing to do with it. In this chapter $K$ without an index is always the conductivity. It is about $10^{-3}$ m/s for coarse sand, $10^{-4}$ for sand and $10^{-6}$ for silt. For the clay floor of a landfill the rule asked for $10^{-9}$. In a pump test or with a sample in the laboratory one can measure it. The law holds for slow, smooth flow, and in ground water it nearly always is that. Where it comes from, and what happens around a well, is a matter for E6.

::: example ex:wst-walk (Under the yard)
The sand under the yard has $K = 1.0\times10^{-4}$ m/s and 30 percent gaps. The water table falls 5 m in 1000 m. How far does the water go in a day, and in a year?

A guess first: slower than a snail, surely. But by how much?

The sum: $v = 1.0\times10^{-4} \times 0.005 / 0.30 = 1.67\times10^{-6}$ m/s. A day has 86,400 s, so it is 0.144 m in a day. In 365 days it is 53 m.

*What this means:* 6 mm in an hour. The tip of the hour hand on a wristwatch goes about as fast. You could sit beside it for an afternoon and see nothing. But it goes on day and night, and in fifty years it is 2.6 km. Between our yard and the well of the next village there may be less.
:::

::: figure fig:wst-plume-years {fig=e2-12-plume-in-years width=1 interactive=walk-the-plume}
The yard from above after 1, 10 and 50 years. Blue is how far the water has gone since the day of the leak. Red is where the solvent is, and it is a story for @sec:wst-slower. In the moving figure you set the slope, the soil and the years. Computed for the invented yard with @eq:wst-water-speed.
:::

## A cloud with a source {#sec:wst-plume}

Water that passes the place of the leak takes a little solvent with it, today, tomorrow and the day after. So what forms is no single drop that swims away. It is a long tongue, and it has one end at the source.

::: definition def:wst-plume (Plume) {lean="none: a definition"}
A **plume** is the part of the ground water, or of the air, that carries a substance away from its source.
:::

You know one with your eyes: the smoke behind a chimney. Smoke in the wind becomes wide quickly. A plume in the ground stays narrow, because the water does not whirl. It goes around each grain, a bit to the left, a bit to the right. So a plume gets a little wider and a little thinner on its way, and that is all.

*Is this more than a story?*

::: experiment xp:wst-borden (A cloud under a field)
In 1982 a team let 12 m³ of water with a few known substances into the sand under a field at Borden in Canada. Then they followed it. They had over 5000 sampling points in the ground, and in three years they took more than 19,900 samples [@mackay1986]. The cloud went with a steady speed, as the law says. And it did something else. The substances did not stay together. Salt went ahead, and the solvents stayed behind it.
:::

Keep this for the next section.

*The source is the hard part.* Tetrachloroethene is heavier than water, 1.63 kg in a litre, and only 150 mg of it dissolve in a litre [@gavaskar2000]. So a large leak does not float on the ground water as petrol does. It sinks into it, drop by drop, until it meets a layer that is too tight, such as clay. There it lies and dissolves slowly. 150 mg/L sounds like little. But the limit for drinking water in the United States is 0.005 mg/L [@epadrinking2026], and that is 30,000 times less.

::: check chk:wst-wells
@fig:wst-check-plume shows a source, the lines of equal height of the water table, and three wells.

1. Which way does the water go: along the lines, or across them?
2. Which well gets the solvent first, and which one never, if nothing changes?
3. The village at C now pumps twice as much water as before. Can your answer to question 2 change? Why?
:::

::: figure fig:wst-check-plume {fig=e2-12-check-plume width=1}
A map. The thin lines join places where the water table has the same height, in metres. The dot is the source. A, B and C are wells. Invented, for @chk:wst-wells.
:::
