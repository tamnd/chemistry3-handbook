---
title: Has it settled?
---

**A lab with stored data.** You need a table program or a calculator, and squared paper. It takes about an hour.

## The question

You need the smallest set that is good enough. Good enough for what?

::: lab lab:bas-has-it-settled (Nine sets for one molecule) {kind=data data=set-trials}

The table has five results for one water molecule by HF in nine sets. The energy was computed at the shape of @sec:bas-ladder-energy and stands there too. The other four numbers belong to the bottom of the valley of each set: the length of the bond, the angle, the dipole moment and the wavenumber of the bend.

| Set | Functions | Energy, $E_\mathrm{h}$ | O-H, pm | Angle, degrees | Dipole moment, D | Bend, cm⁻¹ |
| --- | --- | --- | --- | --- | --- | --- |
| STO-3G | 7 | −74.96303 | 98.94 | 100.03 | 1.709 | 2170 |
| 3-21G | 13 | −75.58541 | 96.67 | 107.68 | 2.387 | 1799 |
| 6-31G | 13 | −75.98397 | 94.96 | 111.55 | 2.501 | 1737 |
| 6-31G\* | 18 | −76.00911 | 94.76 | 105.58 | 2.191 | 1826 |
| cc-pVDZ | 24 | −76.02677 | 94.63 | 104.61 | 2.044 | 1776 |
| aug-cc-pVDZ | 41 | −76.04139 | 94.36 | 105.93 | 1.965 | 1744 |
| def2-TZVP | 43 | −76.05900 | 94.21 | 106.51 | 2.111 | 1735 |
| cc-pVTZ | 58 | −76.05713 | 94.06 | 106.00 | 1.988 | 1753 |
| aug-cc-pVTZ | 92 | −76.06057 | 94.10 | 106.31 | 1.939 | 1745 |

Table: Water by HF in nine sets. Computed here.

**Your work.**

1. **Guess.** Order the five numbers: which one settles first, which one last?
2. **Take the last line as the end.** Compute for each number and each set the distance from it. For the energy use kJ/mol.
3. **Draw.** Put the number of functions across, on a scale with equal steps for equal factors. Draw the five distances in five small graphs under each other.
4. **Choose.** Find the smallest set for each of three tasks: a bond length to 0.5 pm, a dipole moment to 0.05 D, a wavenumber to 20 cm⁻¹.
5. **Look for luck.** Is there a small set that meets one task and fails with the next larger set? Would you trust it?
6. Write one sentence for a report: name the task, the set, and how far the next step moved the number.

:::

## Compare

Do your own work first.

**The order.** The length settles first: it is within 1 pm of the last line from 6-31G on. The angle follows. It is 5.2 degrees too large in 6-31G and within 2 degrees after it. The bend comes to rest at aug-cc-pVDZ, and the dipole moment last. The energy has not settled at all: from cc-pVTZ to the last line it still falls by 9.0 kJ/mol.

**The three tasks.**

| Task | Smallest set | Distance from the last line |
| --- | --- | --- |
| bond length to 0.5 pm | aug-cc-pVDZ | 0.26 pm |
| dipole moment to 0.05 D | aug-cc-pVDZ | 0.03 D |
| wavenumber to 20 cm⁻¹ | 6-31G, by luck | 8 cm⁻¹ |

cc-pVDZ misses the first task by a hair, with 0.53 pm. In the second task look at def2-TZVP. It has more functions than aug-cc-pVDZ and misses by far, with 0.17 D.

**The luck.** In the third task 6-31G is only 8 cm⁻¹ off. The next set, 6-31G\*, is larger and 81 cm⁻¹ off. A number that has settled does not jump away again. So do not trust 6-31G here. Take aug-cc-pVDZ, which is 1 cm⁻¹ off, and see that the next three sets stay within 10 cm⁻¹.

**The sentence.** One that works: "The bend of water by HF was computed in aug-cc-pVDZ, and in aug-cc-pVTZ it moved by 1 cm⁻¹."

**What the table cannot tell.** All numbers are HF numbers. The last line is the end of this table and not the measured molecule. And another molecule can need another set: a table for water says little about an ion.
