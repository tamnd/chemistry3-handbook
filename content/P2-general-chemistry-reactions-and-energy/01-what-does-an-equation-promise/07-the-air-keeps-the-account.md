---
title: The air keeps the account
---

**A lab on paper.** You need the table below, a calculator and graph paper, or a spreadsheet. The numbers are measurements of real air.

## The question

A fire takes oxygen out of the air and gives carbon dioxide to it. For each fuel a balanced equation says how much of one goes with how much of the other. People burn so much that the whole air must show it. Does it? And if the two amounts do not fit together, what do you learn?

On the mountain Mauna Loa in Hawaii, 3397 m above the sea, people fill glass flasks with clean air. A laboratory in California measures the carbon dioxide and the oxygen in them. The first flasks are from 1991 [@scripps2026]. @fig:eqp-scripps-co2-o2 shows all the months up to 2025.

::: figure fig:eqp-scripps-co2-o2 {fig=p2-01-scripps-co2-o2 width=1}
The air of Mauna Loa month by month, from flasks [@scripps2026]. Both graphs count from the mean of the year 2000, and equal heights mean equal numbers of molecules. Oxygen falls faster than carbon dioxide rises. The small teeth are the seasons.
:::

## The unit "per meg" {#sec:eqp-per-meg}

Of a million molecules of dry air, about 420 are $\ce{CO2}$. That is 420 [ppm]{.idx}, parts per million. One more molecule in the million is easy to see among 420. But 209,500 of the million are $\ce{O2}$, and one less among so many is hard to see. @fig:eqp-thousand-of-air shows a thousand, and you can look for the $\ce{CO2}$ in it. So the laboratory compares the oxygen with the nitrogen of the same flask, and it compares this ratio with the ratio in a tank of old air. The result is a small relative change, counted in millionths, and its name is [per meg]{.idx}. A value of $-400$ per meg says that 400 of each million oxygen molecules are gone.

::: figure fig:eqp-thousand-of-air {fig=p2-01-thousand-of-air width=1}
A thousand molecules of dry air [@noaa1976, Table 3], with the $\ce{CO2}$ of today. There is less than half a molecule of it, 0.42. In a real gas the molecules stand about ten times their own width apart.
:::

How many ppm of the air is that? Fires do not touch the nitrogen, so its amount stays the same, or nearly the same. Then the ratio changes only because the oxygen changes:

