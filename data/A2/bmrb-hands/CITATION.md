# Citation

Biological Magnetic Resonance Data Bank (BMRB), <https://bmrb.io>, three records of its metabolomics part, taken on 23 December 2026. The reference of the book is `bmrb2026`; the paper on the data bank is Hoch and colleagues, *Nucleic Acids Research* 51, D368 to D376 (2023), <https://doi.org/10.1093/nar/gkac1050>.

## Records

| Record | Substance | Solvent | Depositors | Date | DOI |
| --- | --- | --- | --- | --- | --- |
| 000500 | (R)-(-)-carvone | CDCl3 | Francisca Jofre, Mark Anderson, John Markley | 2008-05-07 | <https://doi.org/10.13018/BMSE000500> |
| 001202 | (R)-carvone, by its structure code; the title says "Carvone" | CDCl3, 100 mM | Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson, John Markley | 2016-06-25 | <https://doi.org/10.13018/BMSE001202> |
| 001138 | linalool | CDCl3 | Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson, John Markley | 2016-02-16 | <https://doi.org/10.13018/BMSE001138> |

Both records of carvone hold the *same* hand, R. We searched the data bank for a record of (S)-carvone and found none. The book says so wherever it draws a spectrum of the other hand.

## Files

- `extract/carbon-lines.csv`: the ten lines in the list of the carbon spectrum of each carvone record.
- `extract/assigned.csv`: the assigned shifts of record 001202 and of linalool (001138).
- `extract/hsqc-spots.csv`: the list of spots of the HSQC of record 001202.
- `extract/trace-001202.csv`, `extract/trace-000500.csv`: the measured proton spectra. `fetch.py` puts the points of the file `1r` into steps of 0.001 ppm, takes the mean in each step and sets the tallest step to 1.
- `extract/map-001202.csv`: the part of the measured HSQC with the two CH2 groups of the ring, carbon from 28.5 to 45.5 ppm and hydrogen from 2.10 to 2.85 ppm, with the tallest point of this part set to 1.

## Uncertainty

The records give no uncertainty for a shift.

- The two records of the same hand differ by up to 0.06 ppm in the carbon list. This is a fair picture of what a second day, a second tube and a second instrument do to a line.
- The list of the carbon spectrum and the list of the HSQC of record 001202 differ by up to 0.2 ppm in the carbon shift (43.13 against 42.99 ppm). They are two experiments with two references and two widths of a point.
- One point of the HSQC is wide: 0.29 ppm for carbon and 0.013 ppm for hydrogen in our extract. A spot is no more exact than about one point.
- The list of record 000500 gives both CH2 groups the same two proton shifts, 2.588 and 2.381 ppm. The two groups lie close together, and the list does not part them. We use record 001202 for the hydrogens.
- The list of linalool gives one proton shift for each of the CH2 groups of the chain. The two hydrogens of a group may differ and lie too close for this list.
- Each strong proton line has two small companions from the 1.1 % of carbon-13. They are no impurity.
