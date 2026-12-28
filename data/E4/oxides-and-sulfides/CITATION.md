# Citation

Richard A. Robie and Bruce S. Hemingway, *Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar (10^5 Pascals) Pressure and at Higher Temperatures*, U.S. Geological Survey Bulletin 2131, 1995. [pubs.usgs.gov/bul/2131/report.pdf](https://pubs.usgs.gov/bul/2131/report.pdf).

The book reference is `robie1995` in `refs/robie1995.yaml`.

## Files

| File | What it holds |
| --- | --- |
| `extract/energies.csv` | 17 oxides and 10 sulfides at 298.15 K: the Gibbs energy of formation from the elements, its uncertainty, the logarithm of the constant, and the page of the report |
| `extract/hot.csv` | Nickel oxide and iron oxide at 298.15 K, 1200 K and 1300 K, for the reaction at 1000 °C |
| `typed-again/energies.csv` | The energies and the logarithms a second time |

`oxygen_atoms` is the number of oxygen atoms in one formula. Divide the energy by it, and you have the ladder of Chapter 2. Wustite is iron oxide with fewer iron ions than oxide ions, and it stands in the report as Fe0.947O. All values are for 1 bar.

## One value that is not the same on two pages

The report gives millerite, NiS, twice. The summary table on page 13 prints −63.9 kJ/mol with a logarithm of 14.97, and these two numbers do not fit each other: 14.97 belongs to −85.4. The table of its own on page 137 prints −88.3 with 15.47. These two fit, and they follow from the heat of formation, −91.0 kJ/mol, and the entropies. So we took −88.3. The uncertainty of 3.0 stands on page 13.

## Two readings

The energies were typed from the images of the pages. Then a program took the energies and the logarithms from the text layer of the same pages. The energies of both readings are the same. `fetch.py --check` compares them, and it computes the logarithm of each row from its energy. A program that reads images did the typing. No person has compared the table with the report yet.

## Uncertainty

The uncertainty is that of the report. It is between 0.1 and 8.4 kJ/mol, and it is largest for the oxide of chromium.
