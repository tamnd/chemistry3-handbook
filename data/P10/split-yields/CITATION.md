# Citation

International Atomic Energy Agency, Nuclear Data Section, *Live Chart of Nuclides*, data service, <https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html>. The two tables of the pieces of uranium-235, read on 2026-12-28: the atoms as they are born (`independent_fy`) and the atoms with all their mothers (`cumulative_fy`). We keep the columns for slow neutrons. In the references of the book it is `iaealivechart2026`.

## Files

| File | What it holds |
| --- | --- |
| `extract/yields.csv` | One row for each piece: protons, mass number, symbol, level (0 is the ground state), atoms born from one split, atoms from one split with all mothers, and the uncertainty of both. The text of each cell is that of the service. |
| `extract/mass-numbers.csv` | Our sums: atoms for 100 splits, for each mass number, from the column `born_from_one_split`. |
| `extract/elements.csv` | The same sums for each element, at the moment of birth. |

## Uncertainty

- The two columns `born_unc` and `with_all_mothers_unc` have the uncertainty of the service. For the large yields it is a few percent or less, for the rare pieces it can be as large as the value.
- The numbers are the result of an evaluation: experts have joined many measurements, and rules fill the gaps. One rule is that the protons of the two pieces add up to 92.
- The sum of all mass numbers is 200 atoms for 100 splits. The hydrogen and helium of the rare third pieces are in the tables too.
- The sums in the last two files have no uncertainty of their own.
