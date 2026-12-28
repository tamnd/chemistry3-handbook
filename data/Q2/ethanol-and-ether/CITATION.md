# Citation

- **The energies and the waves** are from the Computational Chemistry Comparison and Benchmark Database (CCCBDB), NIST Standard Reference Database 101, Release 22, May 2022, editor Russell D. Johnson III, <https://cccbdb.nist.gov/>. We asked the pages "energy" and "vibrational frequencies" for ethanol and dimethyl ether on 28 December 2026.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/energies.csv` | Total energies of straight ethanol and of dimethyl ether by HF and B3LYP in seven sets, in hartree |
| `extract/shapes.csv` | Total energies of straight and bent ethanol at the three levels that the page of the bent shape has |
| `extract/waves.csv` | The 21 vibrations of straight ethanol and of dimethyl ether by B3LYP/cc-pVTZ, in waves per centimetre |

## Uncertainty

- The energies are printed with six decimals in hartree, 0.0026 kJ/mol each. They are computed numbers and no measured ones.
- Each molecule stands at the structure that its own level found, so a change from set to set holds a small change of the structure as well.
- The waves are harmonic, without a scale factor, and rounded to one wave per centimetre. The sum of the half quanta is good to about 0.1 kJ/mol as a sum. As a statement about the real molecule it is too large by a few kJ/mol, and most of this falls out in a difference.
- The heat is computed with the rules for a rigid body that turns and for perfect springs. It holds one shape of ethanol only.
- The program checks the gaps that the pages print, the number of vibrations, and the sums of the waves.
