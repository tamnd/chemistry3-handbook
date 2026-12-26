---
title: One Tablet from Start to End
---

This is the page to which the volume has been walking. You get the certificate and all readings of one analysis, and nothing else. At the end you have a sentence that a customer can use. Take a pencil, a calculator, a sheet of paper and an hour.

## The way of the number {#sec:ubg-one-tablet}

@fig:ubg-path shows how the number gets from a certificate into a tablet. A salt of high purity gives its number to a solution of thiosulfate. The thiosulfate gives it to a solution of iodine, and the iodine counts the vitamin C.

::: figure fig:ubg-path {fig=a1-13-one-tablet-path width=1}
Three titrations in a row, from the certificate to the tablet. Under each arrow stands the balance of electrons that carries the number on.
:::

Three equations are all the chemistry that you need. You have met them in Chapter 8 (@ex:rdx-dichromate, @eq:rdx-vitamin):

- One dichromate ion takes six electrons, by way of the iodine, and so it stands for 6 thiosulfates.
- One iodine molecule stands for 2 thiosulfates.
- One molecule of vitamin C stands for 1 iodine molecule.

@fig:ubg-three-views has the last one in three views.

::: figure fig:ubg-three-views {fig=a1-13-three-views-tablet width=1}
One tablet in three views. You see a tablet in a flask. The particles are molecules of vitamin C, each of which meets one iodine. On the paper stands a chain from a certificate to a mass.
:::

**All readings on this page are invented.** Only the certificate is real [@srm136f]. The salt is poisonous and can cause cancer [@pubchem2026]. The weighing and the titration of such a salt belong in a supervised laboratory. You touch no substance today, and you do the sums.

::: lab lab:ubg-one-tablet (One tablet from start to end) {kind=data data=srm-certificates}

| Step | Readings |
| --- | --- |
| certificate of the salt | potassium dichromate, 99.9954 % ± 0.0044 %, $k$ = 2.00, $M$ = 294.185 g/mol |
| the salt against the thiosulfate, three runs | 0.2552 g and 26.01 mL; 0.2537 g and 25.88 mL; 0.2561 g and 26.08 mL |
| the iodine against the thiosulfate | 50.00 mL of iodine take 24.96 mL |
| five tablets, each in 250.0 mL; 100.0 mL of each are titrated with the iodine | 22.42, 22.82, 22.69, 22.38 and 22.77 mL |
| a blank: everything without a tablet | 0.06 mL |
| a recovery: 495.0 mg of pure vitamin C, taken through the same steps | 22.42 mL |
| the label of the box | 500 mg in each tablet |

The molar mass of vitamin C is 176.12 g/mol. @fig:ubg-sheet is a sheet for your notes.

1. *The thiosulfate.* Compute its concentration from each of the three runs, then the mean and the standard deviation.
2. *The iodine.* What is its concentration?
3. *The tablets.* Take the blank off, and use @eq:ubg-tablet. How many milligrams are in each tablet? What are the mean and the standard deviation?
4. *Without the blank.* What would somebody get who has forgotten it?
5. *The recovery.* Which part of the pure vitamin C came back?
6. *The budget.* Take the four numbers of @sec:ubg-four-numbers, but compute the repeats yourself. Combine them. Which source is the largest?
7. *The sentence.* Write the result with $U$ and $k$, in one line that a customer can read. Does the label tell the truth?
8. *A temptation.* Somebody proposes to divide the mean by the recovery, "to put back what was lost". May you? What would have to be true for that?

:::

::: figure fig:ubg-sheet {fig=a1-13-lab-tablet-sheet width=1}
The sheet to copy. The order of the fields is the order of the work. The budget has its own table with a column for the squares.
:::

## Compare {#sec:ubg-compare}

Do not read on before you have a sentence of your own. A wrong one is fine.

**The thiosulfate.** For the first run
$$ c = \frac{6 \times \qty{0.2552}{g} \times \qty{0.999954}{}}{\qty{294.185}{g/mol} \times \qty{26.01}{mL}} = \qty{0.20010}{mol/L}. $$
The three runs give 0.20010, 0.19992 and 0.20027 mol/L (@fig:ubg-standardisations). The mean is 0.20010, and the standard deviation is 0.09 percent. Each portion is above 250 mg, as the certificate asks.

::: figure fig:ubg-standardisations {fig=a1-13-three-standardisations width=1}
Three standardisations and their mean. The grey band is one standard deviation to each side. The axis covers only half a percent.
:::

**The iodine.** $c = 0.20010 \times 24.96/(2 \times 50.00) = 0.04994$ mol/L.

**The tablets.** The first one used $22.42 - 0.06 = 22.36$ mL. So
$$ m = \qty{22.36}{mL} \times \qty{0.04994}{mol/L} \times \frac{\qty{250.0}{}}{\qty{100.0}{}} \times \qty{176.12}{g/mol} = \qty{491.7}{mg}. $$
All five are 491.7, 500.5, 497.6, 490.8 and 499.4 mg (@fig:ubg-five-tablets). The mean is 496.0 mg. The standard deviation is 4.5 mg, or 0.90 percent, and the mean itself scatters with $0.90/\sqrt{5} = 0.40$ percent.

If your last digit is another one, you have rounded on the way. Keep all digits in the calculator until the end.

::: figure fig:ubg-five-tablets {fig=a1-13-five-tablets width=1}
Five tablets, their mean, and the line of the label. The dark bar is one standard uncertainty of the mean from the scatter.
:::

