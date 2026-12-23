# Citation

1. Thomas Davies, Gabriele Wortmann and Franz J. Wortmann, "Cyclic combing of untreated and bleached human hair: Analysis of the time-dependent breakage of hair through recording the formation of fibre fragments", *International Journal of Cosmetic Science* 48 (2026) 201 to 210. doi:[10.1111/ics.70016](https://doi.org/10.1111/ics.70016). Book reference `davies2026`.
2. Huijun Phoebe Tham, Kah Yuen Yip, Thomas Luxbacher, Roger L. McMullen and Thomas L. Dawson, "Electrokinetic analysis reveals common conditioner ingredient interactions with human hair", *International Journal of Cosmetic Science* 48 (2026) 379 to 393. doi:[10.1111/ics.70038](https://doi.org/10.1111/ics.70038). Book reference `tham2026`.

## What was measured

In the first paper a machine draws combs through dry locks of 2 g, 5000 times. A camera counts the pieces that broke off. Six locks of each kind were combed at the same time, and pieces shorter than 1 mm did not count.

In the second paper water of different pH is pushed through hair. The pH at which the charge of the surface is zero was read before and after four conditioners. The combing of wet hair was measured too.

## Files

| File | Place | What it holds |
| --- | --- | --- |
| `extract/fits.csv` | Table 1 of the first paper | One row for each kind of hair. The authors fitted the number of pieces N after C strokes with ln N = ln Nend − (ln Nend − ln N0) exp(−C/alpha). The columns have ln N0, ln Nend and ln alpha, each with the half width of its 95 percent range (`q95`), and the ranges of N0 and Nend as numbers of pieces |
| `extract/zero-points.csv` | Section on the charge and section on wet combing of the second paper | The conditioner (0 is bare healthy hair), its head, the carbon atoms of the tail, the pH of zero charge with its uncertainty, and the order in which the conditioners helped the comb (1 is most) |

Names of the kinds of hair: UT never bleached, BL bleached, S washed with a shampoo with silicones, SC washed with this shampoo and then a conditioner.

## Two typings

`extract/` was typed from the text of the papers. `typed-again/` was read by a program out of the XML files of Europe PMC. The two are the same in each number. No person has compared them with the printed page yet.

## Uncertainty

- The paper gives the curves and not the counts, so a number that the book reads from a curve is a value of the fit.
- For BLSC the authors set ln alpha to 7.5 by hand, so its range for Nend is too short.
- The counts of single locks differ by 28 percent (never bleached) and 44 percent (bleached) on average.
- The authors give ±0.2 for each zero point. So 3.42 and 3.47 are not different.
