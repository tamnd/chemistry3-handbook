# Citation

**Invented.** Nobody measured these samples, and no such stones exist. We chose an age, a start and a small error for each point, and `fetch.py` computes the numbers. Only the half-life of rubidium-87 is real; it is from the *Live Chart of Nuclides* of the International Atomic Energy Agency, <https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html>, read on 2026-12-28. Cite the set as "invented numbers, Chemistry 3.0, data set made-up-samples". Do not use it as evidence about a real stone.

| File | What it is |
| --- | --- |
| `extract/granite.csv` | five minerals of a granite for `lab:wcl-a-line-by-hand`: age 1.40 thousand million years, start 0.7060 |
| `extract/gneiss.csv` | five minerals for a problem: 2.70 thousand million years, start 0.7020, and a biotite that was opened again 1.80 thousand million years ago |
| `extract/mixing.csv` | two melts and four mixtures of them, for a problem. Their line has a slope and no age |
| `extract/digits.csv` | a hundred each of the digits 1, 2, 3 and 4, shuffled by a program with a fixed seed, for `lab:wcl-squares-that-age` |

## Uncertainty

The errors of the points were chosen by us and are up to 0.003 in the granite and 0.0004 in the gneiss. A real laboratory gives an uncertainty for each point, and its points can be much closer to the line.
