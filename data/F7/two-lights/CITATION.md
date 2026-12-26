# Citation

T. Shimanouchi, *Tables of Molecular Vibrational Frequencies, Consolidated Volume I*, NSRDS-NBS 39, National Bureau of Standards, June 1972, <https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds39.pdf>. Read on 2026-12-24: the tables 4, 19, 50, 58, 59, 71, 124, 132, 135 and 218. The book reference is `shimanouchi1972`.

## Files

`extract/lines.csv` has one line for each place of a vibration.

| Column | What it holds |
| --- | --- |
| `molecule`, `group` | the formula and the point group; `Dooh` is the group of a straight molecule with a centre |
| `row` | the row as the table prints it, with T for its letter f and with S, P for the Greek letters of straight molecules |
| `infrared`, `raman` | what was measured in cm⁻¹; two numbers if the table gives two; `ia` where it prints "inactive"; empty where the row is allowed and no value is given |
| `infrared_state`, `raman_state` | gas, liquid or solid |
| `note` | our short words for the comment of the table |

`extract/heavy-carbon.csv` has the selected values for carbon dioxide with the carbon isotope 12 (table 58) and with the isotope 13 (table 59), in cm⁻¹.

## How the numbers were taken

They were typed from the text of the PDF, and then compared by eye with pictures of the ten tables. `fetch.py FOLDER` looks for each number in the text of the right table: all are there. `fetch.py --check` compares the list with the rows that are allowed.

## Uncertainty

- The table has a grade for each selected value, from A (error up to 1 cm⁻¹) to E (15 to 30 cm⁻¹). We took the measured values beside it. A liquid and a gas can differ by 10 cm⁻¹ or more.
- "Inactive" is a word from the theory. It does not say that somebody looked at this place and found nothing. And the names of the rows were given with the help of the same rule that Chapter 9 explains. So the list is no blind test of the rule.
- An empty place says that the table has no value. Later work may have one.
- The numbers 1, 2 and 3 in the names of rows depend on how the axes are laid. For ethene and for the cis form they are not those of Volume F7.
