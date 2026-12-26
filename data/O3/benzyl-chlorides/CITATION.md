# Citation

National Bureau of Standards, *Tables of Chemical Kinetics: Homogeneous Reactions*, Circular 510, 1951, Table 212.471 (pages 158 to 166 of the numerical data, the solvents on page 175, the comments on page 176), https://archive.org/details/circularofbureau510nati. The book reference is `nbs1951`. Read on 2026-12-24. The Circular took these rows from papers of S. C. J. Olivier and co-workers in the *Recueil des Travaux Chimiques*, 1930 to 1937. We have not opened them.

## Files

- `extract/chlorides.csv`: seven chlorides in acetone with water, 50 % by volume. The constant is `k0` times ten to the power `n`, in 1/s. `addend` is what was added: nothing, or potassium hydroxide with 0.10 mol/L. `place` is the place of the guest on the ring, and `row` the number of the reaction in the table.

## Two readings

An AI agent typed the numbers when it planned this volume; they stand in `figs/O3/_o3_numbers.py`, and `extract/` has them. Another AI agent read the pages a second time and typed `typed-again/`. The two are the same in each cell. The second agent knew the first numbers, so this check is weaker than two separate readers. No person has compared the table with the pages yet. `fetch.py` gets the book, so that a person can do it.

## Uncertainty

- The table gives no errors. Most numbers have two figures, so the last one stands for up to 5 %.
- The constants with potassium hydroxide are written as if the reaction were of the first order. The Circular says that a good constant of the second order can be given up to about 0.1 mol/L, and that it falls off above that.
- For the two cyano compounds the Circular has 50 °C and 60 °C and not 30 °C, so two cells of our table are empty.
