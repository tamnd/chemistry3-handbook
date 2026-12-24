---
title: Two tables on one axis
---

**A lab on paper.** This chapter has no home lab, because the waves need an instrument. A large cell or a large capacitor can also drive a dangerous current (@sec:lay-good-for). But the readings of both are open, and a pencil is enough for them.

## The question {#sec:imp-the-lab-question}

You get two lists of three columns. How much can you say about the two boxes, and how sure are you of each sentence?

::: lab lab:imp-two-spectra (Two tables on one axis) {kind=data data=cell-spectrum,capacitor-spectrum materials=none}

The left half is the cell and the right half is the capacitor [@moertelmaier2025; @danzer2024]. The frequencies $\nu$ are in hertz, and $Z'$ and $-Z''$ in thousandths of an ohm. The files hold 44 and 29 rows, and here are some of them.

| $\nu$, cell | $Z'$ | $-Z''$ | $\nu$, capacitor | $Z'$ | $-Z''$ |
| --- | --- | --- | --- | --- | --- |
| 2822 | 13.73 | −1.14 | 99.7 | 0.139 | −0.026 |
| 1587 | 13.94 | −0.04 | 51.8 | 0.141 | −0.007 |
| 1190 | 14.14 | 0.37 | 37.3 | 0.142 | 0.000 |
| 669 | 14.67 | 0.96 | 26.8 | 0.144 | 0.006 |
| 376 | 15.31 | 1.29 | 19.3 | 0.147 | 0.011 |
| 212 | 16.01 | 1.39 | 10.0 | 0.153 | 0.022 |
| 119 | 16.66 | 1.31 | 5.18 | 0.163 | 0.034 |
| 66.9 | 17.20 | 1.10 | 3.73 | 0.170 | 0.042 |
| 28.2 | 17.71 | 0.70 | 1.93 | 0.184 | 0.059 |
| 8.92 | 18.00 | 0.37 | 1.00 | 0.200 | 0.083 |
| 2.82 | 18.15 | 0.30 | 0.518 | 0.209 | 0.129 |
| 0.880 | 18.35 | 0.45 | 0.268 | 0.213 | 0.228 |
| 0.158 | 18.97 | 1.06 | 0.193 | 0.214 | 0.310 |
| 0.050 | 19.83 | 1.96 | 0.100 | 0.216 | 0.588 |

1. **Draw.** Plot the cell on squared paper, with the same scale on both axes. Plot the capacitor in a second picture. Write the frequency beside every third point.
2. **The crossings.** Find for both boxes where the curve crosses the axis, and at which frequency. A straight line between two points will do.
3. **The arc.** How wide is it, and how high? Compare the height with half of the width.
4. **The angles.** Take the last two points of the cell. Then take the capacitor between 19.3 and 3.73 Hz, and between 0.193 and 0.100 Hz. How steep is each piece?
5. **Farads.** Compute $1/(\omega\,|Z''|)$ for the capacitor at 19.3, 5.18, 1.00, 0.268 and 0.100 Hz.
6. **The second reading.** For each result of steps 2 to 5 write one sentence that says what it means. Then write a second sentence that fits the same number just as well.
:::

Do your own work first. Step 6 is the one that counts.

## Compare {#sec:imp-compare}

**The crossings.** The cell crosses at 13.96 mohm, near 1550 Hz. The capacitor crosses at 0.142 mohm, near 37 Hz. That is a hundredth of what the cell has.

::: figure fig:imp-data-two-spectra {fig=p7-11-data-two-spectra width=1}
Both boxes on one axis. Seen with the eyes of the cell, the whole capacitor is a dot at the corner. The small picture makes this corner 20 times as large. Data from [@moertelmaier2025; @danzer2024].
:::

**The arc.** It is 4.2 wide and 1.39 high, so the height is two thirds of what a half circle would have.

**The angles.** The tail of the cell has 46°. The capacitor has 53° in the first piece and 90° in the second.

**Farads.** 723, 900, 1920, 2610 and 2710 F. If you worked with the rounded table, 19.3 Hz gives you 750 F and 1.00 Hz gives 1918 F.

Here are second sentences that we found. Yours may be better.

| Number | First reading | Second reading |
| --- | --- | --- |
| crossing of the cell, 14.0 mohm | liquid, foils and contacts | the place where the wires happen to cancel the fast end of the arc |
| width, 4.2 mohm | one step at one electrode | the sum of several steps at two electrodes, and of a skin |
| height, 1.39 mohm | many layers with many times | three steps with three times |
| tail of the cell, 46° | a walk in the liquid or in the grains | a long pore that fills slowly |
| capacitor at 19 Hz, 723 F | a fifth of the carbon is reached | even less, because the wires hide a part |

The last line needs a word. Above the crossing the capacitor looks like a coil of $4.6\times10^{-8}$ henry. Such a coil still has 0.0056 mohm at 19.3 Hz, with the other sign. Add it to 0.0114, and the layer itself has 0.0170 mohm. That is only 480 F. So the number of @ex:imp-capacitor is right as arithmetic and too large as a statement about the carbon. We found this only when we asked for a second reading.

## Change one thing {#sec:imp-change-one-thing}

- Cover the last six rows of the cell. Which sentences can you still write? Which question can nobody answer any more?
- The files have 54 cells. Take the twelfth and the fifty-second. Which of your numbers differ, and which are the same?
- Multiply the area of the capacitor by 100 in your mind. Where do its points go, and what happens to the frequencies?
