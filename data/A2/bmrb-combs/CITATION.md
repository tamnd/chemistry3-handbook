# Citation

Biological Magnetic Resonance Data Bank (BMRB), <https://bmrb.io>, nine records of its metabolomics part, taken on 23 December 2026. The reference of the book is `bmrb2026`; the paper on the data bank is Hoch and colleagues, *Nucleic Acids Research* 51, D368 to D376 (2023), <https://doi.org/10.1093/nar/gkac1050>.

## Records

All proton spectra were measured at 500 MHz.

| Record | Substance | Solvent | Depositors | Date | DOI |
| --- | --- | --- | --- | --- | --- |
| 000015 | D-glucose | water (D2O), phosphate, pH 7.4 | Francisca Jofre, Mark Anderson, John Markley | 2006-02-23 | <https://doi.org/10.13018/BMSE000015> |
| 000385 | benzene-1,2-diol (catechol) | water (D2O), phosphate, pH 7.4 | Qiu Cui, Ian Lewis, Francisca Jofre, Mark Anderson, John Markley | 2008-01-29 | <https://doi.org/10.13018/BMSE000385> |
| 000415 | benzene-1,3-diol (resorcinol) | water (D2O), phosphate, pH 7.4 | Qiu Cui, Ian Lewis, Francisca Jofre, Mark Anderson, John Markley | 2008-02-01 | <https://doi.org/10.13018/BMSE000415> |
| 000587 | ferulic acid | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000587> |
| 000591 | 4-coumaric acid | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000591> |
| 000681 | 4-ethylphenol | benzene (C6D6) | Francisca Jofre, Mark Anderson, John Markley, Ravi Rapolu | 2010-01-12 | <https://doi.org/10.13018/BMSE000681> |
| 001138 | 3,7-dimethylocta-1,6-dien-3-ol (linalool) | CDCl3 | Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson, John Markley | 2016-02-16 | <https://doi.org/10.13018/BMSE001138> |
| 001154 | 2-methyl-5-(propan-2-yl)phenol (carvacrol) | CDCl3 | Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson, John Markley | 2016-02-16 | <https://doi.org/10.13018/BMSE001154> |
| 001181 | 3-methylbutanal | CDCl3 | Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson, John Markley | 2016-06-24 | <https://doi.org/10.13018/BMSE001181> |

## Files

- `extract/lines.csv`: every line in the record's own list of the one-dimensional proton spectrum. Record 000015 has three such lists for three samples; we took the one with the name "1D 1H".
- `extract/curve-NNNNNN.csv`: some ranges of the measured curve, point by point. We cut them out, changed the numbers of the points into ppm with the values of the record, and set the tallest point of all ranges to 1. Nothing is smoothed.

## Uncertainty

The records give no uncertainty for a line. The lists have three or four decimals, that is 0.5 or 0.05 Hz at 500 MHz. The points of the curves are 0.0001 to 0.0005 ppm apart, and a line is about 1 Hz wide, that is 0.002 ppm.

- **The lists leave out lines.** Record 001154 has three of the seven lines of the CH group, and record 001181 has seven of nine. The curves have all of them.
- **Small steps can hide.** In the curve of record 001154 the lines of the ring are broad, and no step of 2 Hz can be seen.
- The heights of the lines in a curve are not their areas. Two lines that stand near to each other lift each other.
