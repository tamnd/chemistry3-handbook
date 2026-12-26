# Citation

- **The database:** research group of Herbert Mayr, *Mayr's Database of Reactivity Parameters*, Ludwig-Maximilians-Universität München, <https://www.cup.lmu.de/oc/mayr/reaktionsdatenbank2/>, read on 2026-12-24. The book reference is `mayrdatabase2026`. The DOI of the paper behind each number stands beside it; those papers were not opened.
- **The paper:** H. Mayr, S. Lakhdar, B. Maji and A. R. Ofial, "A quantitative approach to nucleophilic organocatalysis", *Beilstein Journal of Organic Chemistry* 8 (2012) 1458-1478, doi:[10.3762/bjoc.8.166](https://doi.org/10.3762/bjoc.8.166), read on 2026-12-24. The book reference is `mayr2012`.
- **The acids:** J. W. Zheng and O. Lafontant-Joseph, *IUPAC Digitized pKa Dataset*, version 2.4a, 2026, doi:[10.5281/zenodo.7236452](https://doi.org/10.5281/zenodo.7236452) (`iupac2026`), and the tables of H. J. Reich, ACS Division of Organic Chemistry, 2024 (`reich2024`).

## What the numbers are

$\lg k = s_\mathrm{N}(N + E)$ at 20 °C, with $k$ in L/(mol s), or in 1/s when the partner is the solvent itself.

## Files

| File | What it holds |
| --- | --- |
| `extract/nucleophiles.csv` | The number of the page and of the list in the database, the partner, the liquid, $N$, $s_\mathrm{N}$, the stars (one to five, for the quality) and the paper. "80 % ethanol" is 80 parts of ethanol by volume with 20 parts of water |
| `extract/cations.csv` | The same for the cations, with $E$. All of them are diphenylmethyl cations, or ions with the same centre |
| `extract/points.csv` | Points that a program read from pictures of the paper. `five runs` (Figure 3): x is mol/L, y is the constant in 1/s. `DMAP` and `DABCO` (Figure 22): x is $E$, y is $\lg k$ in acetonitrile |
| `extract/foretold.csv` | Thirteen constants of Figures 9 and 10, foretold and measured, in L/(mol s), in two groups, with the ratio that the paper prints |
| `extract/bases.csv` | The p$K_\mathrm{a}$ in water of the acids that belong to ten partners |
| `typed-again/foretold.csv` | The second typing of the same table |

## Checks

`SHA256SUMS` has also the checksums of the lists of the database and of the four pictures of the paper (Figures 3, 9, 10 and 22), as they were read. These files are not in the folder.

`fetch.py --check` compares the two typings and the printed ratios, and it compares the points with the lines of the database. `fetch.py DIR` gets the lists again and looks for each $N$, $s_\mathrm{N}$, $E$ and number of stars. No person has compared the numbers yet.

## Uncertainty

- A point of `five runs` may be off by about 0.2 1/s, and a point of `DMAP` or `DABCO` by about 0.05.
- One star means one reference cation, with a slope that was estimated: fluoride, chloride and bromide.
- The database gives a factor below 2 for its reference cations, and 10 to 100 for partners from outside the reference sets.
- The text of the paper gives 160 as the ratio of the balance constants of DMAP and DABCO, and its Figure 22 has two constants with a ratio of about 650. Neither number is in this folder.
