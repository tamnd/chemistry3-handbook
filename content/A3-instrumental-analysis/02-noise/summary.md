---
title: Summary
---

Why does the last digit tremble? Because light, current and warmth come in grains, and because lamps and rooms change their minds. @fig:noi-summary asks the one question that counts: does it shrink when I read again?

::: figure fig:noi-summary {fig=a3-02-summary-shrinks-or-grows width=1}
Four kinds of trembling, and what a mean of many readings does to each of them. A drawing.
:::

- *A count trembles by its root.* 100 photons tremble by 10 percent, 10,000 by 1 percent. No detector can do better (@law:noi-count).
- *Noise* is what changes between repeats although nothing has changed in the sample. *Shot noise* is the noise of the counting itself (@def:noi-noise).
- *The signal-to-noise ratio* is the signal divided by the standard deviation of the noise (@def:noi-signal-to-noise).
- *The dark current* can be subtracted, and its trembling cannot (@sec:noi-dark).
- *A warm wire* makes noise too. It depends on warmth and resistance, and not on the material (@sec:noi-warm-wire).
- *Three records can have the same scatter* and be fur, waves and a walk. Look at them in the order of time (@sec:noi-three-records).
- *The mean of $n$ readings* scatters by $s/\sqrt{n}$, if the readings know nothing of each other. One more digit costs a hundred times the time (@law:noi-mean, @sec:noi-price).
- *Drift* does not shrink with repeats. It grows with them, so there is a best number of readings (@def:noi-drift, @sec:noi-when-to-stop).
- *A blank before and a blank after* catch a steady drift. A second beam catches the lamp (@sec:noi-between, @sec:noi-two-beams).
- *Smoothing brings no new light.* It pays for the calm line with the height of narrow peaks (@sec:noi-smooth, @sec:noi-no-new-light).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $s = \sqrt{N}$ | @eq:noi-count | the events know nothing of each other, and their mean rate is steady |
| $s_I = \sqrt{2qI\,\Delta f}$ | @eq:noi-shot | the electrons of the current come one by one |
| $s_V = \sqrt{4k_\mathrm{B}TR\,\Delta f}$ | @eq:noi-warm | a resistor with one temperature |
| $s_\mathrm{mean} = s/\sqrt{n}$ | @eq:noi-mean | the readings know nothing of each other |
| $n = (r_\mathrm{goal}/r)^2$ | @eq:noi-scans | as above, and no drift between the scans |
| $n_\mathrm{best} = (2s^2/d^2)^{1/3}$ | @eq:noi-best-n | one blank at the start, and a steady drift |
| $y_\mathrm{sample} - (y_\mathrm{B1} + y_\mathrm{B2})/2$ | @eq:noi-between | the drift is steady between the two blanks |

## What goes wrong, and what helps

| You read or do | The trap | What helps |
| --- | --- | --- |
| "The scatter is small, so the instrument is steady." | ten quick readings hide a drift | plot the readings of an hour |
| "I took the mean of a thousand." | the drift had time to walk | go back to the blank after $n_\mathrm{best}$ |
| "The line is smooth, so I trust it." | the window ate the peak | look at the raw record |
| "Longer is better." | half a wave of the mains is left over | take whole waves, such as 100 ms |
| "I subtracted the dark reading." | the dark still trembles | cool the detector, or get more light |
| "A hundred readings on one day." | the day is the same for all | take more days |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | a count of photons, ions or electrons | @eq:noi-count |
| $s$ | standard deviation of single readings, in the unit of the reading | @def:noi-noise |
| $S/N$ | signal-to-noise ratio, no unit; here $N$ is *not* a count | @def:noi-signal-to-noise |
| $\Delta f$ | width of the band that is let pass, Hz | @eq:noi-shot |
| $q$, $k_\mathrm{B}$ | charge of an electron, $1.602\times 10^{-19}$ C; constant of Boltzmann, $1.381\times 10^{-23}$ J/K | @eq:noi-shot, @eq:noi-warm |
| $n$ | number of readings or scans | @eq:noi-mean |
| $d$ | drift from one reading to the next | @eq:noi-error-of-mean |
| $y_\mathrm{B}$ | reading of the blank | @eq:noi-between |

## Six questions for tomorrow

Close the book and answer them a day from now. The section in brackets has the answer.

1. Two equal roofs, one minute, and two different numbers of drops. Who counted badly? (@sec:noi-two-roofs)
2. How many photons do you need to know a light to 1 percent? (@sec:noi-root)
3. You subtracted the dark current. What is still there? (@sec:noi-dark)
4. From $S/N = 3$ to 30: how many times as long do you measure? (@sec:noi-scans)
5. Why can a hundred readings be worse than one? (@sec:noi-when-to-stop)
6. What does a smooth line hide? (@sec:noi-smooth)
