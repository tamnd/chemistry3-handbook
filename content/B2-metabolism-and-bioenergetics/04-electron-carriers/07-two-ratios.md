---
title: Two Ratios from a Table
---

A table of potentials has two lines that differ from all others. They give a second value, "in a cell", and beside it a ratio. Two numbers for one thing! Such a place in a table is a gift, for you can test whether the table agrees with itself.

::: lab lab:nad-two-ratios (Two ratios) {kind=data data=half-reactions}

We have copied these lines from a table on Wikipedia [@wikipediahalfreactions2026].

| Carrier | $E^{\circ\prime}$ | $E$ in a cell | Ratio in the table |
| ------------ | ------------ | ------------ | ------------------------ |
| NAD⁺/NADH | −0.320 V | −0.280 V | 30 empty for each full one |
| NADP⁺/NADPH | −0.320 V | −0.370 V | 50 full for each empty one |

1. *Guess.* Which carrier has moved up on the ladder, towards the fuels, and which one down? Why do they move in opposite directions?
2. *Steps of ten.* A ratio of 30 is $10^{1.48}$, and a ratio of 50 is $10^{1.70}$. Divide each shift by its exponent. How many millivolts do you get for each factor of ten?
3. *The law.* Compute the same number from @eq:nad-real-potential, at 25 °C and at 37 °C.
4. *Backwards.* Which ratio belongs to −0.280 V, and which one to −0.370 V? Do it for both temperatures. Which of the two lines agrees with itself?
5. *Who can load whom?* A step may climb by 10 kJ/mol at most. Can lactate (−0.19 V), malate (−0.17 V) or succinate (+0.03 V) fill an NAD⁺ that stands at −0.280 V? And one of the cytosol, at −0.228 V?
6. *What is missing?* The table gives one number for "a cell". Which cell is it? What would you like to know?

:::

## Compare {#sec:nad-ratios-compare}

**The guess.** NAD⁺ is mostly empty, so it takes gladly. It moves *down* in our drawing, away from the fuels, to −0.280 V. NADPH is mostly full and pushes. It moves up.

**Steps of ten.** The first line gives $40/1.48 = 27$ mV and the second one $50/1.70 = 29$ mV. That is near, and it is not equal.

**The law.** $2.303\,RT/2F$ is 29.6 mV at 25 °C and 30.8 mV at 37 °C.

**Backwards.** At 25 °C, −0.370 V belongs to 49 full ones for each empty one. The table has 50, so this line agrees with itself, and it was computed for 25 °C. At 37 °C it would be 42. The other line does not agree so well. For −0.280 V one needs 23 empty ones for each full one at 25 °C, and 20 at 37 °C. A ratio of 30 would give −0.276 V at 25 °C. Somebody has rounded, or the two numbers come from two sources. We do not know which.

Is that an error? It is 4 mV, or 0.8 kJ/mol. You have learned something about the table all the same: its second digit after the point is safe, and the third one is not.

**Who can load whom?** Ten kilojoules with two electrons are 0.052 V.

| Fuel | To NAD⁺ at −0.280 V | To NAD⁺ at −0.228 V |
| ------------ | ------------------------ | ------------------------ |
| lactate | +17.4 kJ/mol, no | +7.3 kJ/mol, yes |
| malate | +21.2 kJ/mol, no | +11.2 kJ/mol, just not |
| succinate | +59.8 kJ/mol, no | +49.8 kJ/mol, no |

In the cytosol lactate can fill the tray, and malate almost can. "Almost" is no wall. If the product is taken away, malate can do it as well (@ex:nad-malate). For succinate there is no such help. It lacks 50 kJ/mol, and that is a factor of 200 million.

**What is missing.** Everything that would make it a measurement: the kind of cell, the room in the cell, the method and the uncertainty. "In a cell" is a phrase and no address. The numbers of @ex:nad-real-ratio name their rooms, and they differ from this one.
