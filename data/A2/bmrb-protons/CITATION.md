# Citation

Biological Magnetic Resonance Data Bank (BMRB), <https://bmrb.io>, 22 records of its metabolomics part, taken on 23 December 2026. The reference of the book is `bmrb2026`; the paper on the data bank is Hoch and colleagues, *Nucleic Acids Research* 51, D368 to D376 (2023), <https://doi.org/10.1093/nar/gkac1050>.

## Records

| Record | Substance | Solvent | Depositors | Date | DOI |
| --- | --- | --- | --- | --- | --- |
| 000259 | 4-hydroxybenzaldehyde | water (D2O) | Qiu Cui, Ian Lewis, Gareth Westler, Mark Anderson, John Markley | 2006-04-13 | <https://doi.org/10.13018/BMSE000259> |
| 000343 | vanillin | water (D2O), phosphate, pH 7.4 | Qiu Cui, Ian Lewis, Francisca Jofre, Mark Anderson, John Markley | 2008-01-08 | <https://doi.org/10.13018/BMSE000343> |
| 000526 | 1,2-dimethylbenzene (o-xylene) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-09-24 | <https://doi.org/10.13018/BMSE000526> |
| 000530 | 1,2,3,4-tetrahydronaphthalene (tetralin) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-12-11 | <https://doi.org/10.13018/BMSE000530> |
| 000545 | cyclohexane | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-12-11 | <https://doi.org/10.13018/BMSE000545> |
| 000550 | ethyl heptanoate | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-12-11 | <https://doi.org/10.13018/BMSE000550> |
| 000554 | 1,3-dimethylbenzene (m-xylene) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-12-11 | <https://doi.org/10.13018/BMSE000554> |
| 000566 | glyceryl tridecanoate | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-12-19 | <https://doi.org/10.13018/BMSE000566> |
| 000576 | 1-(4-hydroxy-3,5-dimethoxyphenyl)ethanone (acetosyringone) | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-01-27 | <https://doi.org/10.13018/BMSE000576> |
| 000582 | 4-hydroxybenzaldehyde | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000582> |
| 000584 | 1-(4-hydroxy-3-methoxyphenyl)ethanone (acetovanillone) | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000584> |
| 000597 | vanillin | DMSO | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000597> |
| 000604 | linoleic acid | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2009-03-16 | <https://doi.org/10.13018/BMSE000604> |
| 000834 | 1,4-dimethylbenzene (p-xylene) | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2011-10-20 | <https://doi.org/10.13018/BMSE000834> |
| 000944 | ethyl 3-oxobutanoate | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2012-04-13 | <https://doi.org/10.13018/BMSE000944> |
| 010006 | vanillin | CDCl3; acetone | John Ralph, Sally Ralph | 2009-05-26 | <https://doi.org/10.13018/BMSE010006> |
| 010028 | 4-(hydroxymethyl)phenol (4-hydroxybenzyl alcohol) | CDCl3 | John Ralph, Sally Ralph | 2009-05-26 | <https://doi.org/10.13018/BMSE010028> |
| 010031 | acetovanillone | CDCl3 | John Ralph, Sally Ralph | 2009-05-26 | <https://doi.org/10.13018/BMSE010031> |
| 010032 | acetosyringone | CDCl3 | John Ralph, Sally Ralph | 2009-05-26 | <https://doi.org/10.13018/BMSE010032> |
| 010190 | bis(2-hydroxy-3-methoxy-5-propylphenyl)methane, C21H28O4 (the record says "biphenyl methane") | CDCl3; acetone; DMSO | John Ralph, Sally Ralph | 2009-05-26 | <https://doi.org/10.13018/BMSE010190> |
| 010204 | 4-hydroxy-3,5-dimethoxybenzaldehyde (syringaldehyde) | CDCl3; acetone | John Ralph, Sally Ralph | 2009-05-26 | <https://doi.org/10.13018/BMSE010204> |
| 010256 | 3-phenylprop-2-en-1-ol (cinnamyl alcohol) | CDCl3 | John Ralph, Sally Ralph | 2009-05-26 | <https://doi.org/10.13018/BMSE010256> |

## Files

- `extract/signals.csv`: the assigned proton shifts of each record. `fetch.py` makes the table from the files of the records, and protons with the same shift stand in one row. `atoms` has the names of the atoms in the record.
- `extract/trace-NNNNNN.csv`: the measured proton spectrum of five records. We put the points of the file `1r` into steps of 0.002 ppm, took the mean in each step and set the tallest step to 1. The zero of the axis is the one of the record.

## Uncertainty

The records give no uncertainty for a shift. The solvent moves a shift by some tenths of a ppm and more.

- Record 000343 has two lists of its own. The list of the peaks lies 0.120 ppm below the table of the assigned shifts, for all five signals alike. In the trace, whose reference stands at 0.00, the signals stand where the table has them. We use the table.
- The areas in the traces are no exact count. For ethyl heptanoate they differ by up to 12 % from the numbers of hydrogens. For 1,4-dimethylbenzene (000834) the ring has 3.2 against 6 for the methyl groups, and the record itself gives 4 to 7 with an uncertainty of 0.5. The ring protons may have had not enough time to rest between the pushes; nobody has tested this here.
- Some traces have small signals of other substances: water, the solvent with one light hydrogen, and impurities.
