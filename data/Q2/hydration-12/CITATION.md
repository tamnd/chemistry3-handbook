# Citation

- G. Duarte Ramos Matos, D. Y. Kyu, H. H. Loeffler, J. D. Chodera, M. R. Shirts and D. L. Mobley, "Approaches for Calculating Solvation Free Energies and Enthalpies Demonstrated with an Update of the FreeSolv Database", *Journal of Chemical & Engineering Data* 2017, 62, 1559, <https://doi.org/10.1021/acs.jced.7b00104>. The file names this paper as the source of the computed energies. We have not read it.
- D. L. Mobley and J. P. Guthrie, "FreeSolv: a database of experimental and calculated hydration free energies, with input files", *Journal of Computer-Aided Molecular Design* 2014, 28, 711, <https://doi.org/10.1007/s10822-014-9747-x>, read in part.
- The file `database.txt`, version 0.52 with the date "6/11/17", <https://github.com/MobleyLab/FreeSolv>, taken on 28 December 2026.

## What it holds

`extract/measured.csv` has twelve small molecules of three kinds: with no partner for hydrogen bonds, with one side only, and with both sides. The rule of the choice: the ten molecules of the table in the chapter, and one more of the first and of the last kind for the lab. For each one it has our name, the formula, the kind, and the Gibbs energy for the step from the gas into water in kJ/mol, measured and computed with a force field in a box of moving water molecules. It is a list of numbers and says nothing about handling these substances.

## Uncertainty

- The file gives 0.6 kcal/mol (2.5 kJ/mol) as the uncertainty of eight of the measured energies. Its notes say that this is a value put in by default, because no uncertainty was available. For methane, butane, benzene and toluene it gives 0.2 kcal/mol (0.8 kJ/mol).
- The file does not name the standard state of its energies. We tested it with the constant of Henry's law of benzene: the energies are for the same concentration, 1 mol/L, in the gas and in the water. The two energies of a molecule belong to the same state, so their difference does not depend on it.
- The computed energies have a small uncertainty from chance, a few hundredths of a kcal/mol. The error of the force field is much larger, and it is what the chapter looks at.
