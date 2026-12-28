---
title: A Hundred Cheap Sensors
---

A public station for fine dust stands in a hut of its own. A city has a few of them, and many a town has none. In the last ten years a box has come on the market that is as large as a fist, needs a plug and costs about as much as a bicycle. Thousands of people have hung one on their wall, and all the boxes show their numbers on one map. Is this a gift, or is it noise?

## A red beam and a fan {#sec:trc-beam}

The box does not weigh the dust. A small fan draws air through a red beam of light, and an eye at the side sees the light that the grains throw at it (@fig:trc-beam). Much dust gives much light. A program turns the light into micrograms. For this it must assume how large the grains are, how heavy, and how bright. The maker has done this once for all boxes, with the air of some cities in China [@barkjohn2021]. Your street may have other dust.

::: figure fig:trc-beam {fig=e2-13-red-beam width=1}
Two ways to the same unit. On the left the station: air goes through a filter for a day, and the filter is weighed. On the right the box: grains cross a red beam, and an eye counts the light that comes to the side. A drawing, and not to scale.
:::

So the box measures light and *says* micrograms. As long as light and mass go hand in hand, this works. When they part, the box is wrong, and it is wrong in the same way at each place where the dust is of that kind.

## Beside the station {#sec:trc-beside}

How do you find out? You hang the box beside a station and wait.

::: experiment xp:trc-beside-the-station (Forty-nine boxes)
- **What was done:** 49 such boxes in 15 states of the United States hung beside public stations, from 2017 to 2020. At some stations two or three boxes hung side by side, so there were about 40 stations. Days on which its two counters disagreed were left out. For each day there is the mean of the station and the mean of the box: 12,246 pairs.
- **What was seen:** the station had 8.5 µg/m³ on average, and the box 13.4. So the box read 4.8 too much. On single days it was off by about 7 more or less than this.
- **What it means:** the box follows the days, and it has the wrong scale. Of the 49 boxes 46 had a mean that was too high.
- **What it cannot show:** how a box behaves in dust that was not in the test. More than half of the pairs come from Iowa and California.
- **Source:** Barkjohn and colleagues, 2021, and their open data [@barkjohn2021]. The means are our own count from the table in `data/E2/cheap-sensor`.
:::

::: figure fig:trc-station {fig=e2-13-sensor-against-station width=1}
Each dot is one day of one box. If the box were right, all dots would lie on the line. The cloud follows the line and lies above it. We draw each eighth day. One dot, with 60 at the station and 123 in the box, lies outside the picture. Measured [@barkjohn2021].
:::

## Humid days {#sec:trc-humid}

Why too high? One reason you can see if you sort the days by the humidity (@fig:trc-humid). Below 30 percent the box is nearly right. Above 70 percent it shows twice as much as there is.

Salt from the air of a city draws water, as salt in a shaker does on a humid day. The grain swells to a drop. A larger drop throws more light to the side, so the box reports more dust. The filter of a station first lies for a day in air of 30 to 40 percent humidity, and only then is it weighed [@cfr50appendixl2023]. The water in the box is there, but it is not what the law calls dust.

::: figure fig:trc-humid {fig=e2-13-humid-days width=1}
What the box says for each microgram of the station, on days of different humidity. The full bars are the box as it is sold, and the thin line marks where it would be right. The open marks show the box after the correction. The humidity is that inside the box. Computed from the pairs [@barkjohn2021].
:::

