---
title: Eighteen flames from 1930
---

**A lab on paper.** You need the tables below, a calculator, and paper for a drawing. A program typed the numbers from pictures of the printed pages, and a second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

One number stands behind many rows of the table in this chapter, those of all fuels with hydrogen in them: the heat of formation of water. In 1931 Frederick Rossini gave $285{,}890 \pm 40$ J for one mole [@rossini1931]. The table of this volume has 285,830 J. A careful man, a good laboratory, and 60 J between them. Is one of the two wrong?

Decide before you read on: 60 J of 285,830 J is 0.02 percent. Would you worry?

::: lab lab:hea-rossini (The heat of a small flame) {kind=data data=rossini-1931}

Do not try this with real gases. Hydrogen with oxygen explodes. All the work here is with numbers.

**What he did.** One of the two gases came out of a thin tube and burned in the other, with a flame half a centimetre long. The flame stood in a glass vessel under 3.7 kg of water, as in @fig:hea-rossini-flame. After 20 minutes the water was about 3 K warmer.

::: figure fig:hea-rossini-flame {fig=p2-03-rossini-flame width=1}
The burner of 1930, in section, drawn new after Fig. 2 of the paper [@rossini1931]. The vessel is to scale, the pot around it is not. The pot also held a heater, a stirrer and a thermometer.
:::

How do you get joules from this without trusting a table for water? He put an electric heater into the same pot and warmed it by the same 3 K. Current times voltage times time is the energy, and energy divided by the rise is the heat capacity of everything in the pot. It is the bomb of @sec:the-cup again, with a flame at constant pressure.

The amount came from a balance. He did not weigh the gases. He caught the water that formed, 2.85 g in a typical run, and divided by 18.0156 g/mol.

**One run from the beginning.** Run EE of the second set.

| Quantity | Value |
| --- | --- |
| Rise of the temperature | 2.88786 K |
| Heat capacity, from the heater | 15,682.5 J/K |
| Heat that the gases took along or brought | $-20.4$ J |
| Heat of the water that left as vapour | $-28.4$ J |
| Energy of the spark | $+9.2$ J |
| Water formed | 0.158682 mol |
| Correction from 30 °C to 25 °C | $+162$ J/mol |

The table gives each part as the pot saw it. A part with a minus is missing from the pot, and a part with a plus did not come from the flame.

**All runs.** The column "Heat" has the heat of one mole at the temperature of the run, less 285,000 J. Beside it stand two corrections, one to 25 °C and one for the pressure of the air on that day. All in J/mol.

| Set I | Heat | To 25 °C | Pressure | Set II | Heat | To 25 °C | Pressure |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B | 777 | 3 | $-30$ | A | 664 | 163 | $-5$ |
| C | 804 | 3 | $-30$ | B | 600 | 162 | 15 |
| D | 650 | 2 | 10 | D | 664 | 162 | 10 |
| E | 699 | 5 | $-35$ | E | 612 | 162 | $-5$ |
| F | 802 | 5 | 30 | BB | 621 | 161 | $-15$ |
| G | 766 | 3 | 15 | CC | 625 | 162 | $-25$ |
| H | 752 | 3 | 5 | DD | 581 | 162 | $-30$ |
| CC | 715 | 3 | $-40$ | EE | 656 | 162 | $-5$ |
| DD | 809 | 3 | 15 | FF | 610 | 162 | 0 |

With one letter, hydrogen burned in oxygen. With two letters, oxygen burned in hydrogen. Set I is from January to March 1930, near 25 °C, and Set II from April and May, near 30 °C.

**The heater.** The heat capacity of the pot, with all of its corrections, was 15,725.9 J/K in Set I and 15,720.9 J/K in Set II. The first is the mean of 11 runs, with the standard error 1.0 J/K. The second is the mean of 5 runs, with 0.8 J/K. Rossini gave the first of these five a weight of one third.

**Your work.**

1. **One run.** Compute the heat of one mole for run EE, at 30 °C and at 25 °C.
2. **Two sets.** Add the correction to 25 °C to each heat, and leave out the pressure. For each set give the mean, the standard deviation $s$ and the standard error of the mean. Draw all runs on a line, as dots.
3. **A correction that you may not trust.** Now add the pressure correction as well, and do step 2 again. What happens to $s$? What do you think of the correction?
4. **The part that all runs share.** The error of the heater hits all runs of a set alike. Give it in J/mol and combine it with the standard error of the mean. Do the two sets agree?
5. **One number.** Combine the two sets, and give the better one more weight.
6. **The joule.** The volt and the ohm in the laboratory of 1931 made a joule that was a little larger than ours. Rossini took 1.0004 for the ratio. In 1947 his bureau gave 1.000165 [@nbs1947]. Convert his own best value, 285,775 J/mol, with each factor.
7. **The verdict.** Are the 60 J a disagreement? Write two sentences, with numbers.