**Without the blank.** All five volumes are 0.06 mL larger, and the mean is 497.3 mg. This is 1.3 mg more. The number looks better, because it lies nearer to the label! So nobody will look for the fault. An error that brings you closer to what you expected is the one that stays.

**The recovery.** The reading of 22.42 mL gives 491.7 mg, and 495.0 mg had gone in. That is 99.3 percent. So 3.3 mg are missing. @fig:ubg-blank-recovery has the blank and the recovery on one scale.

::: figure fig:ubg-blank-recovery {fig=a1-13-blank-and-recovery width=1}
Left: the mean with and without the blank. Right: what went in as pure vitamin C, and what came back. Both parts have the same scale.
:::

**The budget.** The repeats have 0.40 percent, and the total is the 0.79 percent of @ex:ubg-four-sources. Of 496.0 mg this is 3.9 mg. The largest source is the end point, with 58 percent of the area.

**The sentence.** With $k = 2$ the expanded uncertainty is 7.8 mg. So:

> The tablets of this box have, on the mean, 496 mg of vitamin C with an expanded uncertainty of 8 mg ($k$ = 2, about 95 percent). Whatever else in the tablet reacts with iodine is counted as vitamin C.

Look at what the sentence tells: the substance, what was measured (the mean of a box and not one tablet), the number, how sure it is, with which factor, and what the method cannot see. Compare yours with it. What did you leave out? Most people forget the factor or the words "on the mean".

**The label.** 500 mg lie inside 488 to 504 (@fig:ubg-result-bar). The measurement has nothing to say against the label. It has not proved it, either. A box with a true mean of 492 mg would fit as well.

::: figure fig:ubg-result-bar {fig=a1-13-result-with-its-bar width=1}
The result with its expanded uncertainty, and the label. The five open points are the single tablets.
:::

**The temptation.** $496.0/0.993 = 499.3$ mg. This is almost exactly the label. Tempting? Three things would have to be true.

- The recovery must be *known*. It is one run. If such runs scatter by 0.5 percent, one of them says 99.3 ± 1.0 percent with $k = 2$, and 100 lies inside. You would repair something that may not be broken. So several recoveries come first.
- The powder must behave like the vitamin in the tablet. Pure powder dissolves in a moment. The vitamin in a tablet sits between starch and other fillers, and more of it may stay behind (@sec:sep-witness).
- What is lost must be a *part* and not a fixed amount. If each run loses 3.3 mg, whatever is in it, you must add and not divide.

If all three are true, you may correct. Then you say so, and the uncertainty of the recovery gets a line of its own in the budget (@sec:sep-honest). This laboratory did not correct, and put the doubt into the line of the end point.

::: check chk:ubg-is-it-true
Three other boxes were measured in the same way. @fig:ubg-check-label has the results, with bars for $k = 2$ and the label of 500 mg.

1. For which box does the measurement speak against the label?
2. The bar of box B is long and has the label in it. Is this box better than the others?
3. The buyer of box C says: "The measurement proves that there are 500 mg in it." What do you answer?
:::

::: figure fig:ubg-check-label {fig=a1-13-check-is-the-label-true width=1}
For the check. Three results and one label. The numbers are invented.
:::

## The second half: three protons {#sec:ubg-three-protons}

In the first half you had readings and looked for a number. Now turn it round. You have only constants and predict a whole curve before anybody has touched a burette.

The acid is phosphoric acid, and it has three protons to give away. You titrate, on paper, 25.00 mL with 0.100 mol/L of the acid. The base has 0.100 mol/L too. The constants are $\text{p}K_1 = 2.15$, $\text{p}K_2 = 7.20$ and $\text{p}K_3 = 12.35$. How many jumps will the curve have? Three protons, three jumps?

Write your guess down. Then use @eq:abt-volume, which gives the volume for each pH, and look for these pH values: at the start, and after 25.0, 37.5, 50.0 and 75.0 mL. A spreadsheet does it in a few minutes.

::: figure fig:ubg-three-protons {fig=a1-13-three-protons-predicted width=1}
The curve of phosphoric acid, computed from three constants and the constant of water. The dashed lines stand where one, two and three protons are used up.
:::

| Base added | 0 mL | 25.0 mL | 37.5 mL | 50.0 mL | 75.0 mL |
| --- | --- | --- | --- | --- | --- |
| pH | 1.63 | 4.70 | 7.20 | 9.66 | 12.18 |

You see two jumps in @fig:ubg-three-protons. From 24 to 26 mL the pH climbs by 2.2, and from 49 to 51 mL by 2.2 again. From 74 to 76 mL it climbs by 0.04, and nobody would see this in a flask. The third proton is there, but the acid holds it so fast that water competes with it. The base that you add near 75 mL makes the solution a little more basic whether it finds a proton or not (@sec:abt-distance).

This is worth something before the work. If somebody wants to titrate the third proton of phosphoric acid, you can say: do not begin, it has no end point. A sum on paper has saved an afternoon.

One doubt is left, and it has a bone too. The sum takes concentrations for activities. Chapter 6 tells you what this costs: at 37.5 mL the ions of the salt lower the pH from 7.20 to about 6.9 (@eq:act-davies). The jumps stay where they are.

## Change one thing {#sec:ubg-change}

Take the laboratory after the sensor has come. The end point has 0.30 percent now, and the readings of the five tablets are the same. Do the budget again. Which source is the largest one? How does the sentence to the customer change, and is the label still inside?

Then try the other direction. Your balance shows only 0.01 g, and you weigh one portion of 0.25 g of salt with a standard uncertainty of 0.005 g. What does the budget say now? Here is a laboratory that *should* buy a balance.
