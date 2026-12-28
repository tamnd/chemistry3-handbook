---
title: Lines That Cross
---

A ring of detectors has written down thirty pairs of numbers, and nothing else. No detector saw a place. Can thirty pairs of numbers still tell where something shone?

**Not yet tested by a person.** The pairs are invented. A program made them for two small sources in a flat ring and mixed in some pairs that belong together only by chance.

::: lab lab:pet-lines-that-cross (Lines that cross) {kind=data data=P10/ring-model materials=none}

*The question.* Where in the ring are the two sources, and which lines are false?

*You need* a sheet of paper, a pencil and a ruler. A pair of compasses helps, or a plate to draw round. This is work on paper, and no radioactive material belongs to it.

::: figure fig:pet-sheet-ring {fig=p10-13-sheet-with-a-ring width=1}
The ring of the lab. Forty detectors, with number 40 at the top, stand round a circle with a radius of 4 cm. The line of pair 1 is drawn. Copy the ring, or draw your own: each step is 9 degrees.
:::

*Before you start.* I will need the first ______ lines to see one of the sources. Of thirty lines ______ will be false.

| Pairs | | | | | | |
| :---- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 to 6 | 15, 30 | 9, 33 | 9, 28 | 4, 26 | 4, 21 | 5, 26 |
| 7 to 12 | 8, 25 | 1, 25 | 15, 40 | 14, 39 | 9, 28 | 22, 36 |
| 13 to 18 | 13, 39 | 3, 19 | 5, 26 | 22, 36 | 3, 19 | 5, 24 |
| 19 to 24 | 5, 23 | 9, 26 | 5, 24 | 22, 33 | 10, 35 | 13, 39 |
| 25 to 30 | 12, 38 | 1, 18 | 13, 39 | 2, 18 | 27, 36 | 20, 33 |

*What you do.*

1. Draw the lines of pairs 1 to 5, each from the middle of one detector to the middle of the other. Mark the place where you think the first source is.
2. Draw pairs 6 to 10. Do you still believe in your place?
3. Draw all the others. If a pair comes a second time, put a small stroke beside its line.
4. Draw a small circle round each of the two places where most lines meet. Measure how far to the right of the middle, and how far above it, each one lies.
5. Give each line to one of the circles, or to none.

*Questions.*

- *(a)* Where are the two sources, in millimetres from the middle?
- *(b)* How many lines belong to neither?
- *(c)* After how many lines could you be sure of a source? What made you sure?
- *(d)* All lines of the right-hand source should go through one point. They miss it by up to two millimetres. Why?
- *(e)* The false lines are as straight as the true ones. How do you know that they are false? Can you be wrong about a single line?

*What we found with a program.* It did not know the answer. It moved a point over the ring and looked for the place that the most lines come near to.

::: figure fig:pet-thirty-lines {fig=p10-13-thirty-lines width=1}
All thirty lines, coloured by where they come from. The program knew this only afterwards. The two rings are the places that it found from the lines.
:::

*(a)* One source is 13 mm to the right and 12 mm above the middle, and the other one is 18 mm to the left and 8 mm below. The true places were (14, 10) and (−18, −8). *(b)* Five: pairs 7, 20, 22, 26 and 29. *(c)* After five lines three met at the left source, and after ten lines five came near the right one. Two lines always cross somewhere, so two prove nothing. Several lines from different sides that meet in one place are hard to get by chance. *(d)* A detector is 6 mm wide on this sheet, and the photon can arrive anywhere on it. A line from middle to middle is only the best guess. *(e)* You know it only from the others. A false line is one that has no company. And yes, about a single line you can be wrong: pair 26 is false, and it passes the right-hand source at a distance of 5 mm. Pairs 6 and 15 come from the left source and run past the right one still closer.

*What it does not show.* The ring of the lab is flat, and nothing lies in it that swallows photons. A real machine has thousands of detectors and gets millions of lines. It does not look for two points. It asks at each place how much is there, and it takes away the lines of chance as a whole, by counting how often they must happen (@sec:pet-both-must-get-out). The idea is the one that your ruler has used: *one line says little, and many lines agree in one place.*
:::
