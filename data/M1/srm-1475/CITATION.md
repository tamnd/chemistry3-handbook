# Citation

1. C. A. J. Hoeve, H. L. Wagner, J. E. Brown, R. G. Christensen, L. J. Frolen, J. R. Maurey, G. S. Ross, P. H. Verdier and S. S. Chang, *Certificate, Standard Reference Material 1475: Linear Polyethylene (Whole Polymer)*, National Bureau of Standards, 8 December 1978, a revision of the certificates of 1969 and 1971. <https://tsapps.nist.gov/srmext/certificates/archives/1475.pdf>. The reference of the book is `nbs1475`.
2. G. Ross and L. Frolen, "Homopolymer Molecular Weight Determination by Gel Permeation Chromatography: The Characterization of Linear Polyethylene, SRM 1475", part X of a series, *Journal of Research of the National Bureau of Standards* 76A (1972), 163 to 170. <https://doi.org/10.6028/jres.076A.023>. The reference of the book is `ross1972`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/distribution.csv` | certificate, Table 1, page 2 | 57 rows: the decimal logarithm of the molar mass in g/mol, and the percentage of the mass in chains below it |
| `extract/runs.csv` | paper, Tables 2 and 3, page 169 | the three averages from twelve samples of 25 to 75 pellets each, and from four of the solutions a second time |
| `extract/fractions.csv` | paper, Table 1, page 168 | nine narrow fractions: the number average from the osmotic pressure, the mass average from scattered light, and what the gel column gives back for each |

All numbers are measured. The paper adds two pure hydrocarbons with 36 and 94 carbon atoms to the nine fractions of its calibration. Two values of the scattered light were not used for the calibration, and the column `light_used_for_calibration` says which. An empty field means that the paper has no value.

## Things to know about the numbers

- Table 4 of the paper is the same distribution. In one row it has 4.776, and the certificate has 4.766 there. The rows are equal steps of the volume that left the column, and only 4.766 fits these steps.
- In the paper the third digit of the number average of sample 5 is smeared. The printed mean 1.831 needs 1.921, and we typed this.
- The means of the twelve samples come out as printed, and so do the standard deviations of the first two averages. The printed deviation of $M_z$ is 12,700 g/mol, and the twelve values give 13,600. We do not know which number holds the slip. The book uses the mean only.
- From their own table of the distribution the authors get 17,900, 52,900 and 139,000 g/mol. The certified 18,310, 53,070 and 138,000 are the means of the twelve samples.

## Two typings

The files `extract/` were typed row by row from pictures of the whole pages. `typed-again/` was typed column by column from enlargements. The same reader, an AI agent, did both. For the distribution the recognized text of Table 4 of the paper is a third copy, and it differs only in the row named above. No person has compared the tables with the pages yet.

## Uncertainty

The certificate gives the standard deviation of the mean of the twelve samples: 360 g/mol for the number average, 620 for the mass average and 3700 for $M_z$. This is the scatter from sample to sample. The authors write that a statement on the absolute accuracy is impossible at this time, and that the errors are, in their opinion, largely those of the light scattering and the osmotic pressure of the calibrating samples.

## The substance

A polyethylene in pellets. The books use the numbers only, on paper. How it was dissolved stands in the paper and not in the book: it was the work of a laboratory.
