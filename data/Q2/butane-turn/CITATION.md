# Citation

- **The shapes and the gaps of butane, pentane and hexane** (`extract/chains.csv`, `extract/reference.csv`) are the part ACONF of the collection GMTKN55, <https://github.com/grimme-lab/GMTKN55>. L. Goerigk, A. Hansen, C. Bauer, S. Ehrlich, A. Najibi and S. Grimme, Physical Chemistry Chemical Physics 19 (2017), 32184, <https://doi.org/10.1039/c7cp04913g>. The gaps go back to D. Gruzman, A. Karton and J. M. L. Martin, The Journal of Physical Chemistry A 113 (2009), 11974, <https://doi.org/10.1021/jp903640h>.
- **All other energies** were computed for Chemistry 3.0 on 28 December 2026 by the program `fetch.py` in this folder: MMFF94 with RDKit 2026.09.3 and GFN2-xTB with xtb 6.7.1. The runs with HF, B3LYP, B3LYP-D4 and MP2 (PySCF 2.15.1) are still to come.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/cheap.csv` | Butane by MMFF94 and GFN2-xTB with the middle bond held every 15 degrees and all else free, and the gauche valley with nothing held (`free`) |
| `extract/without-term.csv` | The energy of MMFF94 at the same places, without its term for the turn |
| `extract/reference.csv` | Fifteen gaps of the collection, in kcal/mol, as they are printed there |
| `extract/chains.csv` | The places of the atoms of its eighteen shapes |
| `extract/gaps.csv` | The same gaps in kJ/mol, and by MMFF94 and GFN2-xTB at the same places |
| `extract/ring.csv` | Methylcyclohexane: where 200 starts ended with MMFF94, and the energies of these ends |

## Uncertainty

- The numbers of a method are exact to the digits that are printed, for this method and this set of functions. They are no measured numbers.
- The reference gaps are computed too, by a method that is much better than all others in this folder. We did not find a number for their error.
- All energies are those of the valleys, without the motion of the atoms.
