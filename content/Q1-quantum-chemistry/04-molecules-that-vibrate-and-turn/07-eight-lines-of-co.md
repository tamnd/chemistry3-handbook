---
title: Eight lines of CO
---

**A lab on paper.** You need eight numbers, a calculator and squared paper. A program took the numbers from the catalog and compared them with the file. No person has compared them yet.

## The question

How long is the bond in carbon monoxide, and how stiff is it? You may use only radio lines. And in the second part: does heavy hydrogen chloride obey the rule of the perfect spring?

::: lab lab:vib-co-and-its-lines (Length and stiffness from a printed list) {kind=data data=co-lines}

All the work here is with numbers. Carbon monoxide is a poison that nobody can smell, and nothing in this lab needs the gas.

The first eight lines of $\ce{^{12}C^{16}O}$ in the catalog of the Jet Propulsion Laboratory [@jplco2026]:

| From $J$ to $J + 1$ | Frequency, MHz | Divided by $J + 1$, MHz | $(J + 1)^2$ |
| --- | ---: | --- | --- |
| 0 to 1 | 115,271.2018 | | |
| 1 to 2 | 230,538.0000 | | |
| 2 to 3 | 345,795.9899 | | |
| 3 to 4 | 461,040.7682 | | |
| 4 to 5 | 576,267.9305 | | |
| 5 to 6 | 691,473.0763 | | |
| 6 to 7 | 806,651.8060 | | |
| 7 to 8 | 921,799.7000 | | |

**First part.**

1. Fill in the third and the fourth column. Keep all the digits, because the interesting part is in the last ones.
2. Draw the third column against the fourth. Let the scale start at 115,220 MHz.
3. Lay a line through the points. Read its value at zero and its slope. By @eq:vib-stretch-line these are $2B$ and $-4D$.
4. Compute $I = \hbar/(4\pi B)$ and then the length of the bond. The reduced mass is $\qty{1.13850e-26}{kg}$.
5. Compute the force constant from $D$ with @eq:vib-stretch.

**Second part.** The constants of two gases, in cm⁻¹ [@huberherzberg2026]:

| Molecule | $\tilde\omega_\mathrm{e}$ | $\tilde\omega_\mathrm{e}x_\mathrm{e}$ | $m_\mathrm{r}$, u |
| --- | ---: | ---: | ---: |
| $\ce{H^{35}Cl}$ | 2990.95 | 52.82 | 0.97959 |
| $\ce{D^{35}Cl}$ | 2145.16 | 27.18 | 1.90441 |

6. Compute the first step of both with @eq:vib-step. What is their ratio?
7. Compute the ratio of the two $\tilde\omega_\mathrm{e}$, and the root of the ratio of the two masses.
8. Compute the ratio of the two $\tilde\omega_\mathrm{e}x_\mathrm{e}$. Which power of the mass ratio is it?

:::

## Compare

Do your own work first. These are our numbers.

- **The third column.** 115,271.2018, 115,269.0000, 115,265.3300, 115,260.1921, 115,253.5861, 115,245.5127, 115,235.9723 and 115,224.9625 MHz.
- **The line.** It starts at 115,271.936 MHz and falls by 0.73395 MHz for each unit. So $B$ = 57,635.97 MHz and $D$ = 0.1835 MHz.
- **The length.** $I = \qty{1.45604e-46}{kg.m^2}$ and $R$ = 113.09 pm.
- **The stiffness.** $k_\mathrm{f}$ = 1,880 N/m. With it a perfect spring would have its line at 2155 cm⁻¹. The constant $\tilde\omega_\mathrm{e}$ in the table is 2170 cm⁻¹, and the first step is 2143.
- **The two chlorides.** The first steps are 2885.3 and 2090.8 cm⁻¹, with the ratio 1.380. The line of $\ce{HCl}$ in Section 1 stands at 2886, because a third, small constant adds 0.7. The ratio of the $\tilde\omega_\mathrm{e}$ is 1.3943, and the root of the mass ratio is 1.3943, too.
- **The corrections.** Their ratio is 1.943, and the mass ratio itself is 1.944.

**What the data say.** The bond is one spring. It shows itself in the turning and in the shaking, and the exchange of H for D does not change it. The first line of a molecule is not the pure spring, and this is the whole reason for the ratio 1.380 in place of 1.394.

**What they do not say.** The length 113.09 pm belongs to the lowest state of the shaking, and not to the lowest point of the valley. To get to 112.83 pm somebody had to measure molecules in the state $v = 1$, too, and to go down from there by half a step.

**The question at the end.** The catalog prints 11 digits for the first line. The length has only as many digits as the weakest number in the calculation. Which one is it: the frequency, Planck's constant, or the masses? And would more digits make the model of a stick with two balls more true?
