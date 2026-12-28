---
title: A year in the ground
---

In a field in Potsdam in Germany five electric thermometers lie in the ground, at five depths. The weather service of Germany reads them every hour and gives the numbers to everybody [@dwdsoil2026]. Here you get a thermal diffusivity out of them, and you never touch the ground.

::: lab lab:cdc-ground (How deep does a day go?) {kind=data data=T2/soil-temperatures}

**The day.** These are readings of 3 August 2026, a sunny day. The hours are world time (UTC). The clocks in Potsdam showed two hours more. The file of the project has all 24 hours.

| Hour | 5 cm | 10 cm | 20 cm | 50 cm | 100 cm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 16.4 | 18.4 | 20.8 | 22.6 | 21.2 |
| 5 | 16.0 | 17.4 | 19.6 | 22.2 | 21.2 |
| 8 | 22.9 | 19.9 | 19.4 | 21.8 | 21.2 |
| 11 | 33.5 | 28.0 | 22.9 | 21.4 | 21.1 |
| 14 | 37.3 | 33.1 | 27.1 | 21.6 | 21.1 |
| 17 | 34.0 | 32.7 | 29.2 | 22.3 | 21.0 |
| 20 | 28.0 | 28.8 | 28.3 | 23.2 | 21.0 |
| 23 | 24.5 | 25.7 | 26.5 | 23.7 | 21.0 |

*All temperatures are in °C.* Over all 24 hours the lowest and the highest readings were:

| Depth | 5 cm | 10 cm | 20 cm | 50 cm | 100 cm |
| --- | ---: | ---: | ---: | ---: | ---: |
| lowest | 16.0 | 17.4 | 19.2 | 21.4 | 21.0 |
| highest | 37.3 | 33.5 | 29.2 | 23.7 | 21.2 |

**The year.** These are means of whole months, from December 2025 to November 2026.

| Month | 5 cm | 10 cm | 20 cm | 50 cm | 100 cm |
| --- | ---: | ---: | ---: | ---: | ---: |
| December | 1.9 | 2.2 | 2.7 | 3.7 | 5.5 |
| January | −1.3 | −1.1 | −0.7 | 0.6 | 2.7 |
| February | 0.3 | 0.2 | 0.1 | 0.3 | 1.7 |
| March | 6.6 | 6.4 | 6.3 | 5.8 | 5.4 |
| April | 12.2 | 11.8 | 11.4 | 10.3 | 8.9 |
| May | 19.6 | 19.2 | 18.5 | 16.8 | 14.3 |
| June | 25.4 | 24.9 | 24.2 | 22.3 | 19.3 |
| July | 24.2 | 24.0 | 23.7 | 22.8 | 21.1 |
| August | 23.5 | 23.3 | 23.1 | 22.4 | 21.1 |
| September | 17.4 | 17.4 | 17.5 | 17.7 | 18.0 |
| October | 10.5 | 10.7 | 11.1 | 12.0 | 13.5 |
| November | 3.1 | 3.5 | 4.1 | 5.6 | 8.0 |

1. Look at the day before you compute. At which hour is it warmest in each depth? Is it warm or cool in a depth of 50 cm at noon?
2. Compute the swing at each depth: half of the highest reading minus the lowest one.
3. Plot the *logarithm* of the swing against the depth, for the four upper depths. A wave that fades by the same factor for each centimetre gives a straight line. Read off the depth $\delta$ in which the swing falls to 37 %.
4. Get $a$ from @eq:cdc-depth, with $P = 86{,}400$ s.
5. Do steps 2 to 4 for the year, with $P = 3.156\times10^7$ s.
6. Compare the two values of $\delta$. Is their ratio near $\sqrt{365}$? Compare the two values of $a$. Give a reason why they need not be the same.
7. In January, in which depth does the mean pass 0 °C?

:::

## What the numbers say {#sec:cdc-ground-answer}

Cover this part until you have your own table.

The warmest hour is 14 at 5 cm, 15 at 10 cm, and 17 to 18 at 20 cm. At 50 cm it is still getting warmer at midnight. So at noon, when the sun burns, the ground at 50 cm is at its *coolest*. Nothing is wrong with the thermometer there. It feels the night before.

| Depth | Swing of the day | Swing of the year |
| ---: | ---: | ---: |
| 5 cm | 10.7 K | 13.4 K |
| 10 cm | 8.1 K | 13.0 K |
| 20 cm | 5.0 K | 12.5 K |
| 50 cm | 1.2 K | 11.3 K |
| 100 cm | 0.1 K | 9.7 K |

The day fades to 37 % in 20 cm, and this gives $a = 1.5\times10^{-6}$ m²/s. The year fades to 37 % in 3.0 m, and this gives $a = 0.9\times10^{-6}$ m²/s. The ratio of the depths is 15, and the root of 365 is 19. So one rule with one number comes close to two waves that differ 365 times in their period. Nobody told the ground about the rule.

Now the doubts. A single day is not a wave, because the day before was not the same. The swing at 50 cm hardly shows above the slow warming of that week. The upper ground dries in summer, and dry ground is another material than wet ground. And the last step of the year uses depths of at most 1 m to find a length of 3 m, so a small error becomes a large one. A good sentence for your report is: "$a$ is near $10^{-6}$ m²/s, good to a factor of two."

The mean of January passes 0 °C between 20 and 50 cm, at about 36 cm. A single cold night can go to another depth. This is the reason why water pipes lie deeper than that, and the exercise @exr:cdc-frost-depth goes on from here.
