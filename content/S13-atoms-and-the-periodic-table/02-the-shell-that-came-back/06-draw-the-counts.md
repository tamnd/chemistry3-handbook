---
title: Draw the counts of 1913
---

**A lab on paper.** You need this page, a pencil, a ruler and a calculator. No person has tested it yet.

## The question

Geiger and Marsden counted with their eyes, and they had no computer. They had a list of numbers. Can you find in the same list what is so strange about it?

Write down a guess first. From 30° to 150° the count gets ______ times smaller.

::: lab lab:foi-angles (Draw the counts of 1913) {kind=data data=geiger-marsden-1913}

Here is the list for gold [@geiger1913, Table II]. It is in the file `data/S13/geiger-marsden-1913/extract/angles.csv` of the folder of this series.

| Angle | Count | How high, in cm |
| --- | --- | --- |
| 15° | 132,000 | 10.2 |
| 22.5° | 27,300 | |
| 30° | 7800 | |
| 37.5° | 3300 | |
| 45° | 1435 | |
| 60° | 477 | |
| 75° | 211 | |
| 105° | 69.5 | |
| 120° | 51.9 | |
| 135° | 43.0 | |
| 150° | 33.1 | 3.0 |

**Make the paper ready.** Draw a line along the bottom, 15 cm long. Each centimetre is 10°. Draw a line up at the left, 11 cm long. Write 1 at the bottom, 10 at 2 cm, 100 at 4 cm, 1000 at 6 cm, and so on. So 2 cm up means "ten times more".

**Find the height.** Between two marks use this small table. "Times" means: how many times the mark below. The second row tells how far to go up from that mark.

| Times | 1 | 1.5 | 2 | 3 | 4 | 5 | 7 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Go up, cm | 0 | 0.35 | 0.6 | 0.95 | 1.2 | 1.4 | 1.7 | 2 |

An example: 477 is 4.77 times the mark 100. The mark 100 is at 4 cm, and 4.77 is a little less than 5. So go up 1.35 cm more, to 5.35 cm.

**Your work.**

1. Fill in the column "How high" and draw the eleven dots.
2. Between which two angles does the count fall to a tenth of the count at 15°?
3. Do the same again, but start at 30°.
4. How many times more particles arrive at 30° than at 150°?
5. Think of the two atoms in @fig:foi-spread-or-lump. Which one would give a zero at 150°? Where would you draw a zero on this paper?

:::

## Compare

Your dots should look like @fig:foi-counts. The heights in the table are, from the top: 10.2, 8.9, 7.8, 7.0, 6.3, 5.4, 4.6, 3.7, 3.4, 3.3 and 3.0 cm. A dot that is 1 mm off is fine.

A tenth of 132,000 is 13,200. The count passes it between 22.5° and 30°. A tenth of 7800 is 780, and the count passes it between 45° and 60°. So the first tenth takes about 10 degrees, and the next one takes twice as many. The curve gets flatter.

From 30° to 150° the count gets 236 times smaller, because $7800 \div 33.1 = 236$. Was your guess smaller? For many-times questions a guess is often too careful.

The atom with the plus spread out gives a zero at 150°. On this paper you cannot draw a zero. Go down 2 cm, and you have a tenth. Go down again, and you have a tenth of that, and you never arrive. On a scale of tens, nothing has no place.

## One step more

Silver was measured too. At 150° its count was 22.2, and at 30° it was 5260. Draw these two dots into the same picture. Then divide gold by silver at both angles. You get 1.49 and 1.48.

So a gold nucleus turns more particles than a silver nucleus, about one and a half times as many in these foils. And the angle does not matter for that. Is it a law? Two angles are not enough to say so. The file has all eleven, and most of them agree. Which ones do not?
