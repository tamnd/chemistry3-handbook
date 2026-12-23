# Citation

- D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, *Selected Values of Chemical Thermodynamic Properties: Tables for the First Thirty-Four Elements in the Standard Order of Arrangement*, National Bureau of Standards Technical Note 270-3, Washington, D.C., January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3)
- H. E. Swanson and E. Tatge, *Standard X-ray Diffraction Powder Patterns*, Circular 539, volume I, 1953. doi:[10.6028/NBS.CIRC.539v1](https://doi.org/10.6028/NBS.CIRC.539v1)
- H. E. Swanson and R. K. Fuyat, the same, volume II, 1953. doi:[10.6028/NBS.CIRC.539v2](https://doi.org/10.6028/NBS.CIRC.539v2)

The book references are `wagman1968`, `swanson1953a` and `swanson1953` in `refs/`.

## What it is

The numbers behind Chapter 8 of volume I1, "Carbon to Lead": the bonds between carbon, silicon, germanium and oxygen, the two solids of carbon, the two solids of tin, and how easily each element of group 14 goes from 4+ to 2+.

## Files

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | The printed page, the enthalpy of formation at 25 °C in kcal/mol and, where the chapter needs it, the entropy in cal/(K mol) |
| `extract/cells.csv` | The volume, the printed page, the edges of the cell in ångström, the atoms in the cell and the density in g/cm³ from X-rays, for diamond and the two solids of tin |

Quartz, gray tin and the others have the names of the source. Its word for the glass is "amorphous".

## Uncertainty

- The source says that in general the uncertainty of a value is between 2 and 20 units of its last figure. For quartz, -217.72 kcal/mol, that is at most 0.2 kcal/mol, or 0.8 kJ/mol. The molecule SiO2 in the gas is printed as -77 without a decimal, so the bond Si=O is good to perhaps 40 kJ/mol. The larger error does not change which side wins: the gap is 589.
- For the two tins the last figures matter. One unit of the last figure of the heat, 0.01 kcal/mol, moves the temperature of balance by 5.6 K. The data lab of the chapter works this out.
- The table prints +0.03 kcal/mol for the Gibbs energy of gray tin at 25 °C. From its own heat and entropy it is 0.028.

## Who has read the numbers

One reader took all numbers from the images of the pages, because the text layer of this scan is poor. They were then compared with the edition of 1982 where the plan of the volume has a value from it. The reader was a program. No person has compared the tables with the pages yet.
