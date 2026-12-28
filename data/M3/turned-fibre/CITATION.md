# Citation

C. C. Chamis and J. H. Sinclair, "Mechanical behavior and fracture characteristics of off-axis fiber composites. II: Theory and comparisons", NASA Technical Paper 1082 (1978). Record and file: [ntrs.nasa.gov/citations/19780008155](https://ntrs.nasa.gov/citations/19780008155). The book reference is `chamis1978`.

The first part of the report, with the tests, was not read. The breaking stresses and strains of the tests are repeated in the second part, and we took them from there.

## What was measured

Flat bars of carbon fibre in an epoxy resin (the report calls it Mod I/E), with all fibres in one direction. Nine bars were cut so that the pull has an angle of 0 to 90 degrees to the fibres. Each was pulled until it broke, and a gauge in the middle of the bar gave its strain.

## Files

| File | Column | What it holds |
| --- | --- | --- |
| `pulls.csv` | `angle_deg` | angle between the pull and the fibres |
| | `break_stress_1000_n_per_cm2` | measured breaking stress as printed in Table III; 1 stands for 10 MPa |
| | `break_stress_ksi` | the same in the second unit of the table |
| | `break_strain_percent` | measured strain at the break, Table I |

The table in `extract/` was typed. The one in `typed-again/` was not typed: `fetch.py FILE.txt` read it out of the text of the report on 2026-12-28. Both hold the same nine rows.

The four numbers of the layer in `fetch.py` (210, 7.3 and 5.15 GPa and 0.26) are those of Table IV. The report computed them from the fibre and the resin. The formula for the angles in between is the known one for a flat layer.

## Uncertainty

- Each angle stands for one bar in the table. The scatter between equal bars is not given there.
- Stress over strain at the break is no modulus in the strict sense, for the curves are not quite straight. It lies 5 to 24 percent above the formula.
- The share of fibre in the bars is not in the pages that we used, so the chapter does not name one.
