---
title: What a proton costs
---

**A lab on paper.** You need the table below and a calculator with $\ln$, and then graph paper or a spreadsheet. Two programs typed the table from an image of the page, one after the other, and they agree. No person has compared it with the paper yet.

## The question

You warm a solution of ammonium chloride. Does the ammonium ion let go of its proton more easily, and how much heat does that take? In 1949 Roger Bates and Gladys Pinching answered this at the National Bureau of Standards in Washington [@bates1949]. They filled a glass cell with ammonia and as much ammonium chloride, and they read a voltage between two electrodes (@fig:pro-glass-cell). A voltage can be read to a hundred-thousandth of a volt, so their numbers have four decimals. Chapter 11 says how a voltage knows about oxonium.

::: figure fig:pro-glass-cell {fig=p2-08-glass-cell width=1}
The idea of the measurement, and not a copy of the apparatus of 1949. The bath stands for the one temperature that the whole cell must have during a reading.
:::

::: lab lab:pro-ammonium (The table of 1949) {kind=data data=bates-pinching-1949}

All the work is with numbers. You need no ammonia.

**The table.** The reaction for $K_\mathrm{a}$ is $\ce{NH4+ + H2O <=> NH3 + H3O+}$. The reaction for $K_\mathrm{b}$ is $\ce{NH3 + H2O <=> NH4+ + OH-}$.

| $\theta$, °C | $\mathrm{p}K_\mathrm{a}$ | uncertain by | $\mathrm{p}K_\mathrm{b}$ |
| --- | --- | --- | --- |
| 0 | 10.0813 | 0.0009 | 4.862 |
| 5 | 9.9040 | 0.0010 | 4.830 |
| 10 | 9.7306 | 0.0010 | 4.804 |
| 15 | 9.5641 | 0.0011 | 4.782 |
| 20 | 9.4002 | 0.0007 | 4.767 |
| 25 | 9.2449 | 0.0010 | 4.751 |
| 30 | 9.0926 | 0.0012 | 4.740 |
| 35 | 8.9466 | 0.0009 | 4.733 |
| 40 | 8.8047 | 0.0007 | 4.730 |
| 45 | 8.6700 | 0.0008 | 4.726 |
| 50 | 8.5387 | 0.0011 | 4.723 |

@fig:pro-ammonium-pk shows both columns. Look at it for a minute before you compute. One of the two hardly cares about the temperature.

::: figure fig:pro-ammonium-pk {fig=p2-08-ammonium-pk width=1}
The ammonium ion as an acid, and ammonia as a base [@bates1949, Table 3]. From 0 to 50 °C the acid gets 35 times stronger, and the base 1.4 times.
:::

**Your work.**

1. **How it falls.** By how much does $\mathrm{p}K_\mathrm{a}$ fall from 0 to 10 °C, and by how much from 40 to 50 °C? Is the graph against $\theta$ a straight line?
2. **A better axis.** Compute $1/T$ and $\ln K_\mathrm{a} = -2.3026\,\mathrm{p}K_\mathrm{a}$ for each row. For 25 °C you must get \qty{3.3540e-3}{1/K} and $-21.287$. Plot one against the other.
3. **The heat.** Fit a line. Its slope is $-\Delta_\mathrm{r}H/R$. Give $\Delta_\mathrm{r}H$ and its standard error. By hand, lay a ruler through the points and take the two ends of the line.
4. **What is left.** Compute for each row how far $\mathrm{p}K_\mathrm{a}$ is from your line. Compare with the third column.
5. **The disorder.** The line meets the axis at $\Delta_\mathrm{r}S/R$. What is $\Delta_\mathrm{r}S$, and what does its sign say?
6. **A prediction.** Fit again with the nine rows up to 40 °C. Write down the $\mathrm{p}K_\mathrm{a}$ that this line gives for 50 °C, and only then look at the table.
7. **The other constant.** Do step 2 for $K_\mathrm{b}$. Is it a line? Take the slope of the first four points and the slope of the last four.

:::

## The two formulas that you need

Chapter 5 has the first one. The slope gives the heat, and the point where $1/T$ would be zero gives the entropy:

