---
title: The notebook of 1850
---

**A lab on paper.** You need the table below, a calculator and paper for a drawing. The numbers are measurements. James Prescott Joule printed them in 1850, and we took them from a scan of his collected papers [@joule1850]. A machine had read the scan, and 27 of the 280 numbers in our file had to be put right with the help of two other columns of the same table. Nobody has compared them with the picture of the page. The file `data/P3/joule-1850/CITATION.md` says how it was done.

## The question

How much work warms one gram of water by one kelvin? And how well do six experiments of one man answer this?

::: lab lab:acc-joule-1850 (Six experiments of Joule) {kind=data data=joule-1850}

All the work here is with numbers. In each experiment the lead fell twenty times. The table has the sum of the falls in inches and three temperatures in degrees Fahrenheit: the mean of the air, and the water before and after.

| Experiment | Fall, in | Air, °F | Water before, °F | Water after, °F |
| --- | --- | --- | --- | --- |
| 1 | 1256.96 | 57.698 | 55.118 | 55.774 |
| 2 | 1255.16 | 58.085 | 55.882 | 56.539 |
| 3 | 1253.66 | 60.788 | 58.870 | 59.515 |
| 4 | 1252.74 | 61.001 | 59.592 | 60.191 |
| 5 | 1251.81 | 60.940 | 60.222 | 60.797 |
| 6 | 1254.71 | 59.919 | 59.795 | 60.357 |

**What you need besides.** One inch is 2.54 cm. A step of 1 °F is $\frac{5}{9}$ K. The lead that pulls has 26.13 kg, after the friction of the pulleys has been taken off. The springing of the strings adds 23 J to each experiment. Water and metal together count as 6316 g of water.

**The room.** Before or after each experiment Joule left everything as it was for the same time, with the wheel at rest. So he knew what the air of the cellar did. We drew a line through his forty trials at rest. If the air is warmer by $d$ than the mean of the water (in °F), the water gains
$$ e = \qty{0.0464}{}\,d - \qty{0.0020}{} $$ {#eq:acc-room}
in °F during one experiment, without any stirring.

**Your work.**

1. **The rise.** Calculate the rise of the temperature in each experiment, in °F. What do you notice?
2. **The room.** Find the mean temperature of the water in each experiment, then $d$, and then $e$ with @eq:acc-room. Subtract $e$ from the rise.
3. **The units.** Change the corrected rise to kelvin and the fall to metres.
4. **The work.** $w = \qty{26.13}{kg} \times \qty{9.81}{m/s^2} \times h + \qty{23}{J}$.
5. **The number.** Divide the work by 6316 g and by the rise in kelvin. You get six values in J/(g K). Find their mean.
6. **The doubt.** Find the standard deviation $s$ of the six values. The mean has the uncertainty $s/\sqrt 6$. Is the value of today, 4.19, inside?
7. **Without the room.** Do step 5 once more for the first and for the last experiment, without step 2. What would Joule have found?

:::

## Compare

Do your own work first. A program did the same steps.

| Experiment | Rise, °F | $e$, °F | Corrected, °F | Corrected, K | Work, J | J/(g K) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.656 | 0.102 | 0.554 | 0.308 | 8207 | 4.23 |
| 2 | 0.657 | 0.085 | 0.572 | 0.318 | 8195 | 4.08 |
| 3 | 0.645 | 0.072 | 0.573 | 0.318 | 8185 | 4.07 |
| 4 | 0.599 | 0.049 | 0.550 | 0.305 | 8179 | 4.24 |
| 5 | 0.575 | 0.018 | 0.557 | 0.309 | 8173 | 4.18 |
| 6 | 0.562 | −0.009 | 0.571 | 0.317 | 8192 | 4.09 |

- The mean of the six is 4.15 J/(g K), the standard deviation is 0.08, and the uncertainty of the mean is 0.03. The value 4.19 is a little more than one uncertainty away. So the six agree with it.
- All forty give 4.17 with an uncertainty of 0.01. Joule took a slightly different way through the numbers and found 4.16.
- These are three numbers for one thing: 4.15 are the first six, 4.17 are all forty on our way, and 4.16 is what Joule printed.
- Without the room the first experiment gives 3.57 and the sixth gives 4.15. The first looks as if water were easier to warm. But the cellar was more than 2 °F warmer than the water, and it helped.

Look at the first column of the results again. The raw rises fall from 0.656 to 0.562, and one could think that the paddle got tired. After the correction they jump up and down with no direction (@fig:acc-room). This is how it should be when only chance is left.

::: figure fig:acc-room {fig=p3-02-room-and-rise width=0.97}
The six experiments of the table [@joule1850]. Grey: the rise as Joule read it. Red: the rise after the part of the room is taken off. The arrows are this part.
:::

**What we may not say.** Forty experiments do not make the thermometer right. If its degree is too long by half a percent, all forty are wrong by half a percent. The mean is 0.6 percent below today's value, and its uncertainty from the scatter is only 0.3 percent. Something small and constant is hidden there. We do not know what it is.

## Change one thing

- Use only the first three experiments. How large is the uncertainty now? Would you have printed the number?
- In which of the six is the correction for the room smaller than the scatter? What would you do in a cellar whose temperature you can choose?
- The file `data/P3/joule-1850/extract/water.csv` has all forty, with the trials at rest. Draw the gain at rest against $d$, and find our line yourself.
