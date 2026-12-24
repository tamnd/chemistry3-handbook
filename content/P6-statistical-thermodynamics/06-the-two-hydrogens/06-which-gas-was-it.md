---
title: Which gas was it?
---

This chapter has no lab for your kitchen. Cold hydrogen is not for a home, and this book gives no step with it. But the points of 1948 are open to everybody, and so is the spectrum. You can do the work that nobody could do before 1927: compute the heat from the levels and say which gas was in the vessel.

::: lab lab:oph-four-curves (Four curves and one gas) {kind=data data=P6/hydrogen-1948}

All the work is with numbers. You need squared paper and a calculator. The points below were *measured*, in many laboratories. We read them from Figure 3 of the paper [@woolley1948] and took off the $\tfrac52R$ for the flying and for the constant pressure. What is left is the heat of the turning, in units of $R$. These are 18 of the 27 points, all between 60 and 232 K.

| $T$ in K | heat | $T$ in K | heat | $T$ in K | heat |
| ---: | ----: | ---: | ----: | ---: | ----: |
| 63 | 0.16 | 103 | 0.32 | 186 | 0.76 |
| 70 | 0.03 | 123 | 0.46 | 192 | 0.70 |
| 80 | 0.10 | 135 | 0.54 | 197 | 0.80 |
| 89 | 0.12 | 144 | 0.59 | 205 | 0.78 |
| 90 | 0.18 | 156 | 0.65 | 207 | 0.76 |
| 96 | 0.22 | 177 | 0.72 | 232 | 0.81 |

A point can stand 5 K beside its place from our reading, and more from the drawing. Look at the point at 63 K, and you see what such an error does.

Use the temperatures 100, 150 and 200 K, and $\theta_\mathrm{r} = 85.35$ K. Give the energies in units of $k\theta_\mathrm{r}$. Then they are 0, 6 and 20 on the even ladder and 2, 12 and 30 on the odd one.

1. *Guess.* Four gases are possible: one kind with all levels, all para, one to three that stays, one to three that follows. Which one do you expect to fit?
2. *Six terms.* For each temperature compute the terms of $J$ = 0 to 5, without the weights of the spins. Add the even ones to $q_\mathrm{even}$ and the odd ones to $q_\mathrm{odd}$.
3. *Two means.* For each ladder find the mean energy $\langle\varepsilon\rangle$ and the mean of the squared energy $\langle\varepsilon^2\rangle$. The heat is
$$ \frac{C}{R} = \frac{\langle\varepsilon^2\rangle - \langle\varepsilon\rangle^2}{(kT)^2}. $$ {#eq:oph-spread}
(This is @exr:prt-spread.) With your unit of energy, $kT$ is the number $T/\theta_\mathrm{r}$. You have the heat of para and the heat of ortho.
4. *The third gas.* Take one quarter of the first and three quarters of the second.
5. *The fourth gas.* Give the odd terms the weight three, put all six into one sum, and use @eq:oph-spread once more. For the gas with one kind do the same without the weight.
6. *Draw.* Put the points on squared paper and your four curves through your three temperatures.
7. *Judge.* Cross out each gas that cannot be the right one. How many are left?

:::

Finish your own work before you read on. @fig:oph-lab has the sheet, with the curves drawn from many more temperatures.

::: figure fig:oph-lab {fig=p6-06-lab-four-curves width=1}
The sheet of the lab. Dots: measured, read from Figure 3 of [@woolley1948]. Squares: the four gases at the three temperatures, from six terms. Thin lines: the same four gases from the full sums.
:::

| $T$ in K | $q_\mathrm{even}$ | $q_\mathrm{odd}$ | one kind | para | stays | follows |
| ---: | -----: | -----: | ----: | ----: | ----: | ----: |
| 100 | 1.0299 | 0.5445 | 1.047 | 0.738 | 0.210 | 0.885 |
| 150 | 1.1646 | 0.9690 | 1.013 | 1.425 | 0.545 | 0.687 |
| 200 | 1.3881 | 1.3196 | 1.006 | 1.394 | 0.770 | 0.791 |

Table: What the six terms give. A program did it, and no person has tried this lab.

**Two gases go out at once.** One kind of molecule gives one $R$ at all three temperatures, and para gives 1.4 at two of them. No point is near.

**Two are left, and here is the trap.** At 200 K the staying gas has 0.77 and the following gas 0.79. The points near it run from 0.70 to 0.80. They cannot tell the two apart. At 150 K it is 0.54 against 0.69, and the points at 144 and 156 K have 0.59 and 0.65. *They lie between the two.* With these two temperatures you may not say anything.

**The cold decides.** At 100 K it is 0.21 against 0.89, and the points beside it have 0.22 and 0.32. The gas has stayed. Go on to 77 K and it is 0.08 against 1.32, with points of 0.03 and 0.10. No error of a drawing can bridge this.

**What you should take home.** You had six numbers to compare, and four of them had nothing to say. A measurement tests a theory only where the theories *differ*. Ask for this place first, and go there.

**A small rest.** Between 90 and 160 K nearly all points lie a little above the curve that stays, by 0.07 $R$ in the mean. Is a small part of the gas following after all? Or is the drawing at fault? The curve that the authors drew into the same figure stands up to 13 K beside their own table. The points would have to move by 6 to 16 K, so this may be most of the reason. We do not know.