$$ \frac{\Delta(n_{\mathrm{O_2}}/n_{\mathrm{N_2}})}{n_{\mathrm{O_2}}/n_{\mathrm{N_2}}} = \frac{\Delta n_{\mathrm{O_2}}}{n_{\mathrm{O_2}}} $$ {#eq:eqp-per-meg}

One mole of air has 0.2095 mol of $\ce{O2}$. One per meg is a millionth of this, so it is 0.2095 millionths of the mole of air. Multiply per meg by 0.2095, and you have the change of the oxygen in ppm of the air. Now both gases have the same unit, and you can put them into one equation.

::: lab lab:eqp-air (The oxygen that is gone) {kind=data data=scripps-o2-mlo}

Each number is the mean of one year.

| Year | $\ce{O2}$, per meg | $\ce{CO2}$, ppm | Year | $\ce{O2}$, per meg | $\ce{CO2}$, ppm |
| --- | --- | --- | --- | --- | --- |
| 2000 | −252.7 | 369.67 | 2014 | −560.5 | 398.95 |
| 2002 | −289.6 | 373.22 | 2016 | −609.4 | 404.25 |
| 2004 | −336.0 | 377.52 | 2018 | −668.6 | 408.74 |
| 2006 | −377.1 | 381.91 | 2020 | −713.0 | 414.03 |
| 2008 | −420.3 | 385.77 | 2022 | −762.4 | 418.31 |
| 2010 | −463.3 | 389.84 | 2024 | −817.1 | 424.39 |
| 2012 | −510.7 | 393.84 |  |  |  |

**Your work.**

1. **What the equations say.** Balance the burning of carbon, of octane $\ce{C8H18}$ for petrol, and of methane $\ce{CH4}$ for natural gas. How many moles of $\ce{O2}$ does each one take for one mole of $\ce{CO2}$?
2. **A guess.** People burn all three. Between which two numbers must the ratio of the air lie? Write it down.
3. **One unit.** Change the oxygen to ppm of the air. Count both gases from the year 2000, so that this year has zero and zero.
4. **Two years.** By how many ppm did $\ce{CO2}$ go up from 2000 to 2024, and by how many did $\ce{O2}$ go down? Divide.
5. **All years.** Plot the change of oxygen against the change of carbon dioxide. Draw the three lines of step 1 into the same graph. Fit a line to the points, and give its slope with the standard error.
6. **The odd year.** One point lies further from your line than the others. Which one?
7. **The account.** Say that all of the lost oxygen went into fires. How much carbon dioxide did they make, if they burned only carbon, only petrol, or only methane? Compare it with what is in the air.

:::

## Compare

Do your own work first. The programs of the figures do the same steps, and they found the numbers below.

- **The equations.** $\ce{C + O2 -> CO2}$ takes 1 mol. $\ce{2C8H18 + 25O2 -> 16CO2 + 18H2O}$ takes $25/16 = 1.56$ mol. $\ce{CH4 + 2O2 -> CO2 + 2H2O}$ takes 2 mol. The more hydrogen a fuel has, the more oxygen goes into water. The laboratory uses 1.17 for solid fuel, 1.44 for liquid fuel and 1.95 for gas [@scripps2026]. So any mixture of fires gives a ratio between 1 and 2.
- **Two years.** Carbon dioxide went up by 54.7 ppm and oxygen went down by 118 ppm. The ratio is 2.16.
- **All years.** The slope of the 13 points is −2.18, with a standard error of 0.014. The points lie below all three lines of @fig:eqp-scripps-ratio. No mixture of the three does this.
- **The odd year.** It is 2018, 1.7 ppm below the line. The file `extract/monthly.csv` shows why. December 2018 has −776 per meg, and the months around it lead you to expect about −680. One bad month pulls the whole year down. Without 2018 the slope is −2.17.

::: figure fig:eqp-scripps-ratio {fig=p2-01-scripps-ratio width=1}
What the equations allow and what the air did, 2000 to 2024. A point goes to the right when the air gains $\ce{CO2}$, and down when it loses $\ce{O2}$. Data from [@scripps2026].
:::

So the guess of step 2 fails, and it is good that you wrote it down. Is an equation wrong? Atoms do not vanish, and nobody has a fuel that takes 2.18. Go back to the glass on the scale. There too the numbers did not fit, until you asked what had left the pan. Here the oxygen is the witness. It says how much was burned. Measured against that, the carbon dioxide in the air is too *little*. @fig:eqp-scripps-missing has the account of step 7.

::: figure fig:eqp-scripps-missing {fig=p2-01-scripps-missing width=1}
The $\ce{CO2}$ that 118 ppm of oxygen make, for three fuels. The full part of each bar is still in the air. The dashed part went somewhere else.
:::

Even if every fire had burned pure methane, 59.1 ppm were made, and only 54.7 stayed. With petrol 21 ppm are missing. Real fires burn all three fuels, so the true gap is large, tens of ppm. The missing carbon dioxide went into the sea and into plants. The equation cannot tell you how much went where, and it cannot even tell you that it is these two. It tells you that something is missing. Chapter 13 looks for it in the sea.

**Is the gap safe?** Two things that we left out make it larger. A plant that grows gives oxygen back to the air, and a sea that gets warmer lets some of its oxygen go. So the fires took more than 118 ppm, and they made more carbon dioxide than our bars show. The other way round, cement gives off $\ce{CO2}$ without taking oxygen, and this too makes the gap larger.

**Which uncertainty is honest?** The standard error of 0.014 holds the scatter about one line. Fit the years 2000 to 2012 and then 2012 to 2024. You get −2.22 and −2.13, and they differ by six times that error. The air need not follow one straight line, because the mixture of fuels changes and so does the sea. So give the slope as −2.2, with an uncertainty of 0.05 or so.

**Do we run out of breath?** No. The 118 ppm come out of 209,500. That is one molecule in 1800 in 24 years. Your lungs do not feel it. A good instrument does.

## Change one thing

- Take the means of all the years from 1991 on, in `data/P2/scripps-o2-mlo/extract/yearly.csv`. The first two years have only 7 and 9 months with oxygen. Does the slope change when you leave them out?
- Look at the teeth in the monthly file. Oxygen is high in autumn, when carbon dioxide is low. Which equation runs in the leaves of the northern forests, and what ratio does it give? The teeth of the oxygen are larger than this. What else could breathe with the seasons?
- One month of 2022 is also odd. Find it. Would you leave it out? Write down your rule *before* you look at what it does to the slope.
