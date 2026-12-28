---
title: Seven lines with a calculator
---

**Not yet tested by a person.** We checked the numbers with a program, and nobody has done this lab with a pocket calculator. If you do it, tell us where you got stuck.

Two gases have almost the same mass and nearly the same bond. Do they have the same entropy? You need a pencil, a pocket calculator with a key for the natural logarithm, and half an hour. There is no substance in this lab.

*Your guess.* The entropy of CO is ______ J/(mol K) larger or smaller than that of $\ce{N2}$. The reason is ______

::: lab lab:ens-with-a-calculator (An entropy in seven lines) {kind=activity kit=kitchen materials="paper 1 piece"}

**The inputs.** They come from measured spectra [@huberherzberg2026].

| | $\ce{N2}$ | CO |
| --- | ---: | ---: |
| mass $M$ in u | 28.006 | 28.010 |
| number of equal turns $s$ | 2 | 1 |
| constant of turning $B$ in cm⁻¹ | 1.9896 | 1.9225 |
| wave in cm⁻¹ | 2330 | 2143 |

*Copy the sheet* of @fig:ens-lab-sheet and fill it for nitrogen, line by line. Write four digits after the point in the lines 1, 3 and 5. For line 6 use @eq:ens-shake, or, because $x$ is large, the short form $R\,(x+1)\,\mathrm e^{-x}$.

::: figure fig:ens-lab-sheet {fig=q2-06-lab-sum-sheet width=1}
The empty sheet for 298.15 K and 1 bar, with entropies in J/(mol K).
:::

**Do it again for CO.** Before you begin, look at the four inputs and say which line will change most.

**Shake the inputs.** Take nitrogen again and change *one* input by one percent: first the mass, then the length of the bond, then the wave. The constant $B$ goes with $1/r^2$, so a bond that is 1 % longer makes $B$ smaller by 2 %. Write down how much line 7 changes each time. Guess the order of the three before you compute.

**One line for your notebook.** Which input of a program must be good for an entropy of a stiff gas, and which may be bad?
:::

## Compare {#sec:ens-lab-compare}

Do not read on before your sheet is full.

| line | $\ce{N2}$ | CO |
| --- | ---: | ---: |
| 1 | 3.3324 | 3.3326 |
| 2 | 150.42 | 150.42 |
| 3 | 52.0758 | 107.7867 |
| 4 | 41.18 | 47.23 |
| 5 | 11.2441 | 10.3417 |
| 6 | 0.001 | 0.003 |
| 7 | 191.60 | 197.65 |

The tables have 191.61 and 197.66 J/(mol K) [@cox1989]. The difference of 6.05 is almost all $R\ln 2 = 5.76$: half a turn changes $\ce{N2}$ into the same picture, and CO shows its other end. The other 0.29 comes from the constant $B$.

One percent more mass gives 0.12 J/(mol K). One percent more length gives 0.17. One percent more wave takes 0.0001. So the wave, on which the program worked longest, matters least here. This will turn round in the next lab.

## Change one thing {#sec:ens-lab-change}

Repeat the seven lines at 1000 K. The two handy numbers change: 207.22 becomes 695.03 cm⁻¹, and 108.86 becomes $108.86 + \tfrac52R\ln(1000/298.15) = 134.01$. Which of the three parts grows by the largest factor?
