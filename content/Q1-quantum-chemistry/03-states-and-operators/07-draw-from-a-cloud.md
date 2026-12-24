---
title: Draw from a cloud
---

**Not yet tested by a person.** We planned this lab on paper and tried it with a program. The numbers of our run come from a list of random numbers and not from dice.

## The question

You draw electrons from level 2 of a box, one after the other. How many do you need before you can say which level it is? And what does the average do, when no electron ever sits at it?

Write down your prediction first: after ______ draws I shall see two hills, because ______.

::: lab lab:ope-draw-from-a-cloud (Sixty electrons from one function) {kind=activity kit=kitchen materials="dice 2 pieces"}

You need squared paper, a pencil and two dice with ten sides, in two colours. One die gives the first digit and the other one the second, so each throw gives a number from 00 to 99. Without such dice use the printed list below. The lab takes half an hour, and two people are quicker than one.

::: safety {ghs=none}

No chemical, no heat and no tool is used, so there is no pictogram. One thing only: a small die in the mouth of a small child can block its breath. No child under six and no animal is in the room, not even to look on, and no die goes into a mouth. Take whole dice of 12 mm or more from face to face, without a magnet or a battery. Count the two dice before you begin and at the end, and pick up a die from the floor at once. If somebody has swallowed a die, or perhaps has, or breathes badly after a die was in the mouth, call the emergency number of your country at once. Do not make the person vomit.

:::

**The sheet.** Cut the box into 20 strips, as in @fig:ope-lab-draws-sheet. Each strip gets a share of the 100 numbers that is as near as possible to its chance in level 2.

| Strip | Chance, % | Numbers | Strip | Chance, % | Numbers |
| ---: | ---: | --- | ---: | ---: | --- |
| 1 | 0.3 | none | 11 | 0.3 | none |
| 2 | 2.1 | 00 to 01 | 12 | 2.1 | 50 to 51 |
| 3 | 5.0 | 02 to 06 | 13 | 5.0 | 52 to 56 |
| 4 | 7.9 | 07 to 14 | 14 | 7.9 | 57 to 64 |
| 5 | 9.7 | 15 to 24 | 15 | 9.7 | 65 to 74 |
| 6 | 9.7 | 25 to 34 | 16 | 9.7 | 75 to 84 |
| 7 | 7.9 | 35 to 42 | 17 | 7.9 | 85 to 92 |
| 8 | 5.0 | 43 to 47 | 18 | 5.0 | 93 to 97 |
| 9 | 2.1 | 48 to 49 | 19 | 2.1 | 98 to 99 |
| 10 | 0.3 | none | 20 | 0.3 | none |

::: figure fig:ope-lab-draws-sheet {fig=q1-03-lab-draws-sheet width=0.95}
The sheet of the lab. Under each strip stand its numbers. You put one cross on the other over the strip that a throw gives.
:::

**Your work.**

1. Draw the sheet with its 20 strips, one square wide each.
2. Throw once. Find the strip, and make a cross in it. *Stop.* Write down what you know about the function now.
3. Throw nine times more. Write down again what you see.
4. Go on to 60 throws. Make a mark in your list after 10, 20, 40 and 60.
5. Compute the average strip after 10, 20, 40 and 60 throws. Add up the numbers of the strips and divide by the number of throws. The middle of the box is 10.5.
6. Count the crosses in the left half, strips 1 to 10.
7. Count the crosses in strips 9 to 12, the four at the middle. If all places had the same chance, you would find 12 of 60 there.

**If you have no dice,** take these numbers in the order of reading:

| Draws | Numbers |
| ---: | ---------------------------------------- |
| 1 to 10 | 97 86 85 38 49 35 51 23 02 02 |
| 11 to 20 | 52 06 53 56 62 37 68 92 69 68 |
| 21 to 30 | 46 09 88 40 45 30 12 74 59 59 |
| 31 to 40 | 95 67 41 35 51 56 91 85 92 36 |
| 41 to 50 | 34 44 00 12 54 92 98 65 93 86 |
| 51 to 60 | 12 03 78 87 73 02 47 14 97 78 |

:::

## Compare

Do your own work first. This is what the printed list gives, and what a long series would give.

| Draws | Average strip, printed list | Left half | Spread of the average that you expect |
| ---: | ---: | ---: | ---: |
| 1 | 18.0 | 0 | 5.3 |
| 10 | 9.8 | 6 | 1.7 |
| 20 | 11.2 | 8 | 1.2 |
| 40 | 11.3 | 17 | 0.8 |
| 60 | 11.2 | 26 | 0.7 |

*One draw tells nothing.* A cross in strip 18 could come from any level of the box. This is no weakness of your dice. One electron never tells you its function.

*The average comes to a place where hardly anyone is.* Its scatter gets smaller with the root of the number of draws. The spread of level 2 is 0.266 of the box, or 5.3 strips. For 60 draws the average itself has a spread of $5.3/\sqrt{60} = 0.69$ strips. So in two of three runs you find an average between 9.8 and 11.2. But only 3 of the 60 crosses of the printed list are in the four strips at the middle. A long series gives 5 in 100 there, and equal chances would give 20 in 100.

*The left half gets about half.* You expect 30 crosses with a scatter of $\sqrt{60}/2 = 3.9$. A count of 24 is no reason to look for a fault. A count of 15 is.

Our sheet cheats a little. Strips 1, 10, 11 and 20 have a chance of 0.3 % each, and the sheet gives them none, because a hundred numbers are too coarse. In 60 draws you miss about 0.8 crosses in this way.

## Change one thing

- Make a sheet for level 1. How many draws do you need to tell the two levels apart? Let a friend choose the level in secret.
- Throw for the sum of levels 1 and 2 at the start of its swing. Its chances are $(\sin\pi x + \sin2\pi x)^2$ for each place. Take the middle of each strip and divide by 20.
- Do 240 draws together with three others. Does the scatter of the average get half as large?
