# Citation

National Bureau of Standards, *Tables of Chemical Kinetics: Homogeneous Reactions*, NBS Circular 510, U.S. Government Printing Office, Washington 1951, scan at https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular510.pdf. The book reference is `nbs1951`. Read on 2026-12-24.

## Files

- `extract/esters.csv`: Table 212.442, rows .4 and .5 (printed page 118) and row .41 (printed page 124). The medium "WA" is acetone with water. Rows .5 and .41 have the same amounts of both partners and the same number in the list of the literature, (8), so they come from one paper.
- `extract/chloride.csv`: 2-chloro-2-methylpropane in 80 % ethanol, the row with four temperatures (page 184 of the file). The value at 25 °C stands on another page of the Circular and is not in this table; Chapters 6 and 11 have it as 9.24 × 10⁻⁶ 1/s.

## Two typings

`extract/` was typed from pictures of the pages. `typed-again/` was typed in a second reading of the same pictures. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the scan, so that a person can do it.

## Uncertainty

- The Circular gives no errors in these rows. The scatter about a straight line of Eyring is 1 to 2.5 % for the esters and under 1 % for the chloride.
- An error that all constants of one paper share, for example of a thermometer or of the strength of the hydroxide, does not show in the scatter.
