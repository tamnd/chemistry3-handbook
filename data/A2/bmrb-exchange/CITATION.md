# Citation

Biological Magnetic Resonance Data Bank (BMRB), <https://bmrb.io>, 15 records of its metabolomics part, taken on 23 December 2026. The reference of the book is `bmrb2026`; the paper on the data bank is Hoch and colleagues, *Nucleic Acids Research* 51, D368 to D376 (2023), <https://doi.org/10.1093/nar/gkac1050>.

## Records

| Record | Substance | Solvent | Depositors | First release | DOI |
| --- | --- | --- | --- | --- | --- |
| 000092 | 4-hydroxybenzoic acid (the record says "4-hydroxybenzoate") | water (D2O) | Qiu Cui, Ian Lewis, Mark Anderson, John Markley | 2006-02-23 | <https://doi.org/10.13018/BMSE000092> |
| 000259 | 4-hydroxybenzaldehyde | water (D2O) | Qiu Cui, Ian Lewis, Gareth Westler, Mark Anderson, John Markley | 2006-04-13 | <https://doi.org/10.13018/BMSE000259> |
| 000343 | vanillin | water (D2O), phosphate, pH 7.4 | Qiu Cui, Ian Lewis, Francisca Jofre, Mark Anderson, John Markley | 2008-01-08 | <https://doi.org/10.13018/BMSE000343> |
| 000520 | (4-methylphenyl)methanol | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-09-24 | <https://doi.org/10.13018/BMSE000520> |
| 000540 | (3-methylphenyl)methanol | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-12-11 | <https://doi.org/10.13018/BMSE000540> |
| 000582 | 4-hydroxybenzaldehyde | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000582> |
| 000583 | 4-hydroxybenzoic acid | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000583> |
| 000585 | 3-(4-hydroxy-3-methoxyphenyl)propan-1-ol (dihydroconiferyl alcohol) | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000585> |
| 000586 | 3-(4-hydroxy-3,5-dimethoxyphenyl)propan-1-ol (dihydrosinapyl alcohol) | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000586> |
| 000592 | 4-(3-hydroxyprop-1-enyl)phenol (p-coumaryl alcohol) | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000592> |
| 000597 | vanillin | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000597> |
| 000602 | coniferyl alcohol | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-16 | <https://doi.org/10.13018/BMSE000602> |
| 000612 | sinapyl alcohol | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-05-27 | <https://doi.org/10.13018/BMSE000612> |
| 000659 | 2-phenylethanol | water (D2O), phosphate, pH 7.4 | Francisca Jofre, Mark Anderson, John Markley, Ravi Rapolu | 2009-11-09 | <https://doi.org/10.13018/BMSE000659> |
| 000709 | N,N-dimethylformamide | benzene | Francisca Jofre, Mark Anderson, John Markley, Ravi Rapolu | 2010-03-11 | <https://doi.org/10.13018/BMSE000709> |

## Files

- `extract/signals.csv`: the assigned proton shifts of each record. `atoms` has the names of the atoms in the record.
- `extract/trace-NNNNNN.csv`: the measured proton spectrum of ten records. We put the points of the file `1r` into steps of 0.002 ppm, took the mean in each step and set the tallest step to 1. The zero of the axis is the one of the record.
- `extract/hydroxyl.csv`: the places, the number of lines, the splitting and the width of the hydrogens on oxygen. The records do not list them. We read them in the measured spectra, so the assignment is ours.
- `extract/areas.csv`: areas of parts of the measured spectra, each above a straight line through the ends of its window. In each record one signal of known size sets the scale.
- `extract/program.csv`: the name of the program of the instrument, and the place where it sent its radio waves, from the files `acqus` and `procs`, on the scale of the sheet.

## Uncertainty

The records give no uncertainty for a shift. The solvent moves a shift by some tenths of a ppm and more, and the shift of a hydrogen on oxygen by several ppm.

- The areas are no exact count. The ring of 2-phenylethanol (000659) has 3.2 and not 5. For the vanillin of 000343 and 000597 the area of a single hydrogen is 0.7 to 0.8 when the methyl group is set to 3. The ring protons may have had not enough time to rest between the pushes; nobody has tested this here.
- In 000540 the signal of the group CH2 is listed at 4.655 and is missing in the measured spectrum. The program `zgpr` sent weak radio waves at 4.639 ppm, 8 Hz away, to remove the water. We conclude that they removed this signal, too. The record does not say so. Two other records speak for it: in 000592 and 000602 the same program sent the waves at 4.696, and the hydrogens on oxygen at 4.75 and 4.76 have only the areas 0.1 and 0.2. In 000612, without these waves, such a hydrogen at 4.77 has 0.9.
- The area of the broad line at 1.85 ppm in 000540 is 1.6 and not 1. We think that water shares this line. The record does not say so.
- In 000709 there is a small line at 1.19 ppm that the record does not explain.
