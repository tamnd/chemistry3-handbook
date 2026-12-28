---
title: A Lever and a Ruler
---

**Not yet tested by a person.** You need the printed page, a ruler, a pencil and about half an hour. The time is a guess. A program has read the same map, with small mistakes on purpose, and its results are below.

People who study rocks still do this. They have a map from the laboratory and a rock from outside, and a ruler joins the two.

::: lab lab:fdr-lever-by-ruler (A lever and a ruler) {kind=data data=E4/melting-of-minerals materials=none}

*The question.* How much of three rocks is liquid at four temperatures, and how well can a ruler tell it?

*Before you start.* Three rocks of diopside and anorthite have 10, 25 and 60 percent of anorthite. Guess: at 1350 °C, which of them has the most melt?

::: figure fig:fdr-ruler-map {fig=e4-04-map-for-a-ruler width=1}
The melting map as paper for the ruler, with a fine grid and nothing written on it but the axes. The lines are the model of @fig:fdr-lines.
:::

*What you do.*

1. Measure how long 100 percent are on your page, in millimetres. Write it down.
2. Draw three upright lines, for 10, 25 and 60 percent.
3. Draw four level lines, at 1340, 1350, 1360 and 1370 °C, each from the edge of the pure crystals to the line of the melt.
4. Measure the two arms at each crossing: from the crystals to the rock, and from the rock to the melt.
5. The share of melt is the arm on the side of the crystals, divided by both arms together. The share of crystals is the *other* arm, divided by both.
6. Read the recipe of the melt, too.
7. If the rock lies above the line of the melt, there are no crystals any more. Write 1.

| | 1340 °C | 1350 °C | 1360 °C | 1370 °C |
| :--- | :--- | :--- | :--- | :--- |
| 10 percent | | | | |
| 25 percent | | | | |
| 60 percent | | | | |

*Questions.*

- *(a)* Test each number: how much anorthite is in the melt and how much in the crystals, for 100 g of rock? Do both together give the rock?
- *(b)* Why is the sum of the two shares always 1, even if you measured badly? What does this say about it as a test?
- *(c)* Which rock is melted most at 1350 °C, and which least? Is it the one with the most diopside, the mineral that melts lower?
- *(d)* From 1340 to 1370 °C the rock with 60 percent hardly melts further. Why?
- *(e)* Move one line by half a millimetre. For which rock does this change the result most?

*What we found with a program.* It computed the values, and then it read the map 20,000 times for each crossing, with mistakes of up to half a millimetre at each of the three points, on a map 100 mm wide.

| | 1340 °C | 1350 °C | 1360 °C | 1370 °C | largest mistake |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 10 percent | 0.29 | 0.35 | 0.43 | 0.58 | 0.05 |
| 25 percent | 0.74 | 0.87 | 1 | 1 | 0.03 |
| 60 percent | 0.63 | 0.65 | 0.68 | 0.70 | 0.02 |
| recipe of the melt, left | 34 | 29 | 23 | 17 | |
| recipe of the melt, right | 37 | 39 | 41 | 43 | |

: Shares of melt from the model, and the largest mistake of the ruler in each row. The last two rows are percent of anorthite.

*(a)* For the first rock at 1350 °C: 34.7 g of melt with 28.9 percent have 10 g of anorthite, and the crystals have none. For the third: 65.1 g of melt with 38.6 percent have 25.1 g, and 34.9 g of crystals are anorthite. Together 60.

*(b)* Both arms are divided by the same length, so they add up to 1 whatever you measured. It tests your division and not your ruler. The anorthite of question *(a)* is the better test, for it uses the recipe that you read from the axis.

*(c)* The one with 25 percent has most, and the one with 10 percent has least. How much melts depends on the distance to the lowest point, and the lowest point is at 36 percent.

*(d)* The line of the melt is less steep on the axis of recipes there: ten degrees move it by two percent only. On the left ten degrees move it by five or six.

*(e)* For the rock with 10 percent. Its arms are short, and half a millimetre is a larger part of a short arm.

*What it does not show.* The map is the model. The measured lowest point lies at 1270 °C and 42 percent, so with a real mixture all your numbers would be different. A real rock has more than two minerals, and pressure moves all lines.
:::

**Change one thing.** Do the same for one rock on the loop of @fig:fdr-loop. Now the crystals have an arm that ends on a line, too. Check your reading with the anorthite.
