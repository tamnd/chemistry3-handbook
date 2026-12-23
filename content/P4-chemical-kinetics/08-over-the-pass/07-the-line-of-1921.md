---
title: The line of 1921
---

**A lab on paper.** You need the table below and a calculator, or a spreadsheet. A program typed the numbers from pictures of the printed pages. A second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

In Chapter 5 these five constants gave a slope and a factor (@lab:war-five-temperatures). Now the same table must tell about a pass. The line gives an enthalpy, an entropy and a Gibbs energy. How sure is each of the three? And why is the sum of two bad numbers so good?

::: lab lab:pas-eyring-1921 (Two bad numbers and a good one) {kind=data data=daniels-johnston-1921}

Do not make this substance. It is a strong oxidizer, and the brown gas that comes out of it damages the lungs. All the work here is with numbers.

Daniels and Johnston measured how fast the gas $\ce{N2O5}$ falls apart [@daniels1921]. These are the averages of their runs. The last column is the standard error from the two or three runs at each temperature, so it is itself not well known.

| $T$, °C | $T$, K | $k$, 1/s | error, 1/s |
| --- | --- | --- | --- |
| 25 | 298.15 | $3.383 \times 10^{-5}$ | $0.10 \times 10^{-5}$ |
| 35 | 308.15 | $1.347 \times 10^{-4}$ | $0.06 \times 10^{-4}$ |
| 45 | 318.15 | $4.983 \times 10^{-4}$ | $0.09 \times 10^{-4}$ |
| 55 | 328.15 | $1.500 \times 10^{-3}$ | $0.01 \times 10^{-3}$ |
| 65 | 338.15 | $4.867 \times 10^{-3}$ | $0.03 \times 10^{-3}$ |

**Your work.**

1. **Guess first.** Write down which of the three you will know best: $\Delta H^\ddagger$, $T\Delta S^\ddagger$ or $\Delta G^\ddagger$ at 25 °C.
2. **The line.** Compute $x = 1/T$ and $y = \ln(k/T)$ for the five points. Find the best straight line, and from it $\Delta H^\ddagger$ and $\Delta S^\ddagger$ (@eq:pas-line).
3. **The errors.** Find the errors of both with the formulas below. Then compute $\Delta G^\ddagger$ at 25 °C, and its error in *two* ways: first as if the errors of the two parts were free of each other, and then with the band of the line.
4. **Leave one out.** Leave out the point at 25 °C and draw the line through the other four. Put the point back and leave out the next one. In this way you get five pairs of $\Delta H^\ddagger$ and $\Delta S^\ddagger$. Plot them against each other. What do you see, and what is the slope?
5. **A test.** The authors also have one run at 0 °C: $k = \qty{7.867e-7}{1/s}$, with solid $\ce{N2O5}$ in the vessel. They trust it less. Predict this constant from your line, with a band. Does it fit?

:::

## The formulas that you need {#sec:pas-lab-formulas}

They are those of Chapter 5, written for $\ln(k/T)$.

For $n$ points with the means $\bar{x}$ and $\bar{y}$, let $S = \sum(x_i - \bar{x})^2$. The best line $y = a + bx$ has
$$ b = \frac{\sum(x_i - \bar{x})(y_i - \bar{y})}{S}, \qquad a = \bar{y} - b\,\bar{x}, \qquad s^2 = \frac{1}{n - 2}\sum(y_i - a - bx_i)^2. $$
The standard error of the slope, and of the height of the line at any place $x$, are
$$ s_b = \frac{s}{\sqrt{S}}, \qquad s_y(x) = s\,\sqrt{\frac{1}{n} + \frac{(x - \bar{x})^2}{S}}. $$ {#eq:pas-band}
The error of $\Delta H^\ddagger$ is $R\,s_b$. The error of $\Delta S^\ddagger$ is $R\,s_y(0)$. The error of $\Delta G^\ddagger$ at a temperature is $RT\,s_y(1/T)$.

::: figure fig:pas-data-lab-eyring {fig=p4-08-data-lab-eyring width=1}
A sheet for your points. The axis goes from 25 to 65 °C. The value for 45 °C is drawn. Put in the other four.
:::

## Compare

Do your own work first. These are our numbers.

- **The line:** $\bar{x} = 0.0031494$ per kelvin, $b = -12{,}142$ K, $a = 24.750$. So $\Delta H^\ddagger = 101.0$ kJ/mol and $\Delta S^\ddagger = 8.3145 \times (24.750 - 23.760) = 8.2$ J/(K mol).
- **The errors:** $s = 0.040$, so the points jump by 4 percent around the line. $S = 9.84 \times 10^{-8}$, and $s_b = 126$ K. This makes ± 1.05 kJ/mol for the enthalpy and ± 3.3 J/(K mol) for the entropy.
- **The sum:** $\Delta G^\ddagger = \qty{98.50}{kJ/mol}$ at 25 °C. If the two errors were free, its error would be $\sqrt{1.05^2 + 0.99^2} = 1.4$ kJ/mol. The band says ± 0.08.
- **Leave one out:**

| left out | $\Delta H^\ddagger$, kJ/mol | $\Delta S^\ddagger$, J/(K mol) | $\Delta G^\ddagger$ at 25 °C |
| --- | --- | --- | --- |
| 25 °C | 100.1 | 5.7 | 98.42 |
| 35 °C | 101.1 | 8.5 | 98.51 |
| 45 °C | 100.9 | 8.0 | 98.52 |
| 55 °C | 101.5 | 10.1 | 98.50 |
| 65 °C | 100.7 | 7.3 | 98.49 |

The five pairs lie on a line with the slope 316 K. The mean of $1/x$ says 317.5 K. So each kJ/mol that one line adds to the enthalpy is taken back by the entropy, and the sum stays.

- **The test:** the line gives $7.6 \times 10^{-7}$ per second at 0 °C, with a standard error of 7 percent. The run gave $7.9 \times 10^{-7}$. It fits.

Is this now the true error? With five points and a line, only three pieces of information are left for the scatter. If you want a band that catches the truth in 95 of 100 cases, take 3.18 times the standard error (the number of the $t$ table for three). Then the entropy is $8 \pm 10$ J/(K mol). You cannot say from this table that the pass is loose. You can say that it is not far from normal: more than −5 and less than +20.

::: pitfall pit:pas-too-many-digits (Do not round the parts before you add them)
Round $\Delta H^\ddagger$ to 101 and $\Delta S^\ddagger$ to 10, as their errors allow. Then $\Delta G^\ddagger = 101 - 2.98 = 98.0$. You have lost half a kJ/mol, and the constant is wrong by 20 percent. When two numbers are tied, give both with more digits than each one deserves, or give $\Delta G^\ddagger$ at the mean temperature beside them.
:::

**What the data rule out.** A height of 97 or 100 kJ/mol at 25 °C. Also a tight pass, −30 J/(K mol) or below.

**What they cannot tell.** The sign of the entropy, if you ask for 95 percent. And they do not tell whether one molecule goes over one pass. A line of Eyring can be drawn for every reaction, also for one with four steps. The heights then belong to no pass at all. For this gas we know that there is more than one step (@mech:fas-n2o5 in P2).
