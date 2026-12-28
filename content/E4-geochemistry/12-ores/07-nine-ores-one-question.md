---
title: Nine Ores, One Question
---

**Not yet tested by a person.** You need the printed page, a pencil, one sheet of paper torn into nine strips, and about forty minutes. The time is a guess. A program has done the same sums, and its results are below.

People who compare ores do not start with a map. They start with a table like this one, and with a suspicion that they would like to lose.

::: lab lab:vei-nine-ores (Nine ores, one question) {kind=data data=E4/ore-grades materials=none}

*The question.* What decides how many times nature must collect a metal: its company, or its rarity?

*Before you start.* Close @fig:vei-times and write down your guess. "Metals that like sulfur need more collecting than metals that like oxygen": true, false, or no link at all?

| | Metal | Grade | In the crust | Size of a typical deposit | Mineral of the ore |
| :--- | :--- | ---: | ---: | ---: | :--- |
| 1 | iron | 50.8 % | 56,300 ppm | 165 million t | hematite, $\ce{Fe2O3}$ |
| 2 | copper | 0.44 % | 55 ppm | 144 million t | chalcopyrite, $\ce{CuFeS2}$ |
| 3 | zinc | 2.8 % | 70 ppm | 1.5 million t | sphalerite, $\ce{ZnS}$ |
| 4 | gold, in limestone | 2.6 ppm | 0.004 ppm | 5.1 million t | gold, $\ce{Au}$ |
| 5 | lead | 2.15 % | 12.5 ppm | 5.4 million t | galena, $\ce{PbS}$ |
| 6 | gold, in veins | 6.9 ppm | 0.004 ppm | 0.30 million t | gold, $\ce{Au}$ |
| 7 | tungsten | 0.52 % | 1.5 ppm | 1.0 million t | scheelite, $\ce{CaWO4}$ |
| 8 | tin | 1.27 % | 2 ppm | 0.24 million t | cassiterite, $\ce{SnO2}$ |
| 9 | mercury | 0.35 % | 0.08 ppm | 0.0095 million t | cinnabar, $\ce{HgS}$ |

: Grades and sizes from [@cox1986], for copper the grade from [@john2010]. The crust from [@parker1967].

*What you do.*

1. Turn the percent into ppm: 1 percent is 10,000 ppm.
2. Compute the factor for each row (@eq:vei-times). Two digits are enough.
3. Write each row on a small strip of paper, with its factor and its share in the crust.
4. Look at the mineral and write *sulfur*, *oxygen* or *metal* on the strip.
5. Lay the strips in a row by their factor, the smallest on the left.
6. Now lay them in a second row by their share in the crust, the most common on the left. Compare the two rows.
7. Multiply the factor by the size of the deposit. This is the rock that was searched, if every atom was taken (@eq:vei-rock-searched).

*Questions.*

- *(a)* Where are the sulfur strips in the first row? Is your guess true?
- *(b)* Take the two gold strips away. How many neighbours must change places before the row by factor and the row by rarity are the same?
- *(c)* Why does gold spoil the row? Look at the unit in which gold is sold.
- *(d)* Look at the grades of copper, zinc, lead, tungsten, tin and mercury. How many times the smallest is the largest? How many times is it for their shares in the crust?
- *(e)* The factor is the grade divided by the share in the crust. Would you find a link with rarity even if all grades were drawn from a hat? What does this do to your result?
- *(f)* Which deposits can never appear in this table?

*What we found with a program.*

| Metal | Times | With | Rock searched |
| :--- | ---: | :--- | ---: |
| iron | 9.0 | oxygen | 1.5 billion t |
| copper | 80 | sulfur | 12 billion t |
| zinc | 400 | sulfur | 0.60 billion t |
| gold, in limestone | 650 | itself | 3.3 billion t |
| lead | 1700 | sulfur | 9.3 billion t |
| gold, in veins | 1700 | itself | 0.52 billion t |
| tungsten | 3500 | oxygen | 3.5 billion t |
| tin | 6400 | oxygen | 1.5 billion t |
| mercury | 44,000 | sulfur | 0.42 billion t |

: Computed from the table above.

*(a)* Everywhere. Copper is second and mercury is last. The oxygen strips are first, seventh and eighth. So company does not decide *how many times*. It decides *with whom* the metal falls.

What the three highest share is something else: tungsten and tin sit in no early crystal of a melt, and mercury goes with sulfur. None of them has a home in the common minerals of a rock. But copper and lead have none, either, and their factors are smaller.

*(b)* Two pairs change places, copper with zinc and tungsten with tin. Then the rows agree. If you shuffled seven strips blindly, you would get a row as good as this one in only 17 of 5040 cases.

*(c)* Gold is the rarest of all and should stand far on the right. But a few grams of it pay for a tonne of rock. So people stop asking for more at a factor where mercury would be worthless: 6.9 ppm of mercury would be only 86 times the crust.

*(d)* 2.8 percent to 0.35 percent is 8 times. For the crust it is 70 ppm to 0.08 ppm, and this is nearly 900 times. The grades are nearly the same, somewhere around a percent. The shares in the crust are not.

*(e)* You would find one, yes. Rarity stands below the line, so a rare metal gets a large factor from any grade. The fair way to say what we found is this: *ores of the cheap metals have around a percent of their metal, whatever its rarity. So the rare ones must be collected more.* The percent is not set by nature. It is where the digging begins to pay.

*(f)* All those that did not pay (@sec:vei-money). Places with tin at 100 times the crust surely exist, with 200 ppm, and nobody has written them down as tin ore.

*What it does not show.* That nature *cannot* collect iron 1000 times: 1000 times 5.6 percent does not exist. For a common metal the factor has a ceiling. And the crust of the table is an average that is badly known for the rare metals. With 40 ppm of tin instead of 2, tin would stand at 320 and not at 6400.
:::

**Change one thing.** Three more rows: nickel at the bottom of old lava flows, 1.5 percent, 75 ppm in the crust. Silver in the veins of row 6, 38 ppm against 0.07. Copper once more, in layers of old mud, 2.1 percent. Where do they fall? Look at the two rows of copper: one metal, two carriers, two factors. We get 200, 540 and 380.