What a box does wrong in the same way each time, one can take away again. The group tried many formulas and chose a plain one:
$$ c = \qty{0.524}{}\,c_\text{box} - \qty{0.0862}{}\,H + \qty{5.75}{} . $$ {#eq:trc-correction}
Here $c$ and $c_\text{box}$ are in µg/m³, and $H$ is the relative humidity in percent, measured in the box. There is no theory in the numbers. They are the ones that fit the pairs best.

::: example ex:trc-correct (One humid evening)
Your box shows 42 µg/m³ at a humidity of 68 percent. What do you believe?

*A guess first.* Humid days read about double. So it should be a little more than 20.

*The sum.* $0.524\times 42 - 0.0862\times 68 + 5.75 = 22.0 - 5.9 + 5.8 = 21.9$ µg/m³.

*What this means:* it is a middling day and not a bad one. In the test, 96 of 100 corrected values were within 5 µg/m³ of the station. So say "22, give or take 5".
:::

The map for the smoke of forest fires in the United States shows such boxes beside the stations, after this correction [@barkjohn2021].

## What a hundred can mend {#sec:trc-hundred}

Suppose nobody told you about the correction. You have a hundred boxes and take their mean. Surely now it is right?

::: law law:trc-mean (What a mean can mend) {evidence=xp:trc-beside-the-station lean="none: a statement about errors of instruments; that the squares add is law:prp-squares of Volume F3"}
Let each of $n$ readings have the same shift $b$ and a scatter $s$ of its own, and let the scatter of one know nothing about that of another. Then the typical error $E$ of the mean is
$$ E = \sqrt{b^2 + \frac{s^2}{n}} . $$ {#eq:trc-mean}
More readings make the second part small. They do nothing to the first.
:::

::: example ex:trc-sensors (One box, a hundred boxes)
In the test the shift was 4.8 µg/m³, and the scatter around it was 7.4. How large is the error of one box, and of the mean of a hundred?

*A guess first.* You wrote one before the chapter: ten times, a hundred times, or not at all.

*The sum.* For one box $E = \sqrt{4.8^2 + 7.4^2} = 8.8$ µg/m³. For a hundred it is $\sqrt{4.8^2 + 7.4^2/100} = 4.9$.

*What this means:* a hundred times the money, and the error is not even halved. All hundred are wrong in the same direction, and they agree with each other. A crowd that agrees is not a crowd that is right (@fig:trc-many).
:::

::: figure fig:trc-many {fig=e2-13-many-wrong width=1}
The typical error of a mean of $n$ boxes. The upper dots are boxes as they are sold, and they stop at the shift. The lower dots are corrected ones, and they go on falling. Each dot is a game of 4000 draws from the measured pairs, and the lines are @eq:trc-mean. Both scales go by factors.
:::

Compare the two remedies. Ninety-nine more boxes bring the error from 8.8 down to 4.9. One box beside a station, for some months, with the formula that follows from it, brings it down to 2.5. *A neighbour that is right is worth more than a hundred that agree.*

And the lower line in @fig:trc-many promises too much. It holds if the scatter of each box is its own. But two boxes in one valley breathe the same dust, and they are wrong together. In the test each box kept a shift of its own after the correction. For three boxes in five it was at most 1 µg/m³, for five of the 49 it was more than 2, and for one more than 5. So a hundred corrected boxes in one town will not know the dust to 0.25 µg/m³, whatever the root says.

## What a network can add {#sec:trc-network}

What are they good for, then? For all questions that need a *place* or an *hour* more than a true microgram.

- Where does the smoke go tonight? A hundred boxes show it, and three stations do not.
- Is my street worse than the next one? Two boxes of the same kind, first side by side for a week and then apart, can say it. Their shifts are the same, so they fall out of the difference.
- At which hour is the air in the kitchen worst? One box shows the hour, even if its microgram is wrong.

And what are they not good for? For the question whether a limit was broken. For this you need the station.

And there is dust that such a box hardly sees at all. Large grains, as in a storm of dust from a dry field, throw their light otherwise than small ones, and then the box shows too little [@barkjohn2021]. So the first step is always the same: hang it beside a station. After that, believe it for this place and for this dust. What people still argue about is in @sec:trc-ledger.

::: check chk:trc-sensors
1. All boxes of a town show 30 µg/m³ on a humid evening, and the only station shows 15. A neighbour says: "Forty against one." What do you say?
2. Ten boxes hang side by side in one room. Their readings lie between 11 and 13 µg/m³. What do you know now, and what do you not know?
3. Which question can two uncorrected boxes answer, and which one can they not?
:::
