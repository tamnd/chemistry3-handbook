---
title: Your curve against 1923
---

**Not yet tested by a person.** A program computed the numbers of this lab, and no reader has done the sums yet. The measured numbers were typed twice from the page of 1923, both times by a program, and no person has compared them with the paper.

## The question

Your curve has at least two faults. The heat capacities are taken as fixed, and the gas is taken as ideal. One table shows both of them at once. *Can you tell them apart?*

Guess first. If a fault sits in $K$, the measured share divided by the computed one is (the same at all pressures, larger at high pressure). If the fault is the crowd of molecules, this ratio is (the same at all pressures, larger at high pressure).

Two other volumes use this table, and they ask something else. In @lab:far-one-constant you go from the percentages to one constant. In @lab:sqz-ammonia-1923 you stay at 450 °C and correct the gases. Here you take *all* temperatures and look for the pattern in what is left over.

::: lab lab:hab-against-1923 (Twenty-four points and two faults) {kind=data data=P2/larson-dodge-1923 materials=none}

You need a calculator with $\ln$ and $\mathrm{e}^x$, or better a spreadsheet, graph paper and an hour. No substance is needed. The tube of 1923 is no experiment for a home or a school.

**The table.** Percent of ammonia at equilibrium. The gas had 76.2 percent of hydrogen, 23.5 percent of nitrogen and 0.3 percent of argon [@larson1923].

| °C | 10 atm | 30 atm | 50 atm | 100 atm |
| ---: | ---: | ---: | ---: | ---: |
| 375 | 5.25 | 13.35 | 19.44 | 30.95 |
| 400 | 3.85 | 10.09 | 15.11 | 24.91 |
| 425 | 2.80 | 7.59 | 11.71 | 20.23 |
| 450 | 2.04 | 5.80 | 9.17 | 16.35 |
| 475 | 1.61 | 4.53 | 7.13 | 12.98 |
| 500 | 1.20 | 3.48 | 5.58 | 10.40 |

**Part 1. Your curve.**

1. Compute $\ln K$ for the six temperatures as in @ex:hab-one-point: first the line, then the bend. Take $\Delta H^\circ = -46{,}110$ J/mol, $\Delta S^\circ = -99.4$ J/(K mol) and $\Delta C_p^\circ = -22.7$ J/(K mol).
2. Compute $c$ with @eq:hab-share for each temperature and each pressure. 1 atm is 1.01325 bar.
3. Compute the 24 shares with @eq:hab-share-solved.

**Part 2. What is left over.**

4. *Subtract.* Write down "measured less computed" for each point. Where is the difference largest?
5. *Divide.* Write down "measured divided by computed" for each point.
6. Draw the ratios against the pressure, one line for each temperature. Compare the drawing with @fig:hab-ideal-and-measured.
7. Which fault do you see at 10 atm? Which one comes in between 50 and 100 atm?

**Part 3. The heat from the tube.**

8. Take the column for 10 atm. Turn each measured share back into a constant: $K = y/\bigl(0.3248\,(1-y)^2\,p/p^\circ\bigr)$, with $y$ as a number between 0 and 1.
9. Draw $\ln K$ upwards and $1000/T$ to the right, and lay a ruler along the points. The slope times $-R$ is the heat of the reaction in the middle of this range, for one mole of ammonia (@eq:rfm-straight-line).

:::

## Compare {#sec:hab-1923-compare}

Do your own sums first.

| °C | $\ln K$ | 10 atm | 30 atm | 50 atm | 100 atm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 375 | −4.04 | 5.19 | 13.09 | 18.97 | 29.07 |
| 400 | −4.42 | 3.68 | 9.71 | 14.51 | 23.34 |
| 425 | −4.77 | 2.65 | 7.22 | 11.06 | 18.55 |
| 450 | −5.10 | 1.93 | 5.39 | 8.42 | 14.64 |
| 475 | −5.41 | 1.43 | 4.06 | 6.44 | 11.52 |
| 500 | −5.70 | 1.07 | 3.09 | 4.95 | 9.06 |

Your last digit may differ by a few units, because we counted with one digit more in the entropy.

**The differences** grow with the pressure, in every row. At 10 atm they are 0.1 to 0.2 percent, and at 100 atm 1.3 to 1.9. It looks as if the model got ten times as bad. But the share itself has grown, too. A difference of 0.2 in 2 and one of 2 in 20 are the same fault. *Subtracting shows how much is missing. Dividing shows what kind of fault it is.*

**The ratios.**

| °C | 10 atm | 30 atm | 50 atm | 100 atm |
| ---: | ---: | ---: | ---: | ---: |
| 375 | 1.01 | 1.02 | 1.02 | 1.06 |
| 400 | 1.05 | 1.04 | 1.04 | 1.07 |
| 425 | 1.06 | 1.05 | 1.06 | 1.09 |
| 450 | 1.06 | 1.08 | 1.09 | 1.12 |
| 475 | 1.13 | 1.12 | 1.11 | 1.13 |
| 500 | 1.12 | 1.13 | 1.13 | 1.15 |

**Read it downwards.** At 10 atm the ratio goes from 1.01 to 1.12. A gas at 10 atm is nearly ideal, so this is a fault of $K$, and it grows with the distance from 25 °C. That is what a fixed $\Delta C_p^\circ$ does. You started at 25 °C with numbers that are right there, and you kept one of them for 475 degrees, although it changes on the way.

**Read it across.** From 10 to 50 atm the lines go up or down by up to 3 percent, and there is no rule for all of them. From 50 to 100 atm every line goes up, by 2 to 4 percent. A constant cannot do that, for it does not know the pressure. Here the crowd of @sec:hab-crowd begins. So you have told the two faults apart, with a division and a pencil.

**The heat.** The six constants at 10 atm are 0.0178, 0.0127, 0.0090, 0.0065, 0.0050 and 0.0037. Between the first and the last point the slope is $(-4.03 + 5.59)/(1.543 - 1.293) = 6.25$, in thousands of kelvin. Times $-8.314$ this is $-52$ kJ/mol. The table for 25 °C says $-46.1$. The heat capacities bring it to $-52.9$ in the middle of our range when a program follows them [@nistheats2026], and to $-55.4$ if $\Delta C_p^\circ$ is taken as fixed. *So gas analysis and a ruler give the heat of a reaction to about one kilojoule, and nobody has measured any heat.* They even see that the fixed $\Delta C_p^\circ$ goes too far.

**What is still missing.** The gas of 1923 was not exactly one part to three. This changes $K$ by less than 1 percent. And 100 atm is not a plant. At 300 bar the crowd counts much more, and nobody should stretch our curves up to there and order steel for it.

**If your numbers are far away.** All shares are much too small: you have used the $K$ for two moles with @eq:hab-share, which belongs to one mole. The share comes out as 0.05 where the table has 5: one is a number and the other a percentage. All ratios are about 1 percent too large: you took 1 atm for 1 bar.
