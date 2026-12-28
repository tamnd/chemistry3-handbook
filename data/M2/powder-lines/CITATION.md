# Citation

- H. E. Swanson and E. Tatge, *Standard X-ray Diffraction Powder Patterns*, National Bureau of Standards Circular 539, volume I, 1953. <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular539v1.pdf>. The reference of the book is `swanson1953a`.
- H. E. Swanson and R. K. Fuyat, the same, volume II, 1953. <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular539v2.pdf>. The reference is `swanson1953`.
- H. E. Swanson, R. K. Fuyat and G. M. Ugrinic, the same, volume IV, 1955. <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular539v4.pdf>. The reference is `swanson1955`.
- D. Walker, P. K. Verma, L. M. D. Cranswick, R. L. Jones, S. M. Clark and S. Buhre, "Halite-sylvite thermoelasticity", *American Mineralogist* 89, 2004, 204 to 210, through record 9003308 of the Crystallography Open Database. The reference is `cod9003308`.
- D. Waasmaier and A. Kirfel, "New analytical scattering-factor functions for free atoms and ions", *Acta Crystallographica* A 51, 1995, 416 to 431. The reference is `waasmaier1995`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/lines.csv` | the columns of the Bureau in the tables of the three volumes | distance in ångström and strength of each line, where the strongest line of a solid is 100 |
| `extract/cells.csv` | the same tables | the kind of lattice, the edge in ångström, the temperature, the volume and the page |
| `extract/edges-of-salt.csv` | volume II, page 42, and record 9003308 | the edge of the cell of NaCl from 1923 to 2004 |
| `extract/scattering.csv` | the file `f0_WaasKirf.dat` | eleven coefficients for each of eleven ions and atoms, and the number of electrons |

All lines were measured with copper rays of 1.5405 Å. For CsCl, CsI and TiO₂ we typed the first 13, 10 and 11 lines and not the rest of the list. The page of rutile is 45 of volume I, at 26 °C.

## Two typings

The numbers were typed twice from pictures of the pages, the first time in the morning and the second time later on the same day, and the two lists are the same. The lines of silicon were read once and written into both lists. The same reader did all of it, and this reader is a program. No person has compared the table with the pages yet. As a further check `fetch.py` computes the edge from each distance.

## Uncertainty

The distances have three digits after the point down to about 1.2 Å and four below. One unit of the last digit is 0.04 percent of a distance of 2.8 Å and 0.01 percent of one of 0.9 Å. The edges from single lines differ from the edge of the solid by at most 0.1 percent. The Bureau gives the edge as the mean over the last five lines. The strengths are heights above the background. For one solid they differ between two authors of the same tables by a factor of up to three, so they are good for "strong" and "weak" and not for two digits.

The computed patterns leave out the motion of the ions. They give too much at high angles.