$$ \ln K = -\frac{\Delta_\mathrm{r}H}{R}\,\frac{1}{T} + \frac{\Delta_\mathrm{r}S}{R} $$ {#eq:pro-lab-line}

It holds when $\Delta_\mathrm{r}H$ and $\Delta_\mathrm{r}S$ do not change with the temperature. The table can tell you whether that is so. The second formula is the standard error of a slope, and it is the one of the data lab in Chapter 6. A spreadsheet gives both with the function LINEST.

## Compare

Do your own work first. A small program, `fetch.py` in the folder of the data, fits the same line. We computed the other numbers with a second script.

- **How it falls.** By 0.351 at the cold end and by 0.266 at the warm end. The graph bends: a straight line against $\theta$ misses the points by up to 0.039, forty times their uncertainty (@fig:pro-two-axes-two-misses).
- **The heat.** The slope is $-6284 \pm 5$ K, so $\Delta_\mathrm{r}H = 6284 \times 8.3145 = 5.225\times10^4$ J/mol. This is \qty{52.25}{kJ/mol} with a standard error of 0.04. The authors have 52.22.
- **What is left.** No point is further from the line than 0.0020 (@fig:pro-ammonium-van-t-hoff). That is at most 2.4 times the stated uncertainty, so a line is nearly good enough, and not perfect.
- **The disorder.** The line meets the axis at $-0.21$, so $\Delta_\mathrm{r}S = -1.8 \pm 0.1$ J/(mol K). This is almost nothing. One positive ion becomes another one, and the order in the water hardly changes.
- **Prediction.** The line of nine rows gives $8.535 \pm 0.0014$ at 50 °C. The table has $8.5387 \pm 0.0011$. The miss is 0.0035, about twice what the errors allow. It is small, and it says that the enthalpy changes a little on the way.
- **The other constant.** Not a line. From 0 to 15 °C the slope gives \qty{8.0}{kJ/mol}, and from 35 to 50 °C only \qty{1.3}{kJ/mol}. $K_\mathrm{b} = K_\mathrm{w}/K_\mathrm{a}$, so its heat is the heat of splitting water less the heat of step 3. The second stays. The first one gets smaller as the water gets warmer.

::: figure fig:pro-two-axes-two-misses {fig=p2-08-two-axes-two-misses width=1}
What the best straight line misses, on one scale. Against the temperature the misses make a bowl, and on the better axis they nearly vanish.
:::

::: figure fig:pro-ammonium-van-t-hoff {fig=p2-08-ammonium-van-t-hoff width=1}
Eleven temperatures on one line [@bates1949, Table 3]. Below, what the line does not explain, with the uncertainty that the authors give for each point.
:::

**Which uncertainty is honest?** Your fit says 0.04 kJ/mol. The authors, with the same table, say that their enthalpy is right within 0.3. Why do they trust it less? They tried a second formula, in which the enthalpy changes with the temperature. It fits the table as well as the line does, and it gives 52.5 at 0 °C and 51.8 at 50 °C. The standard error tells you how well the points fix a line. It cannot tell you whether a line is the right thing to draw.

Heat tables give the same number by another road. There the ammonium ion has \qty{-132.51}{kJ/mol} and ammonia in water \qty{-80.29}{kJ/mol}, so the step costs 52.22 [@wagman1968]. That is a strong agreement, but we do not know whether the makers of the tables also used this paper.

## What it changes in a glass

Take water at pH 8.0 with a little ammonia in it. The share that is $\ce{NH3}$ and not $\ce{NH4+}$ is $1/(1 + 10^{\mathrm{p}K_\mathrm{a} - 8.0})$. At 5 °C this is 1.2 percent, at 25 °C it is 5.4, and at 45 °C it is 18 (@fig:pro-ammonia-share). Only $\ce{NH3}$ can leave the water and reach your nose, because an ion stays with its water. So the same water smells more when it is warm, and there are two reasons. Ammonia leaves warm water more easily: the paper has more than three times as much of it above the water at 25 °C as at 0 °C [@bates1949, page 421]. And here there is also more of it to leave.

::: figure fig:pro-ammonia-share {fig=p2-08-ammonia-share width=1}
The share of ammonia without a charge in water at pH 8.0. It is computed from the measured constants of 1949, and the small dots are their eleven temperatures.
:::

## Change one thing

- Leave out each row in turn. Which one moves $\Delta_\mathrm{r}H$ most, and why is it one at the end?
- Use 273.16 in place of 273.15, as the authors did. Does it matter?
- Before you compute: how does the pH of a solution of ammonium chloride change from 0 to 50 °C? Then use \qty{0.10}{mol/L} and the short formula.
