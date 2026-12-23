# Citation

R. Sander, *Compilation of Henry's law constants (version 5.0.0) for water as solvent*, Atmospheric Chemistry and Physics 23, 10901-12440 (2023), <https://doi.org/10.5194/acp-23-10901-2023>.

The book reference is `sander2023` in `refs/sander2023.yaml`.

## What it holds

`extract/henry.csv` has one line for each of 26 substances: name, formula, CAS number, the constant at 298.15 K, its change with the temperature, and the reference whose row of the collection we took.

- `hcp_mol_per_m3_Pa` is the solubility constant of the collection, the concentration in water divided by the pressure in the gas, in mol m⁻³ Pa⁻¹. Times 101.325 it is in mol/(L atm). The ratio of the concentrations in air and in water is 1/(H R T).
- `temperature_K` is the number that the collection gives as d ln H/d(1/T), in kelvin. A large one means that the constant changes much with the temperature.

## How we chose, and how sure it is

- The collection has several rows for most substances, one for each study. We took the row that stands first and has both numbers. For DDT this is the third row (Cetin and colleagues 2006), and for nitric acid the second one.
- We took no row with the note 71, which is for sea water.
- For DDT the measured constants in the collection go from 0.77 to 1.2, and one older value is 0.19. For hexachlorobenzene the first four go from 0.0065 to 0.033. Read each number as "about this", and a second digit as a guess.
- Nitric acid: the constant is for the acid before it splits into ions. Because it splits, rain takes in still more of it.
