---
title: Five speeds in a glass
---

**A data lab.** You need the table below and a calculator, or the file and a spreadsheet. The liquid of this measurement is a laboratory solution. Read about it and compute with it; do not make it.

## The question

Somebody recorded five ducks of one couple for a course. The file has no area and no diffusion coefficient, and one of its columns has an unclear heading. What can a ruler find out?

::: lab lab:duk-five-speeds (Five speeds of one couple) {kind=data data=P7/ferrocyanide-voltammograms materials=none}

The partner is the ferrocyanide ion, $\ce{[Fe(CN)6]^{4-}}$, with 4 mmol/L in water at 21 °C. At the metal it gives one electron. The potential goes from 0 to 0.80 V and back, against a silver chloride electrode [@vanegas2024].

| scan speed, mV/s | first peak, V | current, µA | current at 0.10 V, µA | second peak, V | current, µA |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 20 | 0.292 | 41.6 | 1.7 | 0.213 | −34.2 |
| 50 | 0.292 | 74.3 | 12.6 | 0.212 | −63.1 |
| 100 | 0.292 | 114 | 28.1 | 0.207 | −97.6 |
| 125 | 0.301 | 134 | 36.6 | 0.209 | −114 |
| see step 5 | 0.304 | 152 | 44.5 | 0.207 | −129 |

**Your work.**

1. **Predict.** From 20 to 125 mV/s the speed grows 6.25 times. By which factor does the first peak grow, if the ions walk?
2. Divide each of the first four peaks by the root of its speed in V/s. Is the result the same for all?
3. At 0.10 V the couple does not react yet, but a current flows. Take it off from the peak, and divide again.
4. Plot the current at 0.10 V against the speed. Does it grow like the root or like the speed? What may it be?
5. In the file the numbers of the last row stand under two headings, 150 and 200 mV/s. Which of the two fits the other four rows? Use step 3.
6. Compute the middle and the distance of the peaks for each row. The mark for one electron at 21 °C is 57 mV. Is the couple fast by this ruler?
7. The file gives $D = \qty{7.26e-6}{cm^2/s}$ for this ion. Find the area of the electrode from the row of 100 mV/s with @eq:duk-peak.

:::

Do your own work first. The rest of the page has our results.

## Compare

**The peaks.** All currents in µA, and the root is taken of the speed in V/s.

| speed, mV/s | peak over root | peak without the current at 0.10 V | this over root | middle, V | distance, mV |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 20 | 294 | 39.9 | 282 | 0.2525 | 79 |
| 50 | 332 | 61.7 | 276 | 0.2520 | 80 |
| 100 | 360 | 85.9 | 272 | 0.2495 | 85 |
| 125 | 379 | 97.4 | 275 | 0.2550 | 92 |
| 150 | 392 | 107.5 | 278 | 0.2555 | 97 |

::: figure fig:duk-lab-five-speeds {fig=p7-10-lab-five-speeds width=1}
The five measured curves, and the two ways to read their first peak. From zero (upper dots), the numbers climb. From the current before the peak (lower dots), they stay. Data: Vanegas, 2024, CC BY 4.0 [@vanegas2024]; the division is ours.
:::

**The root.** The prediction is $\sqrt{6.25} = 2.5$. Raw, the peak grows 3.2 times, and that is too much. Without the current at 0.10 V it grows 2.44 times. The third column of numbers is the same within 4 percent. So the ions walk.

**The current before the peak.** From 50 to 125 mV/s the speed grows 2.5 times and this current 2.9 times. The root would give 1.6. So it goes with the speed, and a bit faster. A filling current goes with the speed. But a straight line through these dots does not pass through zero: at 20 mV/s only 1.7 µA are left. So there is more in it than one filling.

**The heading.** With 150 mV/s the last row gives 278, as the others do. With 200 mV/s it would give 240. So 150 fits. This is a good use of a law: it can check a label.

**The distance.** It is 79 to 97 mV, and the mark is 57. By the ruler of this chapter the couple is not fast here. A rate or a resistance could do it, as in @sec:duk-tell-apart. The page of the data set names only 1 mmol/L of extra salt, less than the partner itself. If this is not a slip of the pen, a resistance is likely, and the field in the liquid pulls the ions too.

**The area.** $D = \qty{7.26e-10}{m^2/s}$, $c^* = 4$ mol/m³ and $T = 294$ K give
$$ j_\mathrm{p} = \qty{0.4463}{}\times\qty{96485}{}\times4\times\sqrt{\frac{\qty{96485}{}\times\qty{0.10}{}\times\qty{7.26}{}\times10^{-10}}{\qty{8.314}{}\times294}} = \qty{9.22}{A/m^2}, $$
which is 0.92 mA/cm². With 85.9 µA the area is 0.093 cm². The other rows give 0.093 to 0.097 cm².

## How sure can we be?

- We cannot check the area, since the file does not name it. A rough metal has more area than its outline, and only the outline counts for a layer of 20 µm.
- The current at 0.10 V is not the true line under the peak. The line may climb on the way to 0.29 V. With another line the numbers move by several percent.
- For each speed there is one curve. We do not know how far a second one would lie from it.
- Above 0.45 V the current climbs again. There another reaction begins, and its product may disturb the way back.
- The value of $D$ stands in the workbook without a source.
- We read the file with a program. No person has compared our table with it yet.

## Change one thing

- Read the second peak against the tail of the first one. Extend the tail by hand from 0.35 to 0.45 V. Which ratio of the peaks do you get?
- Assume that one resistance makes the whole distance. Compute it for 20 and for 150 mV/s from (distance − 57 mV) over the sum of both peak currents. Is it the same one?
- Take the area as 0.095 cm², and find $D$ from the row of 20 mV/s.

**Our answer to the second one.** At 20 mV/s: $(79 - 57)/(41.6 + 34.2) = 0.29$ mV/µA, so 290 ohm. At 150 mV/s: $(97 - 57)/(152 + 129) = 0.14$ mV/µA, so 140 ohm. One resistance does not explain all rows. Nor does a slow electron by itself: a rate that gives 79 mV in the slowest scan would give about 113 mV in the fastest one. A real couple may have both reasons at once.
