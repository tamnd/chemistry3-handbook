# Citation

1. M. W. Chase, Jr., *NIST-JANAF Thermochemical Tables*, fourth edition, *Journal of Physical and Chemical Reference Data*, Monograph 9, 1998. On the web: https://janaf.nist.gov, https://doi.org/10.18434/T42S31. The book reference is `janaf1998`.
2. G. T. Furukawa, W. G. Saba and M. L. Reilly, *Critical Analysis of the Heat-Capacity Data of the Literature and Evaluation of Thermodynamic Properties of Copper, Silver, and Gold from 0 to 300 K*, NSRDS-NBS 18, National Bureau of Standards, 1968. The book reference is `nsrds1968`.
3. H. M. Ledbetter and E. R. Naimon, "Elastic Properties of Metals and Alloys. II. Copper", *Journal of Physical and Chemical Reference Data* **3**, 897-935 (1974). doi:[10.1063/1.3253150](https://doi.org/10.1063/1.3253150). The book reference is `ledbetter1974`.

All three were read on 2026-12-24.

## Files

| File | From | What it holds |
| --- | --- | --- |
| `extract/solids.csv` | 1 | Eleven solids at 100, 200 and 298.15 K: the heat capacity at constant pressure and the entropy, in J/(K mol). One mole is one mole of the formula |
| `extract/cold-metals.csv` | 2, pages 20, 21 and 30 | Copper from 1 to 298.15 K and silver from 1 to 100 K: the heat capacity in J/(K mol) and the enthalpy above 0 K in J/mol |
| `extract/sound-in-copper.csv` | 3, Table 10 on page 903 | The bulk modulus and the shear modulus of copper in many small crystals at room temperature, in 10¹¹ N/m² |

A program took the rows of the first file from the text files of the tables. The other two were typed two times, from the images of the pages, first line by line and then column by column. The same program typed both. No person has compared them with the pages.

## Uncertainty

- The tables are selected values: their authors laid one curve through the measurements of many people. A step between two temperatures is no single measurement.
- The third source gives ± 0.039 for the bulk modulus and ± 0.012 for the shear modulus, as standard errors. The second number makes 1.3 % in the temperature of Debye.
- The second source gives the temperature of Debye of copper at 0 K as 344.5 K, with a doubt of 1.5 K, and the part of the electrons as 0.695 mJ/(K² mol), with a doubt of 0.005.
