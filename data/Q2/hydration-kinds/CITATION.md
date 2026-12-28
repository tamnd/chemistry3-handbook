# Citation

- G. Duarte Ramos Matos, D. Y. Kyu, H. H. Loeffler, J. D. Chodera, M. R. Shirts and D. L. Mobley, "Approaches for Calculating Solvation Free Energies and Enthalpies Demonstrated with an Update of the FreeSolv Database", *Journal of Chemical & Engineering Data* 2017, 62, 1559, <https://doi.org/10.1021/acs.jced.7b00104>. The file names this paper as the source of the computed energies. We have not read it.
- D. L. Mobley and J. P. Guthrie, "FreeSolv: a database of experimental and calculated hydration free energies, with input files", *Journal of Computer-Aided Molecular Design* 2014, 28, 711, <https://doi.org/10.1007/s10822-014-9747-x>, read in part.
- The file `database.txt`, version 0.52 with the date "6/11/17", <https://github.com/MobleyLab/FreeSolv>, taken on 28 December 2026.

## What it holds

`extract/hydration.csv` has 74 molecules of six kinds: alkanes, alkenes, benzene with one unbranched chain, alcohols, ketones and esters. The rule of the choice: the molecule has only carbon, hydrogen and oxygen, one kind of group, no ring besides one benzene ring, and no branch in a chain. For each one it has the name of the source, the formula, and the Gibbs energy for the step from the gas into water in kcal/mol, measured and computed with a force field and moving water molecules. It is a list of numbers and says nothing about handling these liquids.

## Uncertainty

- The file gives 0.6 kcal/mol (2.5 kJ/mol) as the uncertainty of many measured energies. Its notes say that this is a value put in by default, because no uncertainty was available.
- The file does not name the standard state of its energies. The two energies of a molecule belong to the same one, so their difference does not depend on it.
- The computed energies have a small uncertainty from chance, a few hundredths of a kcal/mol. The error of the force field is much larger, and it is what the lab looks for.
