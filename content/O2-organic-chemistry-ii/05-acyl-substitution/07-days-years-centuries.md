---
title: Days, years, centuries
---

**A lab on paper.** You need a pencil, a ruler, a calculator, and paper with a line of powers of ten, which you draw yourself. The numbers were typed twice from the tables of 1978, and the two copies were compared. No person has done this lab yet.

## The question

You have two reasons why one acyl compound waits longer than another one: how much room the partner finds, and how poor the carbon atom is. Can you see both of them in a column of old numbers? And would you notice if one of the numbers was wrong?

::: lab lab:acy-centuries (Find the reason, and find the error) {kind=data data=acyl-half-lives}

All the work here is with numbers. Do not prepare any of these mixtures.

*Table 1. Esters in water of 25 °C and pH 7* [@mabey1978, p. 411]. $k_\mathrm{h}$ is in units of \qty{e-9}{1/s}.

| Ester | Acid part | Alcohol part | $k_\mathrm{h}$ |
| ------------------ | ------------ | ------------ | ---: |
| ethyl acetate | acetic | ethyl | 11 |
| propan-2-yl acetate | acetic | propan-2-yl | 2.6 |
| *tert*-butyl acetate | acetic | *tert*-butyl | 0.16 |
| benzyl acetate | acetic | benzyl | 20 |
| phenyl acetate | acetic | phenyl | 210 |
| ethyl propanoate | propanoic | ethyl | 8.8 |
| ethyl butanoate | butanoic | ethyl | 3.8 |
| ethyl 2-methylpropanoate | 2-methylpropanoic | ethyl | 2.3 |
| methyl chloroacetate | chloroacetic | methyl | 14,000 |
| methyl dichloroacetate | dichloroacetic | methyl | 300,000 |

*Table 2. Amides* [@mabey1978, p. 413]. $k_\mathrm{A}$ and $k_\mathrm{B}$ are in units of \qty{e-6}{L/(mol.s)}, $k_\mathrm{h}$ is in \qty{e-12}{1/s}. There is no part for water.

| Amide | $k_\mathrm{A}$ | $k_\mathrm{B}$ | $k_\mathrm{h}$, printed |
| ------------------ | ---: | ---: | ---: |
| acetamide | 8.36 | 47.1 | 5.55 |
| 2-methylpropanamide | 4.63 | 24.0 | 2.86 |
| pentanamide | 5.43 | 74.1 | 1.96 |
| cyclopentanecarboxamide | 23.4 | 16.7 | 4.01 |
| N-methylacetamide | 0.32 | 5.46 | 0.576 |
| N-ethylacetamide | 0.0936 | 3.10 | 0.310 |

**Your work.**

1. **Before you compute.** Which ester in Table 1 will be the last one to be half gone? Which the first? Write down both, and a reason.
2. **The line.** Compute each half-life. Draw a line from ten minutes to 1,000 years with equal steps for equal factors, and put the ten esters on it.
3. **Room.** Look at the acetates of ethyl, propan-2-yl and *tert*-butyl. At each step one more $\ce{CH3}$ stands at the carbon atom beside the oxygen atom. By which factor does the half-life grow each time? Do the same with the acid part: acetic, propanoic, 2-methylpropanoic.
4. **Pull.** The three acids have p$K_\mathrm{a}$ 4.76 (acetic), 2.87 (chloroacetic) and 1.35 (dichloroacetic). Plot $\log k_\mathrm{h}$ against p$K_\mathrm{a}$. How many powers of ten do you get for each unit?
5. **Which reason for the ring?** Phenyl acetate is 19 times faster than ethyl acetate, and benzyl acetate only twice. Both have a benzene ring. What is different?
6. **The error.** For each amide compute $k_\mathrm{A} \times 10^{-7} + k_\mathrm{B} \times 10^{-7}$, and compare it with the printed $k_\mathrm{h}$. One row does not agree. How large is the factor? Which single digit would repair it?

**What you should see.** In step 6 five rows agree within the last digits. Do not correct the sixth in the table. Write your idea beside it, and what you would look up to test it.
:::

::: figure fig:acy-lab-table {fig=o2-05-lab-table-of-1978 width=1}
The ten esters on their line, for comparison with yours. Look only after step 2. Esters with more room are on the left, and the *tert*-butyl ester stands by itself on the right.
:::

::: figure fig:acy-lab-pull {fig=o2-05-lab-pull-of-chlorine width=1}
The strength of the acid against the rate of its ester. The first point is the ethyl ester and the two others are methyl esters, so the line is a rule of thumb. Look only after step 4.
:::

## If your points do not fit

If the half-lives are off by a factor of 2.3, you have used $\log$ in the place of $\ln$. If they are off by 365, you have mixed days and years. If step 6 gives a million times too much, look at the units above the table: the constants are millionths, and at pH 7 both ions have the concentration $10^{-7}$ mol/L.

## What you found

The answers to steps 3 to 6 are in the solutions, at the end. A last thought on step 6. The error in the row has been in print since 1978, in a table that many people have used. It was not hidden. One only had to add two numbers.