:::

## The formulas that you need

For $n$ runs $x_i$ with the mean $\bar{x}$:

$$ s = \sqrt{\frac{\sum_i (x_i - \bar{x})^2}{n - 1}}, \qquad u(\bar{x}) = \frac{s}{\sqrt{n}} $$ {#eq:hea-lab-error}

Two errors that have nothing to do with each other combine as $u = \sqrt{u_1^2 + u_2^2}$. Two results $x_1 \pm u_1$ and $x_2 \pm u_2$ give the best mean when each has the weight $w = 1/u^2$:

$$ x = \frac{w_1 x_1 + w_2 x_2}{w_1 + w_2}, \qquad u(x) = \frac{1}{\sqrt{w_1 + w_2}} $$ {#eq:hea-lab-weights}

## Compare

Do your own work first. A program did the same steps, and it found the numbers below.

- **One run.** The pot took up $2.88786 \times 15{,}682.5 = \qty{45288.9}{J}$. The flame gave $45{,}288.9 + 20.4 + 28.4 - 9.2 = \qty{45328.5}{J}$. Divided by 0.158682 mol this is 285,656 J/mol at 30 °C, and 285,818 J/mol at 25 °C.
- **Two sets.** Set I has the mean 285,756 with $s = 55$ and the standard error 18. Set II has 285,788 with $s = 30$ and 10. (All in J/mol.)
- **The pressure.** With this correction $s$ goes up, from 55 to 66 and from 30 to 37. @fig:hea-rossini-runs shows how it pulls the runs apart. A good correction should make the runs agree better. Rossini saw his mistake himself: a few months later he wrote that the procedure is incorrect, because the pressure of the day has almost no effect on this heat [@rossini1931b]. He printed new means, and they are the ones above.
- **The heater.** Its error is 0.0064 percent in Set I, or 18 J/mol, and 0.0048 percent in Set II, or 14 J/mol. Together with the scatter Set I has the standard error 26 and Set II 17. The two differ by 32, and the error of the difference is 31. They agree.
- **One number.** The best mean is 285,778 with the standard error 14. Rossini weighted in his own way and got 285,775. His ± 40 is about two standard errors with a little added for safety.
- **The joule.** With 1.0004 you get 285,889 (he printed 285,890). With 1.000165 you get 285,822.

::: figure fig:hea-rossini-runs {fig=p2-03-rossini-runs width=1}
The 18 runs at 25 °C, in the joule of 1931 [@rossini1931]. Full dots: hydrogen burned in oxygen. Rings: oxygen burned in hydrogen. The crosses have the pressure correction that Rossini withdrew. Each line is the mean of the dots, and each band is one standard error.
:::

**Is it a disagreement?** The table value has an uncertainty of its own, and it is also 40 J [@cox1989]. The error of the difference is $\sqrt{40^2 + 40^2} = 57$ J. So 60 J lie at the edge, and nobody could say from this that one of the two is wrong. But look at @fig:hea-rossini-against-table. With the later factor 8 J are left. So the flames seem to have been right to a hundredth of a percent, and what was off is the joule. Rossini knew that this could happen. His paper says that the conversion must be corrected when the bureau has measured its joule better.

::: figure fig:hea-rossini-against-table {fig=p2-03-rossini-against-table width=1}
The result of 1931 in three units, each with its ± 40 J, and the value of the table. Between the second line and the third no gas was burned. Only the joule changed.
:::

**What no repeat can show.** Eighteen flames and 16 runs with the heater, and not one of them has a word to say about the volt. All of them used the same standards. A hundred more runs would have made the standard error small and left the result where it was. The scatter tells you about the errors that change from run to run. For the others you have to think about what all your runs have in common.

**What we may not say.** The table does not test Rossini in full. In 1939 he computed the value again from the same 18 flames, and got 285,795 in the old joule [@rossini1939]. The molar mass of water was a new one, and the gases had a small correction. In the new joule this is 285,842. Later tables had these flames before them too. We did not check how much weight they gave them.

## Change one thing

- Hydrogen in oxygen, or oxygen in hydrogen: does it matter which gas burns in which? Compare the full dots with the rings.
- Leave out run D. How far does the mean of Set I move, and how far does its standard error? Is there a good reason to leave it out?
- The five runs with the heater in Set II are 15,716.2, 15,721.6, 15,722.2, 15,720.4 and 15,720.9 J/K. The first has the weight of one third. Take the plain mean instead. What does this do to the heat of Set II? How would you decide on such a weight, and when: before you see the result, or after?
- The printed tables have misprints. In `data/P2/rossini-1931/extract/` you find all the columns. In one run of `combustion.csv` the rise times the heat capacity does not give the total. Find it, and find the digit. In `calibration.csv` one energy is off by exactly 1000 J.
- @exr:hea-rossini-joule asks why the heater helps against one kind of error and not against the other.
