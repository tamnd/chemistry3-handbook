# Citation

Roger G. Bates and S. F. Acree, "pH values of certain phosphate-chloride mixtures, and the second dissociation constant of phosphoric acid from 0° to 60° C", *Journal of Research of the National Bureau of Standards* **30**, 129-155 (1943). doi:[10.6028/jres.030.012](https://doi.org/10.6028/jres.030.012).

Vincent E. Bower, Maya Paabo and Roger G. Bates, "A standard for the measurement of the pH of blood and other physiological media", *Journal of Research of the National Bureau of Standards* **65A**, 267-270 (1961). doi:[10.6028/jres.065A.031](https://doi.org/10.6028/jres.065A.031).

The book references are `bates1943` and `bower1961` in `refs/`.

## What was measured

Both papers use cells with a hydrogen electrode and a silver-silver chloride electrode. The solutions hold sodium or potassium dihydrogenphosphate, disodium hydrogenphosphate and some chloride. The paper of 1943 finds the second acid constant of phosphoric acid, H2PO4- + H2O = HPO4^2- + H3O+, at 13 temperatures, and the pH of each mixture. The paper of 1961 gives the pH of one mixture that was made as a standard for blood.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/table-5.csv` | 1943, Table 5 | the temperature in °C, pK2 with its mean departure, and K2 times 10^8 |
| `extract/table-8.csv` | 1943, Table 8 | 16 mixtures with nearly equal parts: m1 of NaH2PO4 and of NaCl, m2 of Na2HPO4, in mol/kg, and the pH at 25 and 40 °C |
| `extract/table-10.csv` | 1943, Table 10 | the same for mixtures with about 1.5 times more Na2HPO4 |
| `extract/blood-table-3.csv` | 1961, Table 3 | the pH of 0.008695 mol/kg KH2PO4 with 0.03043 mol/kg Na2HPO4 at 12 temperatures |

Of Tables 8 and 10 we typed two of the temperatures only.

## Two typings

Each table was typed two times from an image of the page. The second typist did not see the first typing. `typed-again/` has the second typing, and the two are the same. Both typists were programs that read images. No person has compared the tables with the papers yet.

## A misprint in the paper

Table 8 gives pH 6.808 for solution A6 at 40 °C. The next thicker solution (A12) has 6.853 and the next thinner one (A13) has 6.898, and equation 24 of the paper gives 6.90. We take 6.808 for a slip of the printer or of the authors, and we keep it in the file as it is printed. The data lab of the book lets the reader find it.

## Uncertainty

- The number after ± in Table 5 is 0.0010 to 0.0022. It is the mean departure of five series from their mean.
- The authors give 0.003 as the bound of the calculated pH, for a ratio of the two phosphates from 0.5 to 2 and an ionic strength below 0.5.
- The pH values of both papers lean on a formula for the activity coefficient of chloride. The two papers do not use the same one.
