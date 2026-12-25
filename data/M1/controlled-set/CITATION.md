# Citation

M. N. Nguyen, A. Margaillan, Q. T. Pham and C. Bressy, "RAFT Polymerization of Tert-Butyldimethylsilyl Methacrylate: Kinetic Study and Determination of Rate Coefficients", *Polymers* 2018, 10 (2), 224. <https://doi.org/10.3390/polym10020224>, read at <https://pmc.ncbi.nlm.nih.gov/articles/PMC6414831/> on 2026-12-25. The reference of the book is `nguyen2018`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/runs.csv` | Table 1, entries 4 to 9 | monomers for each molecule of the sulfur agent, starter for each molecule of the agent, share of the monomer that is used up, measured number mean of the mass in g/mol, dispersity |

The paper gives three concentrations for each run. We kept only the two ratios, because the length needs nothing else. Entries 1 to 3 had no sulfur agent and have no length, so they are left out.

## Measured or computed

The conversion, the mass and the dispersity are measurements of the authors. The mass comes from a gel column. The column was calibrated with another polymer, and the authors then corrected the values with constants for both polymers.

The *expected* masses in the book are ours and not in the paper. `fetch.py --check` computes them: monomers for each agent times conversion times 200.35 g/mol, and 221.34 g/mol for the agent, which stays in the chain as its two ends.

## Two typings

`extract/` was taken by a program out of the text of the page. `typed-again/` was typed by an AI agent. No person has compared the tables with the page yet.

## Uncertainty

The table has none. The authors say that the column may miss the shortest dead chains, and that the measured mean then comes out too large.

## The substances

The books use the numbers only, on paper. How the runs were done stands in the paper and not in the book.

## The checksum of the page

`PMC6414831.html` in `SHA256SUMS` is the page as it was read on 2026-12-25. A later copy can have other bytes. Compare the table, and not the checksum.
