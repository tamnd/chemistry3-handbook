# Citation

IOC, SCOR and IAPSO, *The international thermodynamic equation of seawater - 2010: Calculation and use of thermodynamic properties*, Intergovernmental Oceanographic Commission, Manuals and Guides No. 56, UNESCO (2010), 196 pp., Table D.3, page 144. <https://www.teos-10.org/pubs/TEOS-10_Manual.pdf>

The table comes from Table 4 of F. J. Millero, R. Feistel, D. G. Wright and T. J. McDougall, "The composition of Standard Seawater and the definition of the Reference-Composition Salinity Scale", *Deep Sea Research Part I* **55**, 50-72 (2008), doi:[10.1016/j.dsr.2007.10.001](https://doi.org/10.1016/j.dsr.2007.10.001). That paper is not open, and we did not read it.

The book reference is `ioc2010` in `refs/ioc2010.yaml`.

## What it is

The dissolved matter of sea water has nearly the same composition everywhere in the open ocean. The Reference Composition says what it is, for surface water of the North Atlantic: 13 ions and 2 neutral molecules, as mole fractions that add up to one.

## Files

`extract/composition.csv` is Table D.3. `fetch.py` reads it from the text of the PDF file, so nobody typed it. We compared it with the picture of the page.

| Column | What it holds |
| --- | --- |
| `solute`, `charge` | The ion or molecule and the number of its charges |
| `molar_mass_g_per_mol` | The molar mass that the table gives, from the atomic weights of 2006 |
| `x_1e-7` | The mole fraction in the sea salt, times 10^7 |
| `mass_fraction` | The mass fraction in the sea salt |

One kilogram of sea water with the Practical Salinity 35 has 35.16504 g of this salt, and one mole of the salt has 31.4038218 g (Table D.4, page 145). So the amount of a solute in 1 kg of sea water is x times 1.11977 mol.

## Uncertainty

- The table is a definition, so its numbers are exact and have no uncertainty. The plus and minus charges are equal to the last digit, because the authors made the composition so. The balance is not a test of the measurements.
- A real sample differs. The proportions change near rivers, in closed seas and where the water gets much of its carbonate from the deep. The manual says that the main ions that are left out are lithium (0.18 mg/kg) and rubidium (0.12 mg/kg), and that nutrients and organic matter are not in the table (page 74).
- The split between hydrogen carbonate, carbonate, borate and hydroxide depends on the temperature and the pH. The table holds at 25 °C.
