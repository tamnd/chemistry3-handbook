# Citation

Biological Magnetic Resonance Data Bank (BMRB), <https://bmrb.io>, 8 records of its metabolomics part, taken on 23 December 2026. The paper on the data bank is Hoch and colleagues, *Nucleic Acids Research* 51, D368 to D376 (2023), <https://doi.org/10.1093/nar/gkac1050>; the reference of the book is `hoch2023`.

## Records

| Record | Substance | Solvent | Depositors | Date | DOI |
| --- | --- | --- | --- | --- | --- |
| 000515 | (2-methylphenyl)methanol (2-methylbenzyl alcohol) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-09-24 | <https://doi.org/10.13018/BMSE000515> |
| 000520 | (4-methylphenyl)methanol (4-methylbenzyl alcohol) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-09-24 | <https://doi.org/10.13018/BMSE000520> |
| 000526 | 1,2-dimethylbenzene (o-xylene) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-09-24 | <https://doi.org/10.13018/BMSE000526> |
| 000540 | (3-methylphenyl)methanol (3-methylbenzyl alcohol) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-12-11 | <https://doi.org/10.13018/BMSE000540> |
| 000554 | 1,3-dimethylbenzene (m-xylene) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-12-11 | <https://doi.org/10.13018/BMSE000554> |
| 000834 | 1,4-dimethylbenzene (p-xylene) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2011-10-20 | <https://doi.org/10.13018/BMSE000834> |
| 000855 | D-glucose | water (D2O), phosphate | Francisca Jofre, Mark Anderson, John Markley | 2011-11-08 | <https://doi.org/10.13018/BMSE000855> |
| 001138 | 3,7-dimethylocta-1,6-dien-3-ol (linalool) | CDCl3 | Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson, John Markley | 2016-02-16 | <https://doi.org/10.13018/BMSE001138> |

The instruments had a field of 11.7 T, on which protons answer near 500 MHz and carbon near 126 MHz; for record 000855 the record names a 600 MHz instrument.

## Files

- `extract/lines.csv`: the lines of the peak lists 1D 13C, DEPT90 and DEPT135 of each record, with the shift in ppm and the height. The heights of two records have no common scale.
- `extract/trace-NNNNNN.csv`: the measured ¹³C spectrum of records 000526, 000554, 000834 and 001138, and for 001138 also DEPT90 and DEPT135, from 215 to -3 ppm. We put the points of the file `1r` into steps of 0.1 ppm and kept in each step the point that is farthest from zero, with its sign. So no narrow line gets lost, and the noise looks larger than it is. The farthest point of each trace has the height 1 or -1.

## Uncertainty

The records give no uncertainty for a shift. Two lists have the same line twice, some hundredths of a ppm apart, where the measured curve has one line: 19.762 and 19.740 in 000526, and the CH3 line in 000515, 000540 and 000554.

- In record 000554 the list lies 2.68 ppm too high. In its measured curve the lines stand at 137.79, 129.91, 128.16, 126.03 and 21.35, and the three lines of CDCl3 stand at 77.0, where they belong. The list has 140.47, 132.59, 130.84, 128.71, and for the CH3 two entries, 24.039 and 24.024; the book takes their mean, 24.03. The book uses this record as a problem on a shifted ruler.
- The same curve has two narrow spikes at 94.2 and 67.0 that fit no carbon atom of the substance. We do not know where they come from.
- The spectrum DEPT90 of 001138 has small lines at 111.7, 42.0 and 22.8, about a fifth as high as those of the CH groups. They belong to CH2 groups, which should be quiet there. The list of the record leaves them out.
- Record 000855 has no peak list of this kind, so `extract/lines.csv` has no line of it. Its two values in the ruler of the chapter, 94.83 and 98.64, are the shifts that the record assigns to the first carbon atom of the two forms.
- Heights are no numbers of atoms. This is the subject of Section 6.5 of the chapter.
