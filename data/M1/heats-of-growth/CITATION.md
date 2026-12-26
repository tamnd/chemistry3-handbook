# Citation

- Heats: D. E. Roberts, "Heats of Polymerization. A Summary of Published Values and Their Relation to Structure", *Journal of Research of the National Bureau of Standards* 44, 221-232 (1950), Table 1, pages 222 to 224. The book reference is `roberts1950heats`. The scan is at https://nvlpubs.nist.gov/nistpubs/jres/44/jresv44n3p221_A1b.pdf.
- Entropies of the polymers: U. Gaur and B. Wunderlich, *Journal of Physical and Chemical Reference Data* 11, 313 (1982), Table 3 (`gaur1982styrene`); U. Gaur and others, the same journal 11, 1065 (1982), Table 4 (`gaur1982acrylic`); U. Gaur and others, the same journal 12, 29 (1983), Tables 17 and 41 (`gaur1983carbon`). The scans are at https://srd.nist.gov/JPCRD/.
- Entropies of the liquid monomers: *NIST Chemistry WebBook*, Standard Reference Database 69, pages of the four substances (`nistmonomers2026`).

## Files

- `extract/heats.csv`: 16 of the rows of the table of 1950. We chose the measured heats of ten monomers and two computed ones without crowding. The table has many more rows and also other values for the same monomers.
- `extract/heats-from.csv`: who measured or computed each of these rows, and how, in the same order. It was typed one time only.
- `extract/entropies.csv`: the entropy at 298.15 K of the liquid monomer and of its amorphous polymer, for one mole of monomer or of units.

| Column | What it holds |
| --- | --- |
| `page` | the page of the paper of 1950 |
| `kcal` | the heat that one mole of monomer gives off, in kcal; 1 kcal is 4.184 kJ |
| `celsius` | the temperature in °C where the table names one; without it the value belongs to about 25 °C |
| `states` | the state of the monomer and of the polymer |
| `kind` | E for a measured value and C for a computed one, as in the table |
| `liquid`, `polymer` | entropy in J/(mol K) |

## Two typings

Both tables were typed from the page images, and `typed-again/` was typed a second time. The same program made both, so this check is weaker than two separate readers. No person has compared the tables with the pages yet.

## Uncertainty

- The paper of 1950 gives no uncertainty in the table. Older values for styrene in it go from 13.8 to 21.9 kcal.
- The heat of alpha-methylstyrene comes from short chains with means of 7.5 and 15 units.
- The entropy of a glassy polymer is counted from 0 K. A glass keeps some disorder there, which nobody has added.
- The WebBook has two other values for liquid styrene, 237.6 and 240.5, and two others for isoprene, 228.28 and 229.2.
