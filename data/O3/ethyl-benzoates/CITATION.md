# Citation

- J. D. Roberts, M. C. Caserio, *Basic Principles of Organic Chemistry*, second edition, W. A. Benjamin, 1977, Chapter 26, Tables 26-4 and 26-5 (pages 1329 and 1330), https://authors.library.caltech.edu/records/z1ms9-63w28. The book reference is `roberts1977`.
- National Bureau of Standards, *Tables of Chemical Kinetics: Homogeneous Reactions*, Circular 510, 1951, Table 212.442 (pages 118 to 127 of the numerical data), https://archive.org/details/circularofbureau510nati. The book reference is `nbs1951`.

Both were read on 2026-12-24.

## Files

- `extract/acids.csv`: the acid constants of benzoic acids in water at 25 °C, in 10⁻⁵, for a guest in *ortho*, *meta* and *para*. The row H is the acid without a guest and stands in all three columns.
- `extract/esters.csv`: the rate constants of the ethyl esters of these acids with hydroxide in 85 % ethanol at 30 °C, in 10⁻⁵ L/(mol s). An empty cell is empty in the book too.
- `extract/other-media.csv`: rows of Table 212.442 for the same esters. The constant is `k0` times ten to the power `n`, in L/(mol s). `Et85` is ethanol 85 % by volume with water, and hydroxide. `WA` is acetone with water, 56 % acetone by weight, and hydroxide. `WA acid` is the same mixture with an acid as the catalyst, and the rate law has the acid in it. `row` is the number of the reaction in the table.

## Two readings

An AI agent typed the numbers when it planned this volume; they stand in `figs/O3/_o3_numbers.py`, and `extract/` has them. The *ortho* column of the acids was not there. Another AI agent read the pages a second time and typed `typed-again/`. Both files are the same in each cell, and the *ortho* column of the acids is the one that only the second agent typed. The second agent knew the first numbers, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the two books, so that a person can do it.

## Uncertainty

- Neither table gives an error. The errors in the chapter come from the scatter of the points about a line.
- The two books do not have one source: Roberts and Caserio have 30 °C, and the Circular has 25 °C for the same solvent.
- Four rows of the Circular cannot be right as they are printed, and they are left out. The *para* chloro ester in `Et85` (row .49) is faster at 25 °C than at 50 °C. The *meta* nitro ester in `WA` (row .35) is slower at 25 °C than at 15 °C. In the rows .42 and .44 the formula of the ester has a printing fault, so the guest is not certain.
