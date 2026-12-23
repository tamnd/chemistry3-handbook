# Citation

R. W. Burke and R. Mavrodineanu, *Certification and Use of Acidic Potassium Dichromate Solutions as an Ultraviolet Absorbance Standard, SRM 935*, National Bureau of Standards Special Publication 260-54, 1977. <https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication260-54.pdf>. The reference of the book is `nbs26054`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/specific-absorbance.csv` | Tables 3 and 4, pages 20 to 23 | the averages at eight wavelengths and five concentrations, each from six determinations |
| `extract/transmittance-235.csv` | Table 2, page 16 | the averages of one run at 235 nm, measured against air |
| `extract/shares.csv` | Table 5, page 25 | the share of chromium in each of the two ions, computed by the authors with a constant of 32.9 kg/mol |

The solvent is water with 0.001 mol/L perchloric acid, at 23.5 °C (Table 5: 25 °C). The concentration counts milligrams of $\ce{K2Cr2O7}$ in a kilogram of solution. The specific absorbance is the absorbance in a cell of 1 cm, divided by the concentration in g/kg. "Apparent" is the word of the authors: they give it for the salt that was weighed, and not for the ions.

On page 21 the head of the first column says "322(1.2)". The numbers belong to 235 nm, as on page 20, and Table 4 has the true values for 322 nm. We take it for a misprint.

## Two typings

The numbers were taken from the text layer of the file, table by table. `typed-again/` was typed row by row from pictures of the pages. The same reader did both. No person has compared the table with the pages yet.

## Uncertainty

The column `sd_one` is the standard deviation of a single determination. The averages of six are better than this by a factor of 2.4, as far as the errors are random. An error of the wavelength or of the weighed salt is the same in all six.

## Chromium(VI)

The substance is poisonous and can cause cancer. The books use the numbers only, on paper.
