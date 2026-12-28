# Citation

- **All energies** were computed for Chemistry 3.0 on 28 December 2026 by the program `fetch.py` in this folder, with NumPy, from two tables of integrals: those of water in `data/Q2/water-ladder` and those of hydrogen in `data/Q1/bonds-hf`.
- **The check for water** is the output of the Programming Projects of the Crawford Group for the same shape and the same set, <https://github.com/CrawfordGroup/ProgrammingProjects>, projects 4 to 6. It prints −0.049149636120 hartree for MP2, −0.070680088376 for CCSD and −0.000099877272 for the triples. Ours are the same in all printed digits. We used the numbers to compare and copied no file.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/water-steps.csv` | One water molecule in STO-3G, seven functions, all electrons: the energy by HF, MP2, CCSD, CCSD(T) and with all 441 determinants |
| `extract/hydrogen.csv` | Two hydrogen atoms in STO-3G at fourteen distances: the energy by HF, by MP2 and with all determinants, and the gap that MP2 divides by |

## Uncertainty

- The energies are exact to about 0.000001 hartree for the set that is named. For another set they would be others.
- The set is the smallest one. It shows how the methods stand to each other, and it does not give the energy of water or hydrogen.
- For water all energies are for one shape, that of the Crawford projects, with 110 pm between O and H.
