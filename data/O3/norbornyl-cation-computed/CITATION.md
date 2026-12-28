# Citation

- Computed for Chemistry 3.0 in December 2026 with two free programs, PySCF 2.15.1 and geomeTRIC 1.1.1. PySCF: Q. Sun and others, *Recent developments in the PySCF program package*, The Journal of Chemical Physics **153**, 024109 (2020), doi:[10.1063/5.0006074](https://doi.org/10.1063/5.0006074). The places of the atoms have no source outside this book, so `SHA256SUMS` has the checksum of the package of PySCF for Linux, as pypi.org gives it.

## How it was computed

Second-order perturbation theory (MP2) with density fitting and frozen inner shells, on closed shells, for one molecule in a vacuum. The basis is def2-SVP; the bridged ion was computed once more with the larger basis def2-TZVP. The first places came from a simple force field with a *classical* ion, and the computer found the bridge by itself. For `scan.csv` the distance C2-C6 was held at seven values and everything else was free. The energies are those of the electrons, without the energy of the vibrations.

## Files

| File | What it holds |
| --- | --- |
| `extract/places.csv` | the places of all atoms in Å; atoms 1 to 7 are C1 to C7, and in `methyl` atom 8 is the carbon atom of the methyl group |
| `extract/distances.csv` | five distances between carbon atoms in Å |
| `extract/scan.csv` | the energy above the bridged ion while C2-C6 is held |

`bridged` is the 2-norbornyl cation, `methyl` the ion with a methyl group on C2, `norbornane` the molecule without a charge, and `held-250` the ion with C2-C6 held at 2.50 Å.

## Uncertainty

The larger basis changes the distances of the bridge by 0.011 Å or less (1.818 to 1.829 Å, and 1.399 to 1.394 Å). We did not compute the vibrations. The scan shows no second valley, and its last value, 52 kJ/mol at 2.50 Å, is of the size of the 59 kJ/mol that `schreiner1997` gives for the classical ion with a better method. An energy of MP2 is good to about 10 kJ/mol here, and this is our estimate. The measured distances of the crystal of 2013 stand in a paper that we could not open.
