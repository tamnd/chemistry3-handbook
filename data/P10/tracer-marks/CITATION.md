# Citation

- `extract/half-lives.csv` has the half-lives of nine radioactive atoms from the **Live Chart of Nuclides**, International Atomic Energy Agency, Nuclear Data Section, data service https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html, read as single rows on 2026-12-28 and typed by hand. The last column is the uncertainty that the service gives.
- The functions of `fetch.py` are ours. They compute the atoms behind an activity, the share that is left, and the smallest number of marked atoms that a counter finds. For the last one the background of 2 counts in a minute, the 1000 minutes and the share of 0.30 that is counted are **our choice**, and so is the rise of the carbon-13 by one part in a thousand. The formula for the smallest count is that of L. A. Currie, as in P10 Chapter 4.

## Uncertainty

The half-lives have the uncertainty of the table. A smallest number of atoms is good to a factor of a few, because each counter has another background.
