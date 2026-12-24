# Citation

Two kinds of numbers are in this folder.

- **Computed.** All energies, lengths, dipoles, weights and functions were computed for Chemistry 3.0 with PySCF 2.15.1 by the program `fetch.py` in this folder.
- **Measured.** The heats of formation at 25 °C are from J. D. Cox, D. D. Wagman and V. A. Medvedev, *CODATA Key Values for Thermodynamics*, 1989, <https://www.codata.info/resources/databases/key1.html>. The constants of the vibration and the lengths are from K. P. Huber and G. Herzberg, "Constants of Diatomic Molecules", in the *NIST Chemistry WebBook*, <https://webbook.nist.gov/chemistry/>. The book references are `cox1989` and `huberherzberg2026`.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | Atoms and molecules in the gas: the heat of formation at 25 °C, and the heat that warms the substance from 0 K to 25 °C, both in kJ/mol |
| `extract/vibrations.csv` | Eight molecules: the length in pm and the constants of the vibration in 1/cm |
| `extract/measured.csv` | Computed from these two: the length, and the depth of the valley in eV |
| `extract/bonds.csv` | The same eight molecules with the set cc-pVTZ: the energy of one determinant and of CCSD(T) at the measured length, the depth of the valley by both, and the length by both |
| `extract/atoms-vtz.csv` | The atoms that belong to them |
| `extract/atoms-rest.csv` | The atoms from helium to neon with two sets, all electrons, by one determinant and by CCSD(T). `rest_eV` is the correlation energy, laid to an endless set |
| `extract/molecules-rest.csv` | The same for water, hydrogen fluoride and nitrogen with two sets |
| `extract/reactions.csv` | Methane, methyl, ethane and hydrogen with the set cc-pVTZ, at fixed measured forms |
| `extract/h2-curve.csv` | Hydrogen at 22 distances with the set aug-cc-pVTZ: one determinant, two configurations with the best orbitals for them, all configurations, and the shares |
| `extract/kinds.csv` | The same distances for hydrogen, for two hydrogen atoms with equal spins and for $\ce{HeH+}$ |
| `extract/h2-small.csv` | Hydrogen in the smallest set, STO-3G: the integrals and the energies |
| `extract/cusp.csv`, `extract/cusp-energy.csv` | Helium with functions up to s, p, d, f and g: the value of the function of both electrons at 0.5 bohr from the nucleus against the angle between them, and the energies |
| `extract/dodge.csv` | Helium: the chance for one electron on a line through the nucleus when the other one is found 0.6 bohr above it |
| `extract/decide.csv` | The same for hydrogen at 1.4 and at 6 bohr, with one electron at the first nucleus |
| `extract/two-electron-ions.csv` | A nucleus of charge 1 to 6 with two electrons |
| `extract/f2-curve.csv` | Fluorine at many distances by one determinant, by one determinant with two sets of orbitals, and by CCSD(T). Beyond about 2.1 Å the last column is wrong, because CCSD(T) starts from one determinant and this start is no longer good. The chapter shows it only up to 2.0 Å |
| `extract/co-dipole.csv` | The dipole of carbon monoxide at ten distances, set aug-cc-pVTZ. Plus means that the minus end is at the carbon |
| `extract/water-weights.csv`, `extract/water-energy.csv` | Water with all configurations of the set 6-31G: the weights in falling order, and the energies |
| `extract/two-configurations.csv` | Fluorine at its length with two configurations, and beryllium with $2\mathrm{s}^2$ and the three $2\mathrm{p}^2$: the energies, and the shares |
| `extract/be2.csv` | Two beryllium atoms with the set cc-pVTZ, all configurations of the four outer electrons. In the columns `cp` each atom has the functions of the other one, too |
| `extract/ethene.csv` | The two bent orbitals of the double bond of ethene on a plane through the two carbon atoms |

One determinant means equal orbitals for both spins in a molecule, and orbitals that may differ in an atom and in $\ce{O2}$. In CCSD(T) for a bond the inner electrons do not take part.

## Uncertainty

- The calculations take the nuclei as points at rest and leave out relativity.
- With the set cc-pVTZ the depths by CCSD(T) are too small by some tenths of an electronvolt. A larger set repairs most of it.
- The source gives an uncertainty for each heat of formation. The largest are 0.70 kJ/mol for HF, 0.45 for the carbon atom and 0.40 for the nitrogen atom. A depth is therefore uncertain by less than 0.01 eV from this side. Some free atoms have several close levels because of their spins. The measured depths are not corrected for them, and this changes a depth by some hundredths of an electronvolt.
