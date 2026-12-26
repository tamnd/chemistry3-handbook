---
title: Four Lines, One Valley
---

**Not yet tested by a person.** The numbers of this lab come from two public lists. A program did the sums, and no reader has done the lab for us yet.

## The question

Two constants are said to describe all low rungs of a bond. If this is so, four lines must lie on one straight line, when you divide each of them by its number of steps. Do they? And how much is the valley worth that you get from them?

::: lab lab:shk-four-lines-one-valley (Four lines and a ruler) {kind=data data=overtones materials="none"}

You need squared paper, or a program that draws points, and a calculator. The work takes about 40 minutes. The table has the places of the bands of two gases, for one, two, three and four steps from the lowest rung. They are from the lists of ExoMol, whose authors fitted them to measured lines [@exomolco; @exomolhcl]. The file is `data/P5/overtones`.

| Steps $n$ | HCl: $\tilde\nu_n$, cm⁻¹ | $\tilde\nu_n/n$ | CO: $\tilde\nu_n$, cm⁻¹ | $\tilde\nu_n/n$ |
| ------ | ------------ | ------------ | ------------ | ------------ |
| 1 | 2885.98 | | 2143.27 | |
| 2 | 5667.98 | | 4260.06 | |
| 3 | 8346.78 | | 6350.44 | |
| 4 | 10,922.83 | | 8414.47 | |

1. **Guess.** Which of the two bonds has the straighter ladder? Say why, before you compute.
2. **Divide.** Divide each place by its number of steps, and keep one digit after the point.
3. **Draw.** Draw $\tilde\nu_n/n$ against $n + 1$, for each gas on a sheet of its own. Let the vertical axis begin a little below the smallest number. Leave room on the left, down to $n + 1 = 0$.
4. **The ruler.** Lay a ruler through the four points. By @eq:shk-per-step the slope is $-\tilde\omega_\mathrm ex_\mathrm e$, and the line meets the axis $n + 1 = 0$ at $\tilde\omega_\mathrm e$. Read both.
5. **The spring.** Compute the stiffness from $\tilde\omega_\mathrm e$ with @eq:shk-stiffness. The reduced masses are 0.9796 and 6.8562 u.
6. **The depth.** Compute $D_\mathrm e$ with @eq:shk-depth, take away the energy of the lowest rung, and turn the result into kJ/mol. (One cm⁻¹ is 0.01196 kJ/mol.)
7. **Compare.** Set your numbers beside 428 kJ/mol for hydrogen chloride [@janaf1998] and 1072 kJ/mol for carbon monoxide [@koput2024]. Give both errors in percent, with their signs.

:::

## Compare

Do your own work first. @fig:shk-data-lines shows our drawing.

::: figure fig:shk-data-lines {fig=p5-04-data-four-lines width=1}
The places of the lines divided by the number of steps, for both gases. The two drawings have different heights, and the same number of cm⁻¹ for each centimetre. Points from the lists of ExoMol, lines fitted by us.
:::

| | HCl | CO |
| ------------------------ | ------------ | ------------ |
| $\tilde\nu_n/n$, cm⁻¹ | 2886.0, 2834.0, 2782.3, 2730.7 | 2143.3, 2130.0, 2116.8, 2103.6 |
| $\tilde\omega_\mathrm e$, cm⁻¹ | 2989.4 | 2169.7 |
| $\tilde\omega_\mathrm ex_\mathrm e$, cm⁻¹ | 51.75 | 13.22 |
| Stiffness, N/m | 516 | 1902 |
| $D_\mathrm e$, cm⁻¹ | 43,170 | 89,040 |
| From the lowest rung, kJ/mol | 499 | 1052 |
| Error | +17 % | −2 % |

The ladder of carbon monoxide is straighter. Its atoms are heavier, so they swing less far, and they stay in the part of the valley that looks like a parabola.

**What the numbers say.** The points lie on the line within 0.2 cm⁻¹, for four lines and two constants. So the formula is good for the lowest rungs. The stiffness is the same as from two lines.

**What the numbers do not say.** They do not say what is far above the fourth rung. For one gas the depth comes out too large, and for the other a little too small. The points themselves give you no warning which way it will go. A straight line through good points is no permission to follow it to the end of the paper.

**If your numbers differ.** If your $\tilde\omega_\mathrm e$ for hydrogen chloride is near 2938, you have drawn against $n$ and not against $n + 1$. If the depth comes out four times too large, look for the four in @eq:shk-depth.

**Change one thing.** Leave out the points for three and four steps, and read the constants from the first two only. By how much does the depth change? What does this tell you about the last digits of your answer?
