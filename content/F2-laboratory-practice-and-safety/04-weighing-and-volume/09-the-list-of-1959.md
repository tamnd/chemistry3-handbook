---
title: The list of 1959 in your spreadsheet
---

**A lab on paper.** You need a computer with a spreadsheet, or a pencil and a pocket calculator. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

A flask of 10 mL may be wrong by 0.02 mL, and a flask of 1000 mL by 0.30 mL. Which one is better? You can answer that with either name, depending on how you ask. The list has more to tell than that, and one of its rules is not written down anywhere in it.

::: lab lab:wei-flask-marks (The list of 1959) {kind=data data=flask-tolerances}

The National Bureau of Standards tested glass for laboratories and put its stamp on what was good enough. Its list from 1959 says how wrong a tool was allowed to be [@hughes1959]. The numbers are limits and not errors that somebody has measured, and the glass in a shop of today has its own limits. Here are the flasks and the cylinders.

| Flask, mL | Limit, mL | Flask, mL | Limit, mL |
| --- | --- | --- | --- |
| 1 | 0.01 | 100 | 0.08 |
| 3 | 0.015 | 200 | 0.10 |
| 5 | 0.02 | 300 | 0.12 |
| 10 | 0.02 | 500 | 0.15 |
| 25 | 0.03 | 1000 | 0.30 |
| 50 | 0.05 | 2000 | 0.50 |

| Cylinder, mL | Greatest width, mm | Limit, mL |
| --- | --- | --- |
| 5 | 11 | 0.05 |
| 10 | 14 | 0.08 |
| 25 | 19 | 0.14 |
| 50 | 23 | 0.20 |
| 100 | 29 | 0.35 |
| 250 | 40 | 0.65 |
| 500 | 50 | 1.1 |
| 1000 | 63 | 2.0 |
| 2000 | 80 | 3.5 |

All of these are made to contain. The folder `data/F2/flask-tolerances/` of this book has them as files, with the pipettes and the burettes.

**Your work.**

1. **In millilitres.** Draw the limit of the flasks against their volume. Take logarithmic axes, or the small flasks will all sit in one corner.
2. **In percent.** Divide each limit by its volume and draw again. Now answer the question of the start.
3. **Ten times larger.** How many times larger is the limit, on the average, when the flask is ten times larger? Read it from your first graph, between 10 mL and 1000 mL.
4. **The hidden rule.** For each cylinder, compute how many millimetres of its height the limit is. You need the area of the circle and @eq:wei-one-millimetre. What do you notice?
5. **One in a hundred.** You have a solution and want one that is a hundred times thinner. Here are three ways to do it:
   - 1 mL with a pipette into a flask of 100 mL;
   - 10 mL with a pipette into a flask of 1000 mL;
   - 10 mL into 100 mL, and then 10 mL of this into 100 mL once more.

   A pipette of 1 mL has a limit of 0.006 mL, and one of 10 mL has 0.02 mL. Take the limits in percent as if they were typical errors that know nothing of each other, and add their squares. Which way is best? How much water does each one need?

:::

## Compare

Do your own work first.

- **Two graphs.** In millilitres the limit climbs from 0.01 to 0.5 mL, and in percent it falls from 1 to 0.025, as in @fig:wei-lab-flasks. So the small flask has the smaller error, and the large flask knows its volume better. The flask of 10 mL has 0.2 percent, and the flask of 1000 mL has 0.03 percent, seven times less. For a solution the percent count.

::: figure fig:wei-lab-flasks {fig=f2-04-lab-flask-marks width=1}
The limits for flasks that are made to contain, from 1 to 2000 mL. Each mark on an axis is ten times the one before. Data: [@hughes1959, Table 9].
:::

- **Ten times larger.** A flask ten times larger has a limit about four times as large. From 10 to 100 mL it goes from 0.02 to 0.08, which is a factor of 4, and from 100 to 1000 mL from 0.08 to 0.30, which is 3.8. If the flask only got longer and not wider, the limit in millilitres would stay as it is. If the limit were a fixed share, the factor would be 10. The neck gets wider with the belly, but more slowly.
- **The hidden rule.** Here are the limits of the cylinders as a height:

| Cylinder, mL | 5 | 10 | 25 | 50 | 100 | 250 | 500 | 1000 | 2000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limit, mm | 0.53 | 0.52 | 0.49 | 0.48 | 0.53 | 0.52 | 0.56 | 0.64 | 0.70 |

From 5 to 500 mL the answer is half a millimetre, each time. The volume grows by a factor of 100 and the limit in millilitres by 22, and in millimetres nothing happens. The list does not say so in words, and we do not know whether its authors meant it. But it makes sense. Whoever puts a line on glass works with a ruler, and half a millimetre is as easy or as hard on a small cylinder as on a large one.

- **One in a hundred.** With $u_1$ for the pipette and $u_2$ for the flask, both in percent:

| Way | Sum of the squares | Result | Water |
| --- | --- | --- | --- |
| 1 mL into 100 mL | $\sqrt{0.6^2 + 0.08^2}$ | 0.61 % | 99 mL |
| 10 mL into 1000 mL | $\sqrt{0.2^2 + 0.03^2}$ | 0.20 % | 990 mL |
| 10 mL into 100 mL, twice | $\sqrt{2 \times (0.2^2 + 0.08^2)}$ | 0.30 % | 180 mL |

The large flask wins, and it costs a litre. The two small steps come second, and they need less than a fifth of the water. The worst way is the one that looks simplest. All the error of the first way sits in the pipette of 1 mL, and the best flask in the world would not help it.

**What can you conclude?** A chemist who can choose takes the large flask, because the share of the error is smaller. But the large flask is not always the clever choice. Each millilitre has to be bought, stored and thrown away, and for most purposes 0.3 percent is more than enough.

## Change one thing

- Do step 4 for the cylinders that are made to deliver. Their limits are 0.06, 0.10, 0.18, 0.26, 0.40, 0.80, 1.3, 2.5 and 5.0 mL. How many tenths of a millimetre did the authors add for the film that stays on the wall? We get about one.
- The list lets the neck of a flask of 100 mL be 8 to 12 mm wide. What height is the limit of 0.08 mL in the narrowest neck, and what in the widest? We get 1.6 mm and 0.7 mm. So was the list harder on flasks or on cylinders?
- Look at a cylinder or a flask of your school. Is there a number with a ± on it? Is it better or worse than the list?
