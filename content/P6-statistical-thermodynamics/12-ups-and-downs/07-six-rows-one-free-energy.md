---
title: Six rows, one free energy
---

You have the table of the pulls. Now find the free energy from each row by itself. All the work is with numbers.

::: lab lab:ups-six-rows (Six rows, one free energy) {kind=data data=P6/rna-pulls-2005}

You need a pencil and a calculator. The numbers were *measured* on a single hairpin of RNA between two beads [@collin2005]. All energies are in $kT$ at 298 K. For closing, the table gives the work that the machine gets back. The work *on* the thread is then the same number with a minus.

| Row | Direction | Force grows by | Pulls | Mean work | Spread |
| --: | --------- | -------------: | ----: | --------: | -----: |
| 1 | opening | 1.5 pN/s | 130 | 110.9 | 2.35 |
| 2 | opening | 7.5 pN/s | 380 | 113.8 | 2.63 |
| 3 | opening | 20 pN/s | 700 | 115.7 | 3.2 |
| 4 | closing | 1.5 pN/s | 130 | 108.7 | 2.21 |
| 5 | closing | 7.5 pN/s | 380 | 106.6 | 2.84 |
| 6 | closing | 20 pN/s | 700 | 104.1 | 3.5 |

1. *Look first.* Draw a line from 100 to 120 $kT$ for each row. Mark the mean and one spread to each side. Where would you put $\Delta A$ by eye?
2. *Opening.* Take the work as a bell and compute $\Delta A = \langle w\rangle - \sigma^2/(2kT)$ for rows 1 to 3.
3. *Closing.* Put the minus in the right place. Show that now $\Delta A$ is the mean *plus* $\sigma^2/(2kT)$. Compute rows 4 to 6.
4. *How sure?* A mean strays by $\sigma/\sqrt n$, and a variance by the part $\sqrt{2/n}$ of itself. Find the error of your number for row 3.
5. *The easy way.* Take the mean of opening and closing for each speed, without the spreads. When may one do this?
6. *Rare pulls.* For a bell, which share of the pulls of row 2 lies below 110.3? And of row 3?

:::

Finish your own work before you read on.

## What a program found {#sec:ups-data-found}

No person has tried this lab. A program did the steps.

**The bells.**

| Row | Mean work | $\sigma^2/(2kT)$ | $\Delta A$ from the bell | From the mean of the factors |
| --: | --------: | ---------------: | ----------------: | ---------------------------: |
| 1 | 110.9 | 2.8 | 108.1 | 107.4 ± 0.7 |
| 2 | 113.8 | 3.5 | 110.3 | 109.7 ± 0.7 |
| 3 | 115.7 | 5.1 | 110.6 | 110.2 ± 0.7 |
| 4 | 108.7 | 2.4 | 111.1 | 110.9 ± 0.2 |
| 5 | 106.6 | 4.0 | 110.6 | 110.9 ± 0.5 |
| 6 | 104.1 | 6.1 | 110.2 | 108.6 ± 0.2 |

Table: All numbers in $kT$. The last column was computed by the authors from the single pulls.

::: figure fig:ups-six {fig=p6-12-six-rows width=1}
The six rows [@collin2005]. Filled points: the measured means, with one spread to each side. Diamonds: the free energy that the bell gives for each row. The line is the best value of the authors, 110.3 $kT$.
:::

The means run over 11.6 $kT$. The four numbers of the two faster speeds lie within 0.4 $kT$ of each other. Their mean is 110.4, and the authors have 110.3 ± 0.5.

**The slow rows.** Look at rows 1 and 4. They waste least, and they fit worst: 108.1 and 111.1. Should the slowest pull not be the best? The authors warn us. At this speed the machine drifts, and its own wander goes into the spread. The spread is too large for such a small waste. A drift is a wobble too, and it does not come from the molecule.

**How sure?** For row 3 the mean strays by $3.2/\sqrt{700} = 0.12$, and the half variance of 5.1 by $5.1\times\sqrt{2/700} = 0.27$. Together this is 0.3 $kT$. So 110.6 and 110.3 agree.

**The easy way.** The means of opening and closing are 109.8, 110.2 and 109.9. That is good, because the two spreads are nearly the same. The half variances then go out. Try it with the larger thread of the same paper: 191.3 and 145.9 give 168.6, and the best value is 154.1.

**Rare pulls.** Row 2: $(113.8 - 110.3)/2.63 = 1.33$ spreads, and 9 % of a bell lie below. Row 3: 1.69 spreads and 5 %. So among 700 fast pulls some 32 were cheaper than the second law would allow, if you read it in the wrong way.

::: check chk:ups-two-speeds
Somebody finds these numbers for a new thread, in $kT$. Fast opening: mean 64, spread 4. Slow opening: mean 58, spread 2. The numbers are invented. *(a)* Do the two agree on $\Delta A$, if the work is a bell? *(b)* The spread at a third speed is 3. Which mean do you expect? *(c)* At a fourth speed he finds the mean 57 and the spread 0.5. What do you suspect?
:::
