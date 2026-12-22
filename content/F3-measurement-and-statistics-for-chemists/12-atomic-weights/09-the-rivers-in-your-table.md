---
title: The rivers in your table
---

**A lab on paper.** You need a computer with a spreadsheet. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

In @sec:awt-river-map you saw a map with 391 dots and had to believe us. Now you get the table. How much of the interval of hydrogen do the rivers of one large country use? And why is the water at one place lighter than at another, if both are at the same height above the sea?

Write down two guesses before you open the file. If I count how often each delta comes, I shall see one hill, or ______. The lightest rain falls in the month of ______.

::: lab lab:awt-rivers (The rivers in your table) {kind=data data=usgs-rivers-2000}

**Get the tables.** They are in `data/F3/usgs-rivers-2000/extract/` in the files of this book, taken from the report [@usgsrivers2000]. The file `samples.csv` has a line for each sample: the number of the place, the day, and the deltas of hydrogen and oxygen in per mill. The file `stations.csv` has a line for each place: number, name, state, latitude, longitude and altitude. The longitudes are counted to the west, and the altitudes are in feet. "nan" means that a value is missing. The report gives 2 ‰ as two standard uncertainties of one delta of hydrogen.

**Part one, the interval.**

1. Find the lowest and the highest delta of hydrogen in `samples.csv`. Turn both into atomic weights with @der:awt-from-delta.
2. Which part of [1.00784, 1.00811] do they use? And how many standard uncertainties of one measurement fit between them?

**Part two, the hills.**

3. Count the deltas in classes of 10 ‰, from $-200$ to $+20$, and draw the columns. Describe the form in one sentence.
4. Give each sample the longitude of its place. Draw the columns once more for the places east of 100° and for those west of it.

**Part three, the height.**

5. Compute the mean delta of each place. Take the places between 37° and 41° north, and leave out those without an altitude. Turn feet into metres (1 foot is 0.3048 m).
6. Draw the mean delta against the altitude, and let the spreadsheet put a straight line through the dots. How many per mill do 100 m bring? Now put one line through the places below 500 m, and another one through the places above 1000 m. What has happened to your answer?
7. Four places below 500 m have a mean under $-70$ ‰. Find their names. Where do these rivers begin? A map will help.

**Part four, the months.**

8. For each place with eight samples or more, take the mean of the place away from each sample. Then find the mean of these differences for each month.
9. Before you believe your picture, say why step 8 takes the mean of the *place* away. What could go wrong without it?

:::

## Compare

Do your own work first.

- **The interval.** The deltas go from $-198.3$ to $+12.4$ ‰, and the atomic weights from 1.007951 to 1.007984. That is $3.3\times10^{-5}$, or 12 percent of the interval. One measurement has a standard uncertainty of 1 ‰, so 210 of them fit between the ends. If you use the means of the places, it is $2.6\times10^{-5}$ and 10 percent.
- **The hills.** There are two (@fig:awt-data-histogram-rivers). The higher one is at about $-50$ ‰, and the lower one at about $-130$. In between there are fewer. The line at 100° does not separate them cleanly, but it shows who they are. The middle value of the eastern samples is $-44$ ‰, and that of the western ones is $-100$. The western part is also much wider. It holds the warm coast of the south, the wet coast of the north and the high mountains.

::: figure fig:awt-data-histogram-rivers {fig=f3-12-data-histogram-rivers width=0.85}
All 4791 samples in classes of 10 ‰. The columns of the east stand on those of the west. Data: [@usgsrivers2000].
:::

Have you met such a form before? If somebody gave you only the mean of all samples, $-68$ ‰, and their standard deviation, 39 ‰, you would think of one hill with its top at $-68$. The top of the real picture is not there. So look at the columns before you compute a mean.

- **The height.** 81 places are left. One line through all of them goes down by 3.8 ‰ for each 100 m. The survey says 1.5 to 4 ‰ for the side of a mountain that faces the wind [@usgsranges2002, p. 5], so this seems to fit. But look at the dots in @fig:awt-data-altitude. They are two clouds with nothing in between, 49 low places and 32 high ones. Among the low places the slope is $+1.0 \pm 1.6$ ‰ for each 100 m, so you cannot tell it from zero. Among the high ones it is $-1.0 \pm 0.5$. The steep line does not follow the dots in either cloud. It only joins one cloud to the other. And the high places differ from the low ones in more than their height: they all lie far inland, behind the mountains of the coast. So this table shows that the high west is lighter, and it does not show how much of this is height.

::: figure fig:awt-data-altitude {fig=f3-12-data-altitude width=0.85}
Height and hydrogen between 37° and 41° north. The broken line goes through all 81 places. The two full lines go through the low places and through the high ones. The four rivers in red begin in high mountains. Data: [@usgsrivers2000].
:::

- **The four strangers.** Three of them are in California, the Sacramento at Keswick, the San Joaquin and the Mokelumne, and the fourth is the Missouri at St. Joseph. Their means go from $-75$ to $-86$ ‰, and the other 45 low places have $-45$ ‰ in the mean. All four rivers begin in high mountains. Their water did not fall where the bottle was filled. The altitude in the table belongs to the bridge, and the delta belongs to the land above it.
- **The months.** @fig:awt-data-seasons has a clear wave. The lightest month is March, with 4.8 ‰ below the mean of the place, and the heaviest is August, with 4.5 ‰ above it. Did you expect January? In January the snow falls, but much of it stays on the mountain. It arrives at the bridge when it melts. In summer less water comes from old snow. Also, water that runs slowly in the sun loses its light part.

::: figure fig:awt-data-seasons {fig=f3-12-data-seasons width=0.85}
A year in the rivers: 336 places with eight samples or more. The short bars show one standard uncertainty of the mean. Data: [@usgsrivers2000].
:::

Step 8 takes the mean of the place away because not every place was sampled in every month. If the cold north had sent more bottles in March than the warm south, March would look light without any season. A comparison of a place with itself cannot fall into this trap. It is the same idea as the standard before and after the juice (@fig:awt-ratio-against-a-standard).

The reasons that we gave for the wave are ours. The table shows *that* there is a wave, and it does not say *why*.

## Change one thing

- Do step 8 for one state in the south, for example Florida, and for one in the north. Is the wave equally high?
- Draw the delta of hydrogen against that of oxygen for all samples, and look for the four that lie far off the line of @fig:awt-two-heavy-atoms. Would you leave them out of a mean? Chapter 10 has advice for this question.
- Take one river with many samples and draw it through the years. Do you see the season in it, or only scatter?
