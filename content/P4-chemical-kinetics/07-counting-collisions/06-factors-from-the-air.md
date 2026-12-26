---
title: Factors from the air
---

**A lab on paper.** All numbers here are printed. You need a calculator or a small program, and an hour.

## The question

How much more do these gases have to know than balls? You get the measured laws of seven pairs of gases of the air. You compute the meetings, find the seven steric factors, and then ask which differences between them are real.

Write this down first: I expect the *smallest* factor for the pair ______, because ______.

::: lab lab:hit-factors-from-the-air (Factors from the air) {kind=data data=air-factors-2004}

**Where the numbers come from.** A group of the IUPAC compares all measurements of such reactions and prints one recommended law for each [@atkinson2004]. The law is $k = A\,\mathrm{e}^{-B/T}$, with $B = E_\mathrm{a}/R$ in kelvin. The group also says how sure it is. The number $\Delta\log k$ is the uncertainty of $\log_{10}k$ at 298 K, and $\Delta B$ is the one of $B$.

| Pair | $A$ | $B$, K | Range, K | $\Delta\log k$ | $\Delta B$, K |
| --- | --- | --- | --- | --- | --- |
| $\ce{O + O3}$ | $8.0 \times 10^{-12}$ | 2060 | 200 to 400 | 0.08 | 200 |
| $\ce{O + H2O2}$ | $1.4 \times 10^{-12}$ | 2000 | 280 to 390 | 0.3 | 1000 |
| $\ce{HO + H2}$ | $7.7 \times 10^{-12}$ | 2100 | 200 to 450 | 0.1 | 200 |
| $\ce{HO + NH3}$ | $3.5 \times 10^{-12}$ | 925 | 230 to 450 | 0.1 | 200 |
| $\ce{HO + O3}$ | $1.7 \times 10^{-12}$ | 940 | 220 to 450 | 0.15 | 300 |
| $\ce{NO + O3}$ | $1.4 \times 10^{-12}$ | 1310 | 195 to 308 | 0.08 | 200 |
| $\ce{NO2 + O3}$ | $1.4 \times 10^{-13}$ | 2470 | 230 to 360 | 0.06 | 150 |

All $A$ are in $\mathrm{cm^3}$ per molecule and second.

:::

## The analysis

1. **All meetings.** Compute $m_\mathrm{r}$, $\bar v_\mathrm{r}$ at 298 K and $\sigma\bar v_\mathrm{r}$ for each pair, with $\sigma = 0.35\ \mathrm{nm}^2$ for all. Take care with the units: 0.35 nm² are $3.5 \times 10^{-15}\ \mathrm{cm}^2$, and the speed must be in cm/s.
2. **The factor.** Compute $P = A/(\sqrt{\mathrm{e}}\,\sigma\bar v_\mathrm{r})$.
3. **Its uncertainty.** $A$ is not measured. It comes from $k$ at 298 K and from the slope, $\ln A = \ln k + B/T$. So the uncertainty of $\ln A$ is
$$ u_{\ln A} = \sqrt{(\qty{2.303}{}\,\Delta\log k)^2 + (\Delta B/298\ \mathrm{K})^2}. $$ {#eq:hit-air-uncertainty}
Compute $\mathrm{e}^{u}$, the factor by which $A$ can be too large or too small.
4. **Change the choice.** Double the cross section. Which of your sentences stay true?

::: figure fig:hit-lab {fig=p4-07-data-lab-air width=1}
The seven measured factors $A$ with their uncertainties, against the line $\sqrt{\mathrm{e}}\,\sigma\bar v_\mathrm{r}$ of the balls. The way down from the line to a point is the steric factor. One bar is far longer than the others.
:::

## Compare

Here are our numbers. Look at them after yours.

| Pair | $\bar v_\mathrm{r}$, m/s | $\sigma\bar v_\mathrm{r}$, $10^{-10}\ \mathrm{cm^3/s}$ | Share at 298 K | $P$ | $A$ is sure to a factor of |
| --- | --- | --- | --- | --- | --- |
| $\ce{O + O3}$ | 725 | 2.5 | 0.0016 | 0.019 | 2.0 |
| $\ce{O + H2O2}$ | 762 | 2.7 | 0.0020 | 0.003 | 31 |
| $\ce{HO + H2}$ | 1870 | 6.5 | 0.0014 | 0.007 | 2.0 |
| $\ce{HO + NH3}$ | 861 | 3.0 | 0.074 | 0.007 | 2.0 |
| $\ce{HO + O3}$ | 709 | 2.5 | 0.070 | 0.004 | 2.9 |
| $\ce{NO + O3}$ | 585 | 2.0 | 0.020 | 0.004 | 2.0 |
| $\ce{NO2 + O3}$ | 518 | 1.8 | 0.0004 | 0.0005 | 1.7 |

**What the data rule out.** All seven factors are below 1 by more than their uncertainties, and doubling the cross section makes them smaller still. So no pair of this table behaves like two balls. And $\ce{NO2 + O3}$ stands apart: its factor is 40 times smaller than the one of $\ce{O + O3}$, a free atom with the same partner. No choice of sizes explains 40, because the areas of small molecules differ by less than a factor of three.

**What they cannot tell.** The pairs $\ce{HO + H2}$ and $\ce{HO + NH3}$ have the same $P$ within their uncertainties, and so do $\ce{HO + O3}$ and $\ce{NO + O3}$. Do not make a story out of 0.0042 against 0.0041. For $\ce{O + H2O2}$ the factor is known only between $10^{-4}$ and $10^{-1}$. The reason is its slope, which is uncertain by a half. And the table does not say *why* a factor is small. It is tempting to say "$\ce{NO2}$ has three atoms, and an O atom has no wrong side". This fits. But with seven pairs and as many stories, something always fits.

One more thing to see: which pair did you expect at the bottom? Many people choose the one with the light hydrogen, because it is so different from the others. But the light mass is in $\bar v_\mathrm{r}$ already. It makes the meetings more frequent and does not touch $P$.
