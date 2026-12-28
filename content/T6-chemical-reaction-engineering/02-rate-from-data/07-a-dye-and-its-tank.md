---
title: A dye and its tank
---

**A lab on paper.** You need five numbers from a paper and a calculator. In Volume P4 you asked which law these numbers obey (@lab:fad-three-points). Here you ask what the doubt costs, when somebody wants to build a vessel.

## The question

A violet dye fades with hydroxide. Three constants at one temperature fit a straight line with a foot, and they fit a power as well. Nobody can say which is right. A works wants to take 90 percent of the colour out of its water. How large must the tank be, by the one law and by the other? And how much of the activation energy can two temperatures tell?

::: lab lab:rfd-a-dye-that-fades (The tank of a fading dye) {kind=data data=crystal-violet-2020}

All the work here is with numbers. Do not get the dye or the hydroxide for it: the dye is harmful, and the hydroxide burns skin and eyes. Neither of them belongs in a kitchen.

**The constants** [@salahudeen2020, Table 1]. The hydroxide is in great excess, so the dye fades by a first-order law with the constant $k'$. (The dash here means "with this much hydroxide", as in Volume P4.) The paper gives 1.4 percent as the error of four repeats of one experiment.

| $[\ce{OH-}]_0$, mol/L | $k'$ at 21 °C, 1/min | $k'$ at 6 °C, 1/min |
| --- | --- | --- |
| 0.008 | 0.146 | not determined |
| 0.016 | 0.230 | 0.147 |
| 0.024 | 0.313 | 0.189 |

**Your work.**

1. **Two laws.** Put a straight line $k' = a + b\,[\ce{OH-}]_0$ and a power $k' = K\,[\ce{OH-}]_0^{\,m}$ through the three points at 21 °C. A ruler is good enough.
2. **The tank.** Show that a stirred tank for 90 percent needs $\tau = 9/k'$. Compute $\tau$ from both laws at 0.012, 0.024, 0.002 and 0.10 mol/L.
3. **Where does the doubt cost something?** Compare the two answers in each line. Which tank would you dare to build?
4. **The barrier.** Compute $E_\mathrm{a}$ from the two temperatures, once at 0.016 and once at 0.024 mol/L. Take 1.4 percent for the error of each constant, and compute the error of $E_\mathrm{a}$ with @eq:rfd-error-of-ea.
5. **Is the difference real?** Compare the distance of your two values with their errors. What could be the reason?
6. **The next run.** You may have two more runs. Which ones?

:::

## Compare

Do your own work first. These are our numbers.

::: figure fig:rfd-dye-data {fig=t6-02-dye-data width=1}
Left: the five constants of the paper, with the line and the power for 21 °C. Right: the space time of a tank for 90 percent by each of the two laws. The grey part is where somebody measured. Data: [@salahudeen2020].
:::

- **Two laws.** The line is $k' = 0.063 + 10.4\,[\ce{OH-}]_0$. The power is $k' = 4.06\,[\ce{OH-}]_0^{\,0.69}$.
- **The tank.** $X = k'\tau/(1 + k'\tau) = 0.9$ gives $k'\tau = 9$.

::: example ex:rfd-dye-that-fades (What the doubt costs)

| $[\ce{OH-}]_0$, mol/L | $\tau$ by the line, min | $\tau$ by the power, min |
| ---: | ---: | ---: |
| 0.002 | 108 | 161 |
| 0.012 | 47.9 | 46.9 |
| 0.024 | 28.7 | 29.1 |
| 0.10 | 8.1 | 10.9 |

*Inside the range* the two tanks differ by 2 percent. Every pump is worse than that. So take either law.

*Outside* they differ by a half at the thin end, and by a third at the strong end. There you would build a tank on a guess.

*Look back.* The doubt about the *law* is as large as ever. The doubt about the *vessel* is gone, as long as it stays inside.
:::

- **The barrier.** We get 20.4 kJ/mol at 0.016 mol/L and 23.0 at 0.024. The error of each is 0.9 kJ/mol.
- **Is the difference real?** The two values are 2.6 kJ/mol apart, and the error of their difference is 1.3. That is two errors, so it is a hint. If the true law is a line with a foot, and the foot does not feel the cold, then the stronger solution must show the larger barrier. If one bath was wrong by 1 K, both values are wrong by about 6 percent, and in the same direction. This would not explain the difference.
- **The next run.** There is no single answer. We would ask for 0.002 mol/L at 21 °C, for this parts the laws. Then we would ask for 0.016 mol/L at a third temperature, such as 35 °C, because two temperatures cannot show a bend.

**What the data rule out.** An order of zero in hydroxide. A barrier of 60 kJ/mol for the rate at a fixed mixture (@sec:rfd-ea-needs-one-law).

**What five points cannot tell.** Whether the foot is real. Whether the line of Arrhenius is straight. And whether a tank in a works behaves like a glass cell: there the water has other things in it too.
