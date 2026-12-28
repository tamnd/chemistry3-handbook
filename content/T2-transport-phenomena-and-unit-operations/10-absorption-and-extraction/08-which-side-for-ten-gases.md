---
title: Which side for ten gases?
---

Someone brings you ten gases and one tower with rings. For which of them do you break up the water, and for which do you swirl the gas? One column of a table is enough to tell.

::: lab lab:abx-which-gas (Ten gases, two films) {kind=data data=E2/henry-constants}

No person has done this lab yet. The numbers come from a large open collection of Henry's constants [@sander2023], and we took ten of its gases.

**The numbers.** The second column is $H$, the moles in a cubic metre of water at 25 °C for each pascal of the gas above it. The third column $B$ tells how it changes with the temperature $T$ in kelvin:
$$ H(T) = H(\qty{298.15}{}\ \mathrm{K})\;\exp\!\left[B\left(\frac{1}{T} - \frac{1}{\qty{298.15}{}\ \mathrm{K}}\right)\right] . $$

| Substance | $H$ in mol/(m³ Pa) | $B$ in K |
| --- | ---: | ---: |
| helium | 0.0000039 | 15 |
| nitrogen | 0.0000064 | 1300 |
| oxygen | 0.000013 | 1500 |
| methane | 0.000014 | 1600 |
| carbon dioxide | 0.00034 | 2300 |
| sulfur dioxide | 0.013 | 2900 |
| propanone | 0.27 | 5500 |
| ammonia | 0.59 | 4200 |
| ethanol | 1.9 | 6400 |
| ethanoic acid | 40 | 6200 |

The constants count the dissolved molecules only, and not the ions that some of them make in water. Read the second digit of each as a guess.

Take $k_\mathrm{g}$ = 0.02 m/s and $k_\mathrm{w}$ = 1.0 × 10⁻⁴ m/s for all ten, as in @ex:abx-side.

1. The solubility ratio is $s = HRT$, with $R$ = 8.314 J/(mol K). Compute it for the ten substances at 25 °C.
2. Compute the two resistances and the share of the water film. Sort the ten: the water decides, the gas decides, both count. Say where you draw your borders.
3. For which substance do both films count most evenly? Compute $k_\mathrm{o}$ for it.
4. Now take the water with 5 °C. Compute $s$ again for carbon dioxide, propanone and ammonia. Does any of them change its group?
5. Your friend says: "Cold water helps every gas." Look at the column $B$. For which of the ten is this hardly true?
6. Real films differ from gas to gas, and our two coefficients do not. How much would $k_\mathrm{g}/k_\mathrm{w}$ have to change, so that oxygen would leave its group?

:::

## What we found {#sec:abx-ten-gases-answer}

Cover this part until you have your own table.

| Substance | $s$ at 25 °C | Share of the water film in percent |
| --- | ---: | ---: |
| helium | 0.0097 | 100 |
| nitrogen | 0.016 | 99.99 |
| oxygen | 0.032 | 99.98 |
| methane | 0.035 | 99.98 |
| carbon dioxide | 0.84 | 99.6 |
| sulfur dioxide | 32 | 86 |
| propanone | 670 | 23 |
| ammonia | 1460 | 12 |
| ethanol | 4700 | 4.1 |
| ethanoic acid | 99,000 | 0.20 |

*Three groups.* If you draw the borders at 90 and 10 percent, the water decides for five gases, the gas film decides for two, and three stand between. The ratio $s$ runs over seven powers of ten, and the change from one side to the other happens within two of them. So a rough value of $s$ is good enough in most cases.

*The most even one* is propanone, with 23 percent in the water and $k_\mathrm{o}$ = 0.015 m/s. Sulfur dioxide is nearly as even, on the other side.

*Cold water.* At 5 °C $s$ is 1.4 for carbon dioxide, 2350 for propanone and 3760 for ammonia. The shares of the water film fall to 99.3, 7.8 and 5.1 percent. So propanone and ammonia go over to the group in which the gas film decides. Carbon dioxide stays. Its tower gets smaller all the same, because $s\,k_\mathrm{w}$ has grown by the factor 1.6. We left $k_\mathrm{w}$ as it was. In real water the cold makes it smaller, and part of the gain is lost.

*Helium* hardly cares for the temperature near 25 °C.

*Oxygen* has $s$ = 0.032. For it to have less than 90 percent in the water, the border $k_\mathrm{g}/k_\mathrm{w}$ would have to fall from 200 to 0.3. No tower does that. Its group is safe, although our two coefficients are only round numbers.

Acids such as sulfur dioxide and ethanoic acid also split into ions, and then the water holds more than the table says. A wash with a base uses this.
