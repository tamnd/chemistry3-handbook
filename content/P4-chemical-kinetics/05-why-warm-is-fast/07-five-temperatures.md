---
title: Five temperatures
---

**A lab on paper.** You need the table below and a calculator, or a spreadsheet. A program typed the numbers from pictures of the printed pages. A second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

In P2 these constants gave you a slope of 103 kJ/mol (@lab:fas-n2o5). Now ask what the five points *know*, and what they do not. How far out can you trust the line? Does one point carry it all? And would you see a bend?

::: lab lab:war-five-temperatures (What five points know) {kind=data data=daniels-johnston-1921}

Do not make this substance. It is a strong oxidizer, and the brown gas that comes out of it damages the lungs. All the work here is with numbers.

The means of the runs at each temperature, for $\ce{N2O5}$ in the gas [@daniels1921]:

| Temperature, °C | 25 | 35 | 45 | 55 | 65 |
| --- | --- | --- | --- | --- | --- |
| $10^5 k$, per second | 3.383 | 13.47 | 49.83 | 150.0 | 486.7 |

At 0 °C the authors measured the *solid*, one run: $\qty{7.867e-7}{s^{-1}}$.

**Your work.**

1. **The line.** Compute $1/T$ and $\ln k$ and fit the five points. Write down the slope, $\ln A$, both uncertainties, and the scatter.
2. **The middle.** Find $T_\mathrm{m}$, $\ln k_\mathrm{m}$ and its uncertainty. Test @eq:war-centred: put in $1/T = 0$ and see if you get your $\ln A$ back.
3. **The forecast.** What does the line say for 0 °C, and how sure is it? Is the solid on the line?
4. **Six points.** Put the solid in as a sixth point. What happens to the uncertainty of the slope? Are you allowed to do this?
5. **Leave one out.** Fit four points, five times, and leave out another one each time. Which point has the largest say?
6. **Neighbours.** Compute the slope from each pair of neighbours: 25 and 35, 35 and 45, and so on. The four numbers differ. Is this a bend?
7. **The thermometer.** Suppose that the bath of 65 °C was in truth at 66. What would the slope be? And if *all* five were one degree higher?

:::

::: figure fig:war-data-table {fig=p4-05-data-lab-table width=0.85}
The five constants and the solid. The axis of the constants is logarithmic, and each mark is a factor of ten.
:::

## Compare

Do your own work first. These are our numbers.

- **The line.** $E_\mathrm{a} = 103.6 \pm 1.0$ kJ/mol, $\ln(A\,\mathrm{s}) = 31.5 \pm 0.4$, and the points scatter by 0.039.
- **The middle.** $T_\mathrm{m}$ = 317.5 K and $\ln(k_\mathrm{m}\,\mathrm{s}) = -7.728 \pm 0.018$. With $1/T = 0$ you get $-7.728 + 12{,}459 \times 3.1494 \times 10^{-3} = 31.51$ back.
- **The forecast.** $\qty{7.5e-7}{s^{-1}}$ at 0 °C, sure to 7 percent. The solid is 5 percent higher, so it lies in the band.
- **Six points.** The slope becomes $103.1 \pm 0.5$ kJ/mol. The uncertainty falls to a half, because the range is now much longer. Is it allowed? It is arithmetic, and arithmetic allows everything. But then you have *assumed* that the solid and the gas have the same constant, and you can no longer use the line to test it.
- **Leave one out.** The slopes are 102.8 without 25 °C, 103.7 without 35, 103.6 without 45, 104.2 without 55 and 103.3 without 65. None moves the slope by more than its uncertainty. If you leave out an end, the uncertainty grows from 1.0 to 1.7. If you leave out the middle, it does not grow. (It even falls to 0.8, because that point lies a little off the line.) Here you see it once more: the ends do the work.
- **Neighbours.** 105.5, 106.6, 95.7 and 108.6 kJ/mol. With a scatter of 0.039 each of these is uncertain by 4 to 5 kJ/mol. The lowest is about two uncertainties from the mean of the others. The numbers go down and up again and show no trend. So this is scatter, and not a bend. A bend would make them run in one direction.
- **The thermometer.** One degree at 65 °C gives 101.8 in place of 103.6. One degree at all five gives 104.2. An error that all points share hardly turns the line. An error at one end does.

**What the data rule out.** A strong bend. If you fit a curve in place of a line, the slope changes by $-4 \pm 8$ kJ/mol from 25 to 65 °C. So a change of 20 is out, and one of 5 could hide in these points.

**What they cannot tell.** If this is one step. A straight line does not say "one step". P2 shows for this reaction that it has several steps, with a fast balance in front (@mech:fas-n2o5). Its constants multiply, and by @law:war-composite the line stays straight.
