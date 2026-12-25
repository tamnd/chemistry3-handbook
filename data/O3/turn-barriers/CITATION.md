# Citation

- NIST Computational Chemistry Comparison and Benchmark Database, NIST Standard Reference Database Number 101, <https://cccbdb.nist.gov/>, the page of barriers of internal rotation and the pages of measured shapes, read on 2026-12-25. The book reference is `cccbdbrotation2022`.
- J. Chao, R. C. Wilhoit, B. J. Zwolinski, *Ideal gas thermodynamic properties of ethane and propane*, Journal of Physical and Chemical Reference Data 2 (1973), 427 to 438, <https://srd.nist.gov/jpcrdreprint/1.3253123.pdf>. The book reference is `chao1973`.
- Our own computation of ethane with the program PySCF, see `compute.py`, and of the overlap of two model orbitals, see `overlap.py`.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/barriers.csv` | The measured height of the hill of six molecules with one turning methyl group, or with two groups of three, in kJ/mol and in cm⁻¹, with the source that the page names |
| `extract/distances.csv` | For five of them the shortest distance between two atoms at the two ends, in the form with the groups in the gaps and in the form with the groups behind one another. `fetch.py` computes them from the measured shapes, and nothing but the turn changes |
| `extract/reported.csv` | The values for ethane and propane that chemists reported from 1932 to 1970, and the value that the report of 1973 took, in kcal/mol, with names and years |
| `extract/reported-second.csv` | The same table, typed a second time from a picture of the page. The two files are equal |
| `computed/turn.csv` | Ethane at seven turns, computed by two methods: the best shape for each turn, and the energy above the lowest form |
| `computed/corners.csv` | Ethane at two turns, each with the best shape of both turns: the energy and its four parts |
| `computed/overlap.csv` | The overlap of one full C−H bond with an empty partner, and with a full bond, at the other end of ethane, for the angles from 0 to 180 degrees. The orbitals are a model of Slater |

## Which value the chapter uses

For ethane the chapter takes two values. The line 12.5 kJ/mol is the round number of Chapter 5 of volume O1, and 12.38 kJ/mol (2.96 kcal/mol) is the value of the report of 1973. The table of six molecules has 12.25 kJ/mol. All other molecules have the value of `extract/barriers.csv`.

## Uncertainty

- The value of 1,1,1-trichloroethane comes from the solid, as the page says. In a solid the neighbours have a say too.
- The value of hexafluoroethane has an error of 3 kJ/mol.
- The page of the shape of methylamine gives no places of the atoms. So `distances.csv` has five molecules.
- The values that chemists reported for ethane before 1950 lie between 1.5 and 13.2 kJ/mol. This spread is history, not an error of today.
- One value for propane in the report of 1973 was a private communication.
- The computed energies have the error of their methods. The two methods give 12.7 and 11.2 kJ/mol for the height of the hill, with a small basis set, but their single parts are hundreds of kJ/mol large, and a small change of the shape moves them.
