# Citation

A. Werner, A. Miolati, "Beiträge zur Konstitution anorganischer Verbindungen", *Zeitschrift für physikalische Chemie* 12, 35 to 55, 1893. The book reference is `wernermiolati1893`. The numbers come from the scan of the journal at the Internet Archive, https://archive.org/details/sim_zeitschrift_physikalische_chemie_1893_12, read on 2026-12-24.

## Files

- `extract/dilution.csv`: the tables that the chapter uses, from pages 41 to 55: one salt at more than one dilution, at 25 °C. The paper has more tables than this file.
- `extract/with-time.csv`: the runs of pages 44, 46, 49, 51 and 54, in which the solution changes while it is measured. Minute 0 is the first measurement of the paper. From the salt on page 44 the paper has only the lowest value that the authors could catch.
- `extract/formulas.csv`: a formula for each of the 21 names.

| Column | What it holds |
| --- | --- |
| `name_in_the_paper` | the German name, as printed |
| `state` | empty, or a word about the solution: `end` for a solution measured after it stopped changing, `after long warming`, or `measured by Walden` for the one table that the authors took from another paper |
| `litres` | the dilution: the volume of solution, in L, that holds one mole of the salt |
| `mu`, `mean`, `mu1`, `mu2` | the molecular conductivity µ, in the units of 1893; `mu1` and `mu2` are two measurements, in general on samples that were made separately (page 41), and `mean` is their mean in the paper |
| `formula` | the formula of the paper, written by us in the order of today |

## Two typings

`extract/` was typed from the page images. `typed-again/` was typed later from cut pieces of the same images, in another order (column by column), and has the two tables of numbers. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. `formulas.csv` was typed only once, because it changes the order of the symbols and is not a copy of the page. No person has compared the tables with the pages yet. `fetch.py` gets the images, so that a person can do it.

## Uncertainty

- Two samples of one salt differ by at most 12.9 units (Luteokobaltbromid at 500 L: 395.1 and 408.0). Most pairs differ by less than 5 units.
- The paper says of the run with Bromopraseokobaltbromid that it is only approximate, and that the first value is already well above the true start, because the salt dissolves slowly (pages 46 and 47). The current stayed on during this run.
- A note on page 52 says that some of these changes go faster while the alternating current is on.
- Page 43 prints 268.1 for Bromopurpureokobaltbromid at 2000 L in the table of the salt and 268.7 in a table of comparison. The two measurements, 266.5 and 269.7, have the mean 268.1.
- Page 47 heads the two measurements µ and µ1 and their mean µ2. We use the names of the other tables.
- The paper of 1894 (`data/F4/werner-miolati-1894`) prints many of these values again.
- The units are those of 1893. We did not turn them into units of today; the numbers can be compared with one another.
