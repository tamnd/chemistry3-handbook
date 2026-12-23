# Citation

- D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, *Selected Values of Chemical Thermodynamic Properties: Tables for the First Thirty-Four Elements in the Standard Order of Arrangement*, National Bureau of Standards Technical Note 270-3, Washington, D.C., January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3)
- The same authors, *Tables for Elements 35 Through 53 in the Standard Order of Arrangement*, Technical Note 270-4, May 1969. <https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-4.pdf>
- A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, *NIST Atomic Spectra Database*, version 5.12, National Institute of Standards and Technology, Gaithersburg, Maryland, 2024. doi:[10.18434/T4W30F](https://doi.org/10.18434/T4W30F)
- U.S. Geological Survey, *Historical Statistics for Mineral and Material Commodities in the United States*, Data Series 140, <https://pubs.usgs.gov/publication/ds140>. The rows for mercury were read from an open copy, <https://github.com/datasets/us-mineral-statistics>.
- N. P. Pavletich and C. O. Pabo, "Zinc finger-DNA recognition: crystal structure of a Zif268-DNA complex at 2.1 Å", *Science* 252, 809 to 817 (1991), entry 1ZAA of the Protein Data Bank, <https://www.rcsb.org/structure/1ZAA>.

The book references are `wagman1968`, `wagman1969`, `kramida2024`, `usgsds140` and `pavletich1991` in `refs/`.

## What it is

The numbers behind Chapter 13 of volume I1, "Mercury and the Inert Pair": why the heavy metals of groups 13 to 15 like to keep two electrons, how zinc, cadmium and mercury differ, and how much mercury the mines of the world gave in each year.

## Files

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | The report, its printed page, the substance, the enthalpy of formation at 25 °C in kcal/mol and, for the ions and a few more, the Gibbs energy of formation in kcal/mol |
| `extract/ionization.csv` | The ionization energies of 17 elements in eV, as many as the chapter needs. A value in brackets is one that the source has from interpolation or from a semiempirical rule |
| `extract/mercury-mined.csv` | Mercury from the mines of the world in tonnes, 1900 to 2022 |
| `extract/zinc-finger.csv` | The places in ångström of one atom for each building block of one protein finger, of the atoms that hold its zinc ion, and of the ion |

`heats()`, `gibbs()`, `ionization()` and `mined()` in `fetch.py` give the tables, with the energies in kJ/mol. `numbers()` computes every number of the chapter that comes from them.

## Uncertainty

- The reports say that in general the uncertainty of a value is between 2 and 20 units of its last figure. For most chlorides that is up to 1 kcal/mol, or 4 kJ/mol. Of tin and lead tetrachloride one loses chlorine at a cost of 186 kJ/mol and the other gains 30, so this does not change which one stays.
- There is no value for solid GeCl2 in the report, and none for BiCl5, Bi2O5, PbBr4 or PbI4. For SiCl2 and SiO there is only the gas.
- The ionization energies are known far better than the heats. The value in brackets, the fifth of antimony, is good to perhaps one unit of its first figure after the point.
- The numbers for mercury are estimates that the survey collected from reports of states. Small mines that work outside the law are hard to count. The chapter reads the shape of the curve and not its last figures.
- The places in the protein are from X-rays at a resolution of 2.1 Å. The four atoms around the zinc ion stand 2.0 to 2.3 Å from it, each perhaps 0.2 Å wrong.

## Who has read the numbers

One reader took the heats from the images of the pages, because the text layer of both scans is poor. The reader was a program. The heats of group 14 were compared with the data set `group-14`, which was read at another time. No person has compared the tables with the pages yet.
