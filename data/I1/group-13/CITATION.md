# Citation

- D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, *Selected Values of Chemical Thermodynamic Properties: Tables for the First Thirty-Four Elements in the Standard Order of Arrangement*, National Bureau of Standards Technical Note 270-3, Washington, D.C., January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3)
- D. L. Parkhurst and C. A. J. Appelo, *Description of Input and Examples for PHREEQC Version 3*, U.S. Geological Survey Techniques and Methods 6-A43, 2013. The numbers are from the file `database/phreeqc.dat` of the program, <https://github.com/usgs-coupled/phreeqc3>.
- U.S. Geological Survey, *Metal Prices in the United States Through 2010*, Scientific Investigations Report 2012-5188, 2013. <https://pubs.usgs.gov/sir/2012/5188/>
- U.S. Geological Survey, *Mineral Commodity Summaries 2025*, "Bauxite and Alumina". <https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-bauxite-alumina.pdf>
- G. Venter, *The Effect of the Crystalline State on the Properties of the Dative Bond*, dissertation, University of Stellenbosch, 2005. <https://scholar.sun.ac.za/handle/10019.1/20944>. Its Table 2.1 collects the measured values of others.

The book references are `venter2005`, `wagman1968`, `parkhurst2013`, `usgsprices2013` and `usgsbauxite2025` in `refs/`.

## What it is

The numbers behind Chapter 7 of volume I1, "Boron and Aluminium": what a bridge of diborane gives, how much aluminium dissolves over a solid hydroxide at each pH, what the metal costs in energy and in dollars, and where its ore is mined.

## Files

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | The printed page and, where the chapter needs them, the enthalpy and the Gibbs energy of formation at 25 °C in kcal/mol and the entropy in cal/(K mol) |
| `extract/valley.csv` | Two solids and four steps of Al³⁺ with water, each with its reaction and log K at 25 °C |
| `extract/prices.csv` | The price of aluminium in the United States, in dollars of each year for one pound. The source has no value from 1851 to 1871 and from 1873 to 1886 |
| `extract/bauxite.csv` | Bauxite from mines in 2024 and reserves, in thousands of tonnes |
| `extract/computed-places.csv` | The places of the atoms in five molecules, in pm, computed for this book |
| `extract/computed-energies.csv` | Their energies in hartree (1 hartree = 2625.5 kJ/mol) with two basis sets |
| `extract/meetings.csv` | BF3 with three givers, in the gas and in the crystal, measured: the distance from boron to nitrogen in pm and the angle N-B-F in degrees. The angle of the gas with ammonia was not measured |

## The computed molecules

`fetch.py --compute` makes the two computed tables with the free program PySCF 2.15.1: B3LYP with density fitting, places with the basis def2-SVPD, energies there with def2-TZVPD. The atoms stand still in these numbers, so the energies are no heats of reaction. The program keeps the symmetry of each molecule and does not test if another shape would be lower.

## Uncertainty

- The table of 1968 prints 24. for the heat of BH3 and -628. for Al2F6, without a decimal. So the heats of joining are good to a few kJ/mol at best.
- The two sources differ by 7 kJ/mol for Al³⁺. That is a factor of 16 in the dissolved aluminium in acid. The data lab of the chapter is about this.
- The numbers of the mines are estimates of the Survey, and the total of the world is rounded.
- The computed length in BF3 is 1 pm more than the measured one.
- The rule for the fold gives 0.4 to 1.4 degrees more than the five measured angles.

## Who has read the numbers

A program took the numbers of the first table from the images of the pages, because the text layer of this scan is poor. It read the page of each species a second time. The other three tables were read from the text of the files. No person has compared the tables with the pages yet.
