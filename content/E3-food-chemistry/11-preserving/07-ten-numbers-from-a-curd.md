---
title: Ten Numbers from a Curd
---

Two straight lines, ten measured numbers, one ruler. In this lab you get $z$ out of a table with your own hand. One of your two results will not agree with the paper. That is the interesting part.

::: lab lab:hur-line-of-the-dead (The line of the dead) {kind=data data=curd-survivors}

**What was done.** A group in Honduras and Costa Rica mixed *Salmonella* and *Listeria* into the curd of a fresh cheese, about ten million cells to a gram [@marquezgonzalez2022]. They kept small samples at five fixed temperatures and counted the living cells after different times. They did it three times. From each set they took the slope of the line and from the slope the value $D$.

**The numbers.** The rate is the number of powers of ten that are lost in a minute, as the mean of the three rounds with its standard deviation. $R^2$ says how well the counts lie on a line. A value of 1 would be perfect.

| Temperature | *Salmonella*: rate, 1/min | $R^2$ | $D$, min | *Listeria*: rate, 1/min | $R^2$ | $D$, min |
| ------ | ------------------ | ------ | ------ | ------------------ | ------ | ------ |
| 48 °C | 0.0109 ± 0.0056 | 0.49 | 91.74 | 0.0104 ± 0.0048 | 0.71 | 96.15 |
| 54 °C | 0.0623 ± 0.0148 | 0.88 | 16.05 | 0.0427 ± 0.0089 | 0.79 | 23.42 |
| 60 °C | 0.2222 ± 0.0327 | 0.92 | 4.50 | 0.1644 ± 0.0215 | 0.94 | 6.08 |
| 65 °C | 0.6182 ± 0.1098 | 0.84 | 1.62 | 0.4314 ± 0.0850 | 0.87 | 2.32 |
| 70 °C | 1.2430 ± 0.1653 | 0.93 | 0.80 | 1.1173 ± 0.1074 | 0.87 | 0.90 |

**Your work.**

1. **Logarithms.** Write $\log_{10} D$ for all ten values, with two digits after the point.
2. **Draw.** Take a sheet with squares. Put the temperature from 45 to 75 °C to the right, and $\log_{10} D$ from −0.5 to 2.5 upwards. Mark the ten points, with a filled ring for *Salmonella* and an open one for *Listeria*.
3. **The ruler.** Lay a line through each set by eye, so that the points lie on both sides of it. Read at which temperatures the line crosses 0 and 1. The distance is $z$.
4. **Compare.** The authors print 11.3 °C for *Listeria*. What do you get? Now cover the point at 48 °C with a finger, and lay the line again.
5. **Doubt.** Look at the rates at 48 °C and their standard deviations. How sure is this $D$?
6. **The milk.** Take your $z$ for *Salmonella*, and turn 30 minutes at 63 °C into a time at 72 °C. Compare it with the 93 seconds of @ex:hur-nine-degrees. What does the choice of $z$ do?

*These are measurements in one curd in one laboratory. Nobody may heat a food after them, or after a line that you drew.*

:::

## Compare

Do your own work first. These are our numbers.

- **Logarithms.** For *Salmonella* 1.96, 1.21, 0.65, 0.21 and −0.10. For *Listeria* 1.98, 1.37, 0.78, 0.37 and −0.05.
- **The ruler.** With all five points a computed line gives 10.7 °C for *Salmonella* and 10.8 °C for *Listeria*. A line by eye can well be off by 1 °C.
- *Without the point at 48 °C* the lines get flatter. Then $z$ is 12.1 °C for *Salmonella* and 11.3 °C for *Listeria*.
- **The milk.** With $z = 10.7$ °C the 30 minutes become $30 \times 10^{-9/10.7} = \qty{4.3}{min}$. With $z = 7$ °C they were 1.55 minutes. From the same half hour we get two answers that differ by nearly three.

**Why 11.3?** Our line through four points gives the number of the paper. It would be easy to say that the authors left out the first point. There would be a reason for it: at 48 °C the standard deviation is half as large as the rate, and the authors write that nothing died or grew there within an hour. But the paper does not say that the point was left out. Its own table of values from the line has $D_{60} = \qty{7.19}{min}$, and our line through four points gives 6.6. So this is not the whole story. They may have used each of the three repetitions, or another kind of line. We do not know, and we leave it open.

**What the data rule out.** That one more degree always takes away the same number of minutes. From 48 to 54 °C the value $D$ fell by 76 minutes, and from 65 to 70 °C by less than one.

**What they cannot tell.** Anything about another food. A group that worked with ground beef found that *Listeria* died more slowly in fat meat than in lean meat at 57 and 63 °C [@fain1991]. The points of the curd also bend a little. Between 48 and 54 °C the slope for *Salmonella* fits $z = 8$ °C, and between 65 and 70 °C it fits 16 °C. If this bend is real, a straight line is only a good average, and going beyond 70 °C with it would be a guess.

And look at what the authors did with their own line. For a treatment at 65 °C they did not take the mean $D$ of 2.6 minutes from the line. They took the upper edge of their uncertainty, 4.95 minutes, and that seven times. Then they tested it, and in 25 g of curd no living cell was found. This is how a margin is made.

No person has done this lab with the chapter in hand yet. We have worked through the numbers with a program.
