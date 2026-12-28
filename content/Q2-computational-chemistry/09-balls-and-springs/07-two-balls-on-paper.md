---
title: Two balls on paper
---

**Not yet tested by a person.** We worked out all numbers with a program. Nobody has done this lab with a pencil for the book yet.

## The question

Two argon atoms rest at 0.45 nm. They pull each other, meet, and bounce. You are the computer. What do they do if you compute with short steps, and what if each step is five times as long? Write down a guess for both.

::: lab lab:spr-two-balls (Two balls on squared paper) {kind=activity materials=none}

You need squared paper, a pencil and a ruler of 20 cm. A pocket calculator helps, but you can do without. The short steps take about 40 minutes, the long ones five.

**The sheet.** Draw a line of 20 cm at the top. Its left end is 300 pm, its right end 500 pm. So *1 mm on the paper is 1 pm between the atoms*. Under it make eleven rows, one for each moment from 0.0 to 1.0 ps, as in @fig:spr-lab-sheet. Then make a table with four columns: distance $r$, speed $v$, kick $a$, and $r$ of the next row.

**Units that save work.** Count the time in steps. The speed is then the number of millimetres that the dot moves in one step. The kick is what the pair adds to this speed in one step of 0.1 ps. It comes from @eq:spr-push, and you read it here:

| $r$ in pm | 300 | 310 | 320 | 330 | 340 | 350 | 360 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kick $a$ | 380 | 234 | 144 | 88 | 53 | 31 | 17.5 |
| energy in kJ/mol | 14.12 | 8.11 | 4.40 | 2.12 | 0.74 | −0.09 | −0.57 |

| $r$ in pm | 370 | 380 | 390 | 400 | 410 | 420 | 430 | 440 | 450 | 460 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kick $a$ | 8.9 | 3.6 | 0.3 | −1.6 | −2.7 | −3.2 | −3.4 | −3.3 | −3.2 | −3.0 |
| energy in kJ/mol | −0.82 | −0.94 | −0.98 | −0.97 | −0.92 | −0.86 | −0.80 | −0.73 | −0.66 | −0.60 |

Take the column that is nearest to your distance. If the balls fly far beyond the table, take zero.

**The short steps.**

1. Begin with $r = 450$, $v = 0$ and $a = -3.2$. Put a dot into the first row.
2. The new distance is $r + v + \tfrac12a$. Put a dot into the next row.
3. Read the new kick at the new distance.
4. The new speed is the old speed plus the mean of the old and the new kick.
5. Go back to point 2, until all eleven rows have a dot. Join the dots.

**The long steps.** Take a new sheet. A step of 0.5 ps is five times as long, so a kick adds five times as much speed, and this speed works five times as long. In our units each kick is 25 times as large: multiply every number of the table by 25. Begin again at $r = 450$, $v = 0$ and $a = -80$, and do three steps.

**The energy.** For the last row of each sheet work out the energy. The motion has $v^2/1000$ kJ/mol with the short steps, and $v^2/25{,}000$ with the long ones. Add the energy of the pair from the table.

:::

::: figure fig:spr-lab-sheet {fig=q2-09-lab-marbles-on-paper width=1}
The sheet after two steps. In the tinted part the balls push each other away.
:::

## What you should find {#sec:spr-lab-found}

Do your own steps first. Here are ours, with the same table:

| time in ps | 0.0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $r$ in pm | 450 | 448 | 444 | 436 | 424 | 410 | 392 | 375 | 362 | 366 | 379 |
| $v$ in mm per step | 0 | −3 | −7 | −10 | −13 | −16 | −17 | −15 | −5 | 9 | 15 |

Table: The short steps, rounded to whole numbers. With another rounding you may be 1 or 2 pm away.

The dots move slowly at first, then faster. Between 0.8 and 0.9 ps the balls turn round. At the end the motion has $15^2/1000 = 0.22$ kJ/mol, and the pair has −0.94. The sum is −0.72, and at the start it was −0.66. The miss comes mostly from your table, which has one kick for each 10 pm. With the exact kick the sum ends at −0.68.

*The long steps.* The first step goes from 450 to 410 pm. This looks good. The second one goes to about 302 pm. No ball with this energy could ever get there: at 300 pm the pair has +14 kJ/mol, and we started with −0.66. The table shows a kick of $25\times380 = 9500$. The third step ends near 9700 pm. On your paper this dot lies 9.4 metres from the left end of the line, on the other side of a wall. The energy of the motion is about 3500 kJ/mol.

Nothing in the rule was changed, only the step. The balls went *through* the steep part of the wall in a single step, because nobody looked at the push on the way. This is what happened to the box in Section 5 (@sec:spr-break).

## Change one thing

- Go on with the short steps to 1.8 ps. The balls should come back to 450 pm and rest there for a moment. How near do you come? We found 440 pm at 1.6 ps with the table, and nearly 450 with the exact kick.
- Take a step of 0.2 ps, so each kick is four times as large. Do the balls bounce? How far do they come back? We found 456 pm.
- Turn the time round. In the last row of the short steps change the sign of $v$, and go on. After ten more steps you should be back at the start. @exr:spr-time-runs-back asks why.
