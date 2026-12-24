---
title: A squid in nine waters
---

**A lab on paper.** You need the tables below and a calculator or a spreadsheet. This chapter has no lab with your hands. A voltage over a wall needs two quiet reference electrodes and a meter that lets almost no current pass, and no kitchen has them. And no body is part of a circuit in this book: not yours, and not that of an animal.

## The question

The equation of Goldman was made to fit in sea water. Does it still fit when the water changes? A model that has been fitted once is a guess. A model that survives nine new waters is worth more.

::: lab lab:wal-squid-of-1949 (A squid in nine waters) {kind=data data=P7/squid-1949 materials=none}

Hodgkin and Katz put giant fibres into sea water, then into another water, and measured by how much the voltage changed [@hodgkin1949]. Waters A, B and C have other amounts of potassium. D to G are sea water thinned with a solution of sugar. H and I have more salt.

| water | $\ce{K+}$ | $\ce{Na+}$ | $\ce{Cl-}$ | change at rest, mV | change at the top, mV |
| --- | --- | --- | --- | --- | --- |
| A | 0 | 465 | 587 | −3 | +1 |
| B | 15 | 450 | 587 | +2 | −1 |
| C | 20 | 445 | 587 | +4 | −5 |
| D | 7 | 324 | 384 | 0 | −9 |
| E | 5 | 227 | 270 | −2 | −21 |
| F | 3 | 152 | 180 | −2 | −44 |
| G | 2 | 91 | 108 | −4 | −59 |
| H | 10 | 573 | 658 | −1 | +3 |
| I | 10 | 711 | 796 | +2 | +9 |

The concentrations are in mmol/L. The voltages are inside minus outside; the paper has the other sign. A, B and C are compared with artificial sea water (10 K, 455 Na, 587 Cl), the others with sea water (10 K, 455 Na, 540 Cl). Inside the fibre we take 345 K, 72 Na and 61 Cl. $RT/F$ is 25.35 mV at 21 °C.

**Your work.**

1. Look at the table first. Which column feels the potassium, and which one feels the sodium?
2. Compute the voltage at rest in sea water with the ratios 1 : 0.04 : 0.45, and at the top of the signal with 1 : 20 : 0.45.
3. Do the same for water E, and take the differences. Compare with the two measured changes.
4. Fill a table for all nine waters. Draw the measured change against the computed one, once for the rest and once for the top. Draw the line on which both are equal.
5. Which waters miss the line by more than 6 mV? What do they have in common?
6. For water G, find the ratio $P_{\ce{Na}}/P_{\ce{K}}$ that gives the measured change at the top.
7. Set $P_{\ce{Cl}} = 0$ and compute the change at rest in E again. What do you learn about chloride?

:::

Do your own work first. The rest of the page has our results.

## Compare

*Sea water.* We get −59.9 mV at rest and +38.2 mV at the top.

| water | A | B | C | D | E | F | G | H | I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| rest, computed | −4.8 | +2.1 | +4.0 | −0.9 | −1.6 | −2.5 | −3.1 | −0.1 | −0.2 |
| rest, measured | −3 | +2 | +4 | 0 | −2 | −2 | −4 | −1 | +2 |
| top, computed | +0.5 | −0.3 | −0.5 | −7.7 | −16.0 | −25.5 | −37.9 | +5.2 | +9.9 |
| top, measured | +1 | −1 | −5 | −9 | −21 | −44 | −59 | +3 | +9 |

::: figure fig:wal-data-goldman-of-1949 {fig=p7-08-data-goldman-of-1949 width=1}
Measured against computed changes of the voltage in nine waters. On the line both are equal. Left: at rest. Right: at the top of the signal. The waters F and G fall far below the line. Dots from [@hodgkin1949], computed with its ratios.
:::

**The rest fits well.** The largest miss is about 2 mV. The voltage at rest itself scatters by 4 mV from fibre to fibre. But the changes themselves are only a few millivolts. A model that says "nothing much happens" is easy to satisfy.

**The top tells more.** Its changes are up to 59 mV. Seven waters fit within about 5 mV. The direction is right in all nine. This is strong support for sodium as the ion of the signal: a fibre in water with little sodium has a small signal.

**F and G do not fit.** They have the least sodium, and the measured signal is far smaller than the computed one. In G we need $P_{\ce{Na}}/P_{\ce{K}} = 2.4$ in place of 20, and the authors say 2.5. They explain it in the same way: in these waters the wall does not reach its full ease for sodium. You can also think of a reason. A small signal is a small push, and a small push opens fewer doors. But this is a new assumption, and these data do not test it.

**Chloride matters at rest.** Without it the computed change in E is −18 mV, and −2 were measured. When sea water is thinned, potassium and chloride fall together, and their two effects nearly cancel. The authors found this out by trying.

## How sure can we be?

- The ratios were found with some of these same numbers. A test with other fibres would be a harder one.
- The concentrations inside come from other fibres and other authors. Hodgkin and Katz say that they are "subject to considerable error".
- All changes are differences, so the unknown voltage of the contact drops out. That is why this table is better than one with nine voltages.
- One program typed the scanned table two times, and both copies agree. No person has laid the paper beside our file yet.

## Change one thing

- Keep all ratios and let the sodium inside be 50 or 100 mmol/L in place of 72. Which column moves?
- The table of the fifteen fibres is in the data folder as well. Its rest is 48 ± 4 mV and its height 88 ± 5 mV, mean and scatter. Do fibres with a deep rest have a tall signal? Draw one against the other.
- The folder has a third column of changes, for the lowest point after the signal. Predict it with 1.8 : 0 : 0.45 before you open it.
