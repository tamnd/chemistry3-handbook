---
title: A valley by hand
---

**A lab on paper.** You need graph paper, a pencil and a calculator that has logarithms. Nobody but the writers has done it yet, and we computed our answers with a program.

## The question

You have seen a dozen valleys in this chapter, and a computer drew all of them. Do you believe that a straight line and a slack rope add up to a lowest point near 12 percent? You can find it yourself in half an hour. And once you have added the numbers by hand, you know which of the two terms wins where.

::: lab lab:ext-bottom-by-hand (Add a line and a rope) {kind=activity materials=none}

The reaction is that of @ex:ext-uphill: A turns into B, both are ideal gases at 25 °C and 1 bar, and $\Delta G^\circ = \qty{+5.00}{kJ/mol}$. The sum for one mole is @eq:ext-valley, with $RT = \qty{2.479}{kJ/mol}$.

1. **Guess.** Write down at which share $x$ of B you expect the lowest point.
2. **The line.** Make a table with eleven rows, $x = 0, 0.1, 0.2$ and so on to 1. In the second column write $5.00\,x$.
3. **The rope.** In the third column write $2.479\,[x\ln x + (1-x)\ln(1-x)]$. Your calculator refuses $\ln 0$. Write 0 for both ends, and say why this is right. How many of the other nine values must you compute?
4. **The sum.** Add both columns in a fourth one, to three decimals.
5. **The picture.** Take paper with 10 cm for $x$ from 0 to 1 and 2 cm for each kilojoule, as in @fig:ext-lab-bottom-by-hand. Draw the line, the rope and the sum.
6. **The lowest point.** Your curve is lowest somewhere between two of the eleven points. Add the rows 0.05 and 0.15, and then one or two of your own choice. Give the place with an honest range.
7. **The slope.** Lay a ruler along your curve at $x = 0.5$ and read its slope. What should it be?
:::

::: figure fig:ext-lab-bottom-by-hand {fig=p3-12-lab-bottom-by-hand width=1}
The paper for the lab, with the line and three points of the rope. The other points and the sum are your work.
:::

## Compare

Do your own work first.

| $x$ | line | rope | sum |
| ---- | ------ | ------ | ------ |
| 0 | 0 | 0 | 0 |
| 0.1 | 0.500 | −0.806 | −0.306 |
| 0.2 | 1.000 | −1.240 | −0.240 |
| 0.3 | 1.500 | −1.514 | −0.014 |
| 0.4 | 2.000 | −1.668 | +0.332 |
| 0.5 | 2.500 | −1.718 | +0.782 |
| 0.6 | 3.000 | −1.668 | +1.332 |
| 0.7 | 3.500 | −1.514 | +1.986 |
| 0.8 | 4.000 | −1.240 | +2.760 |
| 0.9 | 4.500 | −0.806 | +3.694 |
| 1 | 5.000 | 0 | +5.000 |

**The rope.** You need five values, for 0.1 to 0.5. The rope is the same from both ends, because $x$ and $1-x$ change places. The ends are 0 since $x\ln x$ goes to zero with $x$: a million times fewer molecules beat a logarithm that is only 14 lower.

**The lowest point.** At 0.05 the sum is −0.242 and at 0.15 it is −0.298. With 0.12 you get −0.310, and with 0.11 and 0.13 −0.309 and −0.308. So the place is 0.12, give or take 0.01. The formula says 0.117. The bottom is flat, and that is why a drawing finds its height well and its place badly.

**The slope.** In the middle the rope lies level, so the slope is that of the line, 5 kJ for one mole. This is @eq:ext-slope-ab with $\ln 1 = 0$. You can read $\Delta G^\circ$ from any such curve by laying a ruler on its middle.

## Change one thing

- Take $\Delta G^\circ = \qty{+2.00}{kJ/mol}$. You need only new values for the line. Where is the lowest point now?
- Take −5.00 kJ/mol. Can you draw this curve without any new sum?
- Suppose that the cylinder is at 1000 K, and pretend that $\Delta G^\circ$ stays at +5.00 kJ/mol. The rope hangs 3.35 times lower. What happens to the lowest point?

**Our answers.** For +2.00 it is at 0.31, and the sum there is −0.91 kJ. For −5.00 the picture is the mirror image of yours, tilted to the other side: the lowest point is at 0.883, and it lies 0.31 kJ below pure B. At 1000 K it is at 0.35. A hotter mixture cares less about the line.
