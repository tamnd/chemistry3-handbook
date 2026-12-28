# Licence

Read on 2026-12-28.

- The crystal records come from the Crystallography Open Database. The terms stand in each file.
- `4066277`, `1543059` and `1543060`: "All data on this site have been placed in the public domain by the contributors."
- `2202247` and `2103865`: the files come from the journals of the International Union of Crystallography. Each "may be used within the scientific community so long as proper attribution is given to the journal article from which the data were obtained."
- The files are not copied here. `fetch.py` loads them, and `extract/bonds.csv` and `extract/cube.csv` hold only what we computed or need for the figures.
- The constants in `extract/constants.csv` come from an open article in *Chemical Science*. The counts in `extract/association.csv` come from a thesis that the library of the California Institute of Technology lets everybody read. Both are single measured values, with their source in `CITATION.md`.
- Our tables are under the licence of the text of this book, CC BY-SA 4.0. `fetch.py` has the licence of the code of this repository, `LICENSE-CODE`.
