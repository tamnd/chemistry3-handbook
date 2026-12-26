# Citation

US Environmental Protection Agency, *Method 200.7, Trace Elements in Water, Solids, and Biosolids by Inductively Coupled Plasma-Atomic Emission Spectrometry*, revision 5.0, EPA-821-R-01-010, January 2001, Tables 1 and 4. Read on 25 December 2026. <https://www.epa.gov/sites/default/files/2015-08/documents/method_200-7_rev_5_2001.pdf>

The book reference is `epamethod2001` in `refs/epamethod2001.yaml`.

## What the numbers are

Six of the elements of the two tables, all of them common in tap water.

| Column | What it holds |
| --- | --- |
| `line_nm` | the wavelength that the method recommends, from Table 1 |
| `instrument_ug_per_L` | the estimated instrumental detection limit, three times the scatter, in micrograms in a litre, from Table 1 |
| `method_mg_per_L` | the method detection limit for water after the digestion, in milligrams in a litre, from Table 4 |

## Uncertainty

- The tables give no uncertainty.
- The authors call the first limits estimated, and "only a guide". They say that the limit of a method changes with the sample.
- The second limits belong to water that was made twice as strong during the preparation. So the two columns are not the same kind of number.
- **Iron stands out.** Its second limit is five times the first one, and the note of the table says why: "Elevated value due to fume-hood contamination."
- Each page of the document has the word "Draft" at its foot.
