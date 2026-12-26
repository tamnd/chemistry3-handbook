# Citation

D. Collin, F. Ritort, C. Jarzynski, S. B. Smith, I. Tinoco Jr and C. Bustamante, "Verification of the Crooks fluctuation theorem and recovery of RNA folding free energies", *Nature* **437**, 231-234 (2005). doi:[10.1038/nature04061](https://doi.org/10.1038/nature04061). We read the version of the authors, arXiv [cond-mat/0512266](https://arxiv.org/abs/cond-mat/0512266), and not the pages of the journal.

The book reference is `collin2005` in `refs/collin2005.yaml`.

## What it holds

`extract/table-1.csv` has six lines and twelve columns of Table 1, page 11 of the file. A single thread of RNA was pulled open and then allowed to close, many times. All energies are in units of kT at 298 K, as printed.

- `mean_open_kT`, `spread_open_kT`: mean and standard deviation of the work that the machine did while the thread opened.
- `mean_close_kT`, `spread_close_kT`: the same for the work that the machine got back while the thread closed.
- `jarzynski_open_kT`, `jarzynski_close_kT`: the free energy from the mean of the factor, for the two directions. The number after it is the error that the authors give.
- `crossing_kT`: the best value of the authors. They used the opening and the closing together.
- `speed_pN_per_s`: how fast the force grew. Table 1 gives it only for the hairpin.

We left out the columns that follow from these, and the free energy of the RNA without its handles.

## Notes of the authors

- The number of pulls stands in the captions, not in the table. Hairpin: 130 pulls and 3 molecules at 1.5 pN/s, 380 pulls and 4 molecules at 7.5 pN/s, 700 pulls and 3 molecules at 20 pN/s.
- The slowest pulls had a strong drift of the machine and are noisy. The authors show them "for completion".
- The means and spreads have the stretching of the handles and of the open thread in them.

## Two typings

The table was typed two times from a picture of the page, first line by line and then column by column. The same program typed both. No person has compared them with the paper. `fetch.py --check` compares the two.

## Uncertainty

- The table gives errors for the free energies and none for the means and spreads.
- The single pieces of work are not in the paper, only curves of their distribution. So this set cannot show the shape of a distribution.
