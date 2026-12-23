---
title: Two constants from five curves
---

**A lab on paper.** You need the table below, a pencil and a ruler, or a spreadsheet. The records were computed for this book by a program, with an error of about one percent added from a fixed list. Nothing here was measured.

## The question

A mixture $\ce{A + B <=> C}$ stands at rest. Somebody gives it a small push and records how the signal comes to its new rest. This was done with five mixtures. Can you find both rate constants from the five records? And is it true that the mechanism is $\ce{A + B <=> C}$?

::: lab lab:jum-water (Two constants from five records) {kind=activity materials=none}

The distance from the new rest, in percent of the push:

| Mixture | 2 µs | 4 µs | 8 µs | 12 µs | 16 µs | 24 µs |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 95 | 88 | 79 | 71 | 61 | 49 |
| 2 | 91 | 86 | 73 | 61 | 53 | 39 |
| 3 | 89 | 80 | 61 | 49 | 39 | 23 |
| 4 | 81 | 68 | 45 | 30 | 21 | 9 |
| 5 | 71 | 48 | 24 | 12 | 5 | 1 |

And the amounts at the new rest, in µmol/L:

| Mixture | [A] | [B] | [C] |
| --- | --- | --- | --- |
| 1 | 2.0 | 3.0 | 0.60 |
| 2 | 4.0 | 6.0 | 2.4 |
| 3 | 8.0 | 12 | 9.6 |
| 4 | 16 | 24 | 38.4 |
| 5 | 30 | 50 | 150 |

::: figure fig:jum-data-lab-water {fig=p4-13-data-lab-water width=1}
The five records, on a linear axis. Computed for this book, with noise. Mixture 1 is the slowest one.
:::

**Your work.**

1. **Five times.** Draw the natural logarithm of the percent against the time. Lay a straight line through each record, from $\ln 100$ at time zero, and read $\tau$. Leave out what is lower than 8 percent, and say why.
2. **One line.** Compute $1/\tau$ and draw it against $[\mathrm{A}] + [\mathrm{B}]$. Read the slope and the start.
3. **The equilibrium constant, two times.** Once from $k_1/k_{-1}$, and once from the amounts at rest, $[\mathrm{C}]/([\mathrm{A}][\mathrm{B}])$. Do they agree?
4. **A quick way.** Take only the point at 8 µs of each record. How far do you get?

:::

**One question more, on water.** A record of pure water at 25 °C gives $\tau$ = 36 µs. There is only one mixture, so there is no line. Why can you get a rate constant all the same? Get it.

## Compare

Do your own work first. These are our readings.

| Mixture | $[\mathrm{A}] + [\mathrm{B}]$, µmol/L | $\tau$, µs | $1/\tau$, 1/s | $\tau$ from 8 µs only |
| --- | --- | --- | --- | --- |
| 1 | 5 | 33.5 | 29,900 | 33.9 |
| 2 | 10 | 25.2 | 39,700 | 25.4 |
| 3 | 20 | 16.6 | 60,200 | 16.2 |
| 4 | 40 | 10.0 | 100,000 | 10.0 |
| 5 | 80 | 5.6 | 179,000 | 5.6 |

- **Why leave out the small ones?** An error of one percent of the push does not hurt at 80. At 5 it is a fifth of the value, and the logarithm makes a large step of it (@law:hon-weight-of-a-log).
- **The line** has the slope $2.0 \times 10^{9}$ L/(mol s) and starts at 20,000 per second. The program had put in just these two.
- **The equilibrium constant** is $2.0 \times 10^{9}/(2.0 \times 10^{4})$ = 100,000 L/mol from the times. From the amounts it is $0.60 \times 10^{-6}/(2.0 \times 10^{-6} \times 3.0 \times 10^{-6})$ = 100,000 L/mol, and the same in all five mixtures.
- **The quick way** is good here. It needs a sum that you know, the size of the whole push. If this is wrong by ten percent, each $\tau$ is wrong too, and a line through many points would show it.
- **The question on water.** Water is its own mixture, and its $k_{-1}$ is so small that the line goes through zero. One point and zero make a line: $1/(36 \times 10^{-6} \times 2.0 \times 10^{-7}) = \qty{1.4e11}{L/(mol.s)}$ (@ex:jum-water).

**What the data rule out.** A single substance that changes into another one and back, so that nothing has to meet. Its time would be the same in all five mixtures, and here it goes from 34 to 6 µs.

**What they cannot tell.** They do not tell whether C is one substance. If C comes in two forms that change into each other faster than anything here, the line looks just the same. And the amounts at rest say nothing about time: a mixture with both constants a hundred times as small has the same table of amounts.
