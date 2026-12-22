---
title: What could be wrong?
---

**A lab on paper.** You need the tables below, a calculator and graph paper, or a spreadsheet. A program typed Perrin's numbers from pictures of his book, and compared them with the text of the scan. No person has compared them with the book yet, and no person has done the lab.

## The question {#sec:ato-lab-perrin-question}

In @sec:perrin-counts four numbers gave $7.1\times10^{23}$ molecules in one mole. Today we know that it is 18 percent too much. Where did the 18 percent come from? Perhaps he counted too few grains, or the cell was warmer than he thought. Or the radius was wrong. You cannot repeat his work at the kitchen table, but you can do what he did in the evening with his notes: turn each number a little, and see what follows.

Write your guess before you start. The main cause is ______, because ______.

::: lab lab:ato-perrin (Perrin's counts) {kind=data data=perrin-1909}

**Table 1: what goes in.** Four levels, 13,000 grains in all [@perrin1913, p. 147]. The radius of a grain is 0.212 µm, and a cubic centimetre of the resin weighs 0.2067 g more than one of water. The book does not print the temperature. Take 20 °C.

| Height over the floor, µm | 5 | 35 | 65 | 95 |
| --------------------------------------- | ------- | ------- | ------- | ------- |
| Grains, with 100 at the lowest level | 100 | 47 | 22.6 | 12 |

**Table 2: fifty looks.** The grains in the small window in fifty looks at a lower level, and in fifty at a level 30 µm higher [@perrin1910]. The text calls it one of the emulsions that he used, and it does not say which.

| Level | The fifty numbers |
| -------- | ---------------------------------------------------------------------- |
| lower | 3 2 0 3 2 2 5 3 1 2 3 1 1 0 3 3 4 3 4 4 0 3 1 3 1 4 2 2 1 3 1 1 2 2 3 0 1 3 4 3 0 2 2 1 0 2 1 3 2 4 |
| upper | 2 1 0 0 1 1 3 1 0 0 0 2 0 0 0 0 1 2 2 0 2 1 3 3 1 0 0 0 3 0 1 0 2 1 0 0 1 0 1 0 1 1 0 2 4 1 0 1 0 1 |

**Table 3: the target.** Other grains, with a radius of 0.367 µm. Their places were marked every 30 s, and all steps were drawn from one common point, like shots at a target. The rings of the target are 1.96 µm wide. The root of the mean square of all steps is 7.84 µm [@perrin1913, p. 168-170].

| Ring | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | out |
| ------------------------- | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ |
| Steps found | 34 | 78 | 106 | 103 | 75 | 49 | 30 | 17 | 9 |
| Law of chance | 32 | 83 | 107 | 105 | 75 | 50 | 27 | 14 | 7 |

**Your work.**

1. **The line.** Take the natural logarithm of the four numbers of grains and plot it against the height. Fit a line. What is its slope, the half height, and $N_\mathrm{A}$? Use @eq:ato-perrin-column.
2. **Four knobs.** Make the radius 3 percent larger, and compute $N_\mathrm{A}$ again. Put it back. Then do the same with the difference of the densities, with the temperature (3 °C more), and with the slope (3 percent more). Which knob is the strongest?
3. **Is it the counting?** A count of $n$ things that come by chance strays by about $\sqrt n$. Share the 13,000 grains among the four levels as the numbers of Table 1 say. By how many percent does each count stray? Can this make 18 percent?
4. **Fifty looks.** Add up the two rows of Table 2. What half height do they give? Now take the stray of both sums into account. Between which limits does the half height lie?
5. **By chance?** Count how often 0, 1, 2, 3, 4 and 5 stand in the lower row. Then find the mean and the mean square of the distance from the mean. For things that come by chance and do not care about each other, these two are about equal.
6. **The radius.** Which radius would turn your value into $6.02\times10^{23}$? How much larger is this than 0.212 µm, in percent and in micrometres?
7. **The target.** Compare the two rows of Table 3. In which rings is the difference larger than the root of the calculated number? How far does a grain get most often?
8. **A second way.** Albert Einstein found how far a grain gets. For a mean square $\overline{d^2}$ in the time $t$ on a plane his formula gives
$$ N_\mathrm{A} = \frac{RT}{6\pi\eta r}\cdot\frac{4t}{\overline{d^2}}. $$
Here $\eta$ says how thick the liquid is. Perrin's book has 0.00105 Pa s for water at 18 °C [@perrin1913, p. 181]. Find $N_\mathrm{A}$ from Table 3. Then make $r$ 3 percent larger.

:::

## Compare {#sec:ato-lab-perrin-compare}

Finish your own work first. A small program found the numbers below from the same tables.

**The line.** The slope is $-0.0236$ for each micrometre, the half height is 29.3 µm, and $N_\mathrm{A} = 7.1\times10^{23}$.

**Four knobs.** @fig:ato-lab-knobs shows what they do. A radius that is 3 percent larger takes 8.5 percent off the result, because the volume goes with the third power. The density takes off 2.9 percent. The slope adds 3 percent. Three degrees more add only 1.0 percent, since 3 °C is a small part of 293 K.

::: figure fig:ato-lab-knobs {fig=p1-01-lab-knobs width=1}
What a change in one number does to $N_\mathrm{A}$. Each of the first three is made 3 percent larger, and the water is made 3 °C warmer.
:::

**The counting.** The four levels have about 7160, 3370, 1620 and 860 grains. The counts stray by 1.2, 1.7, 2.5 and 3.4 percent. For the slope of the line this means about 1.6 percent, and so for $N_\mathrm{A}$ too. Counting is not the cause. To reach 18 percent it would have to go wrong by eleven times its usual stray.

**Fifty looks.** The sums are 106 and 46. The upper one is 0.434 of the lower one, and that gives a half height of 24.9 µm. But $\sqrt{106}$ is 10 percent of the first sum, and $\sqrt{46}$ is 15 percent of the second. Together they make 18 percent, and the half height lies somewhere between 21 and 32 µm. The 29.3 µm of Table 1 are inside, although we do not know that it was the same emulsion. Now you see why Perrin needed thousands of looks.

**By chance?** In the lower row 0 stands 6 times, and 1 to 5 stand 11, 12, 14, 6 and 1 times. The mean is 2.12 and the mean square of the distance from it is 1.63. In the upper row the two are 0.92 and 1.07. In one row the second number is smaller, and in the other it is larger. With fifty looks this is as near as you can expect. @fig:ato-lab-fifty-looks has the bars and the law of chance.

::: figure fig:ato-lab-fifty-looks {fig=p1-01-lab-fifty-looks width=1}
How often each number of grains was in the window in fifty looks. Bars: Perrin's numbers [@perrin1910]. Dots: the law of chance for the same mean, called the law of Poisson.
:::

**The radius.** It would have to be 0.224 µm. That is 5.7 percent or 0.012 µm more. Is that likely? Perrin measured the radius of such grains by two methods, and got 0.212 and 0.213 µm [@perrin1913, p. 141]. The two agree to half a percent. If both are wrong by 5.7 percent, they are wrong in the same way.

**The target.** In no ring is the difference larger than the root of the calculated number, and in the law of chance a third of them could be. The rings where most steps end are the third and the fourth, so a grain gets most often about 5 to 6 µm in 30 s (@fig:ato-lab-target). Few steps end near the middle. This is no force that pushes the grain away. The inner ring is small, and a small ring gets few shots.

::: figure fig:ato-lab-target {fig=p1-01-lab-target width=1}
Left, 500 **simulated** steps, all drawn from one point, on rings that are 1.96 µm wide. Right, Perrin's numbers: bars for what he found, dots for what the law of chance gives [@perrin1913, p. 170].
:::

**A second way.** The mean square is $(7.84\ \text{µm})^2 = 61.5\ \text{µm}^2$. With 291 K the formula gives $N_\mathrm{A} = 6.5\times10^{23}$. With 500 steps the mean square strays by about 4.5 percent, so this is $6.5 \pm 0.3$. Here the radius is a weak knob: 3 percent more takes off 2.9 percent. The strong knob is the temperature, because warm water is thinner. At 60 °C it is only half as thick as at 20 °C [@perrin1913, p. 150], so one degree makes a difference of about 2 percent. Perrin's own result with these grains was $6.88\times10^{23}$ [@perrin1913, p. 175-176]. He measured the temperature of the water, and the book does not print it. If his water was two or three degrees warmer than ours, the two results are the same.

## Which uncertainty is honest? {#sec:ato-lab-perrin-honest}

A person who trusts only the scatter would write $N_\mathrm{A} = (7.1 \pm 0.1)\times10^{23}$. The 1.6 percent is well computed, and the true value lies far outside. More looks do not help. With a million grains you would have $7.12 \pm 0.01$, and be wrong with more confidence.

There are two sorts of error, and they need two cures. *Chance* makes the numbers stray to both sides, and it shrinks when you count more. A *constant* error, like a wrong radius, pushes every result the same way. Counting never shows it. Only a second way can, one that leans on the number less or not at all. In the first way the radius enters with its third power, and in the second way only once. If the radius is the weak spot, the two ways must disagree. Yours give 7.1 and 6.5.

Does that prove that it was the radius? No. The grains in the two experiments are not the same, and we had to guess the temperature. The law also asks for a few things that nobody checked for us. Do the grains push each other apart a little? Was the resin in the water as dense as the dry one? The printed book does not answer this. We can say which cause is *large enough*, and that is where a lab on paper ends.

This is why he went on to thirteen ways. A constant error in one of them does not sit in the other twelve.

## Change one thing

- Use only the lowest and the highest level, and draw the line through these two. How much does $N_\mathrm{A}$ change?
- Perrin counted grains of mastic with a radius of 0.52 µm, at levels 6 µm apart: 1880, 940, 530 and 305 [@perrin1913, p. 148]. Find the half height. Does the square root of each count cover its distance from your line?
- Suppose that a tired eye misses every tenth grain, at all levels alike. What happens to the slope? And what happens if it misses more grains where there are many?
