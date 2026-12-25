---
title: Four Lines in a File
---

How wrong is the scale of a good instrument? This time you need no lamp and no water. Somebody has done the measurement and put the file on the open net. You read it with a ruler and find out what the builders could not see while they built.

::: lab lab:grt-four-mercury-lines (How wrong is the scale of a real spectrometer?) {kind=data data=mercury-lamp-open}

You need a ruler, a pencil and a calculator. The files are in the folders `data/A3/mercury-lamp-open` and `data/A3/mercury-lines` of this book. If you have a program for tables, you can load the 11,441 points. If not, the table below @fig:grt-by-eye is enough for the steps 1 to 3.

1. **Read the yellow pair by eye.** Take @fig:grt-by-eye. For each of the two lines draw the height of the feet beside it and the height of the top. Draw a level line halfway between them. It cuts the curve twice. The middle between the two cuts is the place of the line, and their distance is its width.
2. **Do the same with numbers.** Take the table below. Between two neighbours take the curve as straight.
3. **Compare with the truth.** The table of known lines has 576.960 and 579.066 nm. Write down the two differences, each with its sign. Then compute how far the two lines are from each other, in the file and in truth.
4. **Use another rule.** Now take the highest point as the place of a line. Read all four lines in the file in this way. If you have no program, use the numbers in the section after this one.
5. **Look at the shape.** Draw the green line from 544 to 548 nm. Is it the same on its left side and on its right side?
6. **Try to repair the scale.** By which one number would you shift all wavelengths, so that the four differences become as small as possible? How large are they after that?
7. **Write to the builders.** In three sentences: how sure is the scale, which line should they trust most, and what would you do next?

:::

::: figure fig:grt-by-eye {fig=a3-04-data-lab-line-by-eye width=1}
The yellow pair in the open file, enlarged. Each dot is one point of the file. Data of [@nguyenlamp2025], redrawn.
:::

| nm | Brightness | nm | Brightness | nm | Brightness |
| --: | --: | --: | --: | --: | --: |
| 576.0 | 31,793 | 577.4 | 34,095 | 578.8 | 39,203 |
| 576.2 | 33,060 | 577.6 | 32,974 | 579.0 | 56,166 |
| 576.4 | 35,031 | 577.8 | 32,543 | 579.2 | 56,710 |
| 576.6 | 41,786 | 578.0 | 32,763 | 579.4 | 38,553 |
| 576.8 | 55,881 | 578.2 | 33,022 | 579.6 | 33,532 |
| 577.0 | 53,503 | 578.4 | 33,613 | 579.8 | 31,955 |
| 577.2 | 37,376 | 578.6 | 35,043 | 580.0 | 31,072 |

Each number is the mean of the file in a step of 0.2 nm around the wavelength.

## Compare {#sec:grt-data-compare}

*The yellow pair from the table.* For the first line the foot is 31,793 and the top 55,881, so half of the height is at 43,837. The curve crosses it at 576.63 and at 577.12 nm. The middle is 576.87 nm. For the second line the crossings are at 578.86 and 579.34 nm, and the middle is 579.10 nm. The differences are −0.09 and +0.03 nm. The two lines are 2.23 nm apart in the file and 2.106 nm in truth, so the file pulls them apart by 0.12 nm.

*The two rules.* This is what both rules give for all four lines, from the full file:

| Line, nm | Middle at half height, difference | Highest point, difference |
| --: | --: | --: |
| 435.83 | −0.04 | +0.03 |
| 546.07 | −0.13 | +0.09 |
| 576.96 | −0.09 | −0.10 |
| 579.07 | +0.03 | +0.02 |

For the yellow lines the rule does not matter. For the green one it changes the difference by 0.22 nm, and even its sign. The green line climbs slowly on the left and falls fast on the right. Something is wrong with its picture. Perhaps light went a second way through the lenses, or a neighbour hides under its left side. The file does not tell.

*One shift.* With the middles the best shift is the mean of the four differences, −0.06 nm. After it they are +0.02, −0.07, −0.03 and +0.09 nm. It is a little better, and it is not a repair. A scale that is stretched at one place and pressed together at another one needs more marks, and not a shift.

*How sure is a tenth?* The highest point was taken from the mean of eleven neighbours. Another number of neighbours would move it by a few hundredths. So nobody should print the third decimal of these places.

*A letter to the builders* could say: "Your scale is right to 0.1 nm between 435 and 580 nm. The yellow pair is the best test, because both lines are narrow and even. Please add these two lines as marks." It should thank them, too. Without the open file nobody could have learned this, neither they nor we.

Who has done this lab? A program has read the lines, and a second reading by hand from the table above agrees with it. No class has done it yet.
