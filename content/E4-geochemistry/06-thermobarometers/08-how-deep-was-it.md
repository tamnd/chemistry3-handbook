---
title: How Deep Was It?
---

Here nobody handles a stone. You get the energies of six minerals and the recipe of a garnet, and you find out how deep a rock was and which crystal it should hold. You need a pencil, a sheet of squared paper and a pocket calculator.

## The question {#sec:gba-deep-question}

*A rock has garnet, feldspar, quartz and one crystal of the formula $\ce{Al2SiO5}$. The label with its name is lost. Nobody knows the temperature either. Which crystal is it?*

The garnet holds calcium in 0.08 of its large seats. The activity of anorthite in the feldspar is 0.28. Both numbers are invented. The energies are real. They are Gibbs energies of formation in kJ for one mole, from [@robie1995].

| mineral | 800 K | 900 K | 1000 K | volume, cm³/mol |
|:--|--:|--:|--:|--:|
| anorthite | −3628.7 | −3554.0 | −3478.1 | 100.79 |
| grossular | −5672.6 | −5553.0 | −5432.2 | 125.28 |
| quartz | −765.3 | −747.7 | −730.2 | 22.69 |
| kyanite | −2189.7 | −2139.9 | −2088.8 | 44.15 |
| andalusite | −2192.7 | −2143.8 | −2093.5 | 51.52 |
| sillimanite | −2192.0 | −2143.4 | −2093.4 | 49.86 |

Table: Six minerals at three temperatures. In degrees Celsius these are 527, 627 and 727.

::: lab lab:gba-how-deep-was-it (One garnet, three temperatures) {kind=data data=mineral-energies}

1. *Foretell.* The pressure for a warmer rock will come out higher or lower? By how much for 100 °C, roughly?
2. *Take kyanite first.* For @eq:gba-shrink compute $\Delta G_T$ at the three temperatures: one grossular, two kyanite and one quartz, minus three anorthite.
3. *The volume.* Compute $\Delta V$ in the same way.
4. *The recipe.* Compute $\ln K = 3 \ln(0.08/0.28)$. Then compute $RT \ln K$ for each temperature. $RT$ is 6.65, 7.48 and 8.31 kJ/mol.
5. *The pressure.* Use @eq:gba-line three times. Kilojoules over cubic centimetres are GPa.
6. *The borders.* Kyanite becomes andalusite where $P = -\Delta G_T/\Delta V$ for this change. Compute it at the three temperatures. Do the same for kyanite and sillimanite.
7. *Draw.* Put the temperature on the lower axis from 500 to 750 °C and the pressure on the upright axis from 0 to 1.2 GPa. Draw the three lines: garnet, kyanite with andalusite, kyanite with sillimanite.
8. *Decide.* Does the line of the garnet run in the field of kyanite at all three temperatures? What is the depth at each, for 2.9 g/cm³?

:::

## Compare {#sec:gba-deep-compare}

Do your own first.

| | 527 °C | 627 °C | 727 °C |
|:--|--:|--:|--:|
| $\Delta G_T$ with garnet, kJ | 68.8 | 81.5 | 94.3 |
| $RT \ln K$, kJ | −25.0 | −28.1 | −31.2 |
| pressure from the garnet, GPa | 0.66 | 0.81 | 0.95 |
| kyanite and andalusite, GPa | 0.41 | 0.53 | 0.64 |
| kyanite and sillimanite, GPa | 0.40 | 0.61 | 0.81 |
| depth at 2.9 g/cm³, km | 23 | 28 | 34 |

Table: What we got, with $\Delta V = \qty{-66.10}{cm^3}$ and $\ln K = -3.758$.

The line of the garnet lies above both borders each time. So the lost label said *kyanite*, and we know it without the temperature. The depth is another matter. It lies between 23 and 34 km, and each 100 °C are worth about 5 km. Here a thermometer is missing.

Did you see how the large numbers behave? One grossular has an energy of more than 5000 kJ, and the answer hangs on some 50 kJ. If you round the table to whole tens, nothing is left of the result.

## Change one thing {#sec:gba-deep-change}

Take a garnet with calcium in only 0.02 of its seats, at 627 °C, beside the same feldspar. Compute the pressure as before. Is kyanite still right? If it is not, what must you change in step 2, and what comes out then?

(We get 0.34 GPa in the first round. There the border to kyanite is far above us, so the crystal is no kyanite. With sillimanite in the reaction, $\Delta G_T$ is 74.5 kJ and $\Delta V$ is −54.68 cm³, and the pressure is 0.28 GPa, or 10 km. The border between andalusite and sillimanite lies at 0.24 GPa there, so it is sillimanite, by a narrow margin.)
