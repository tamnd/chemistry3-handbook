# Citation

Two reports, both read by us.

1. Smooth pipes: D. D. Joseph and B. H. Yang, "Friction factor correlations for laminar, transition and turbulent flow in smooth pipes", University of Minnesota, July 2008. Its Table 1 prints again the measurements of B. J. McKeon, C. J. Swanson, M. V. Zagarola, R. J. Donnelly and A. J. Smits, "Friction factors for smooth pipe flow", J. Fluid Mech. 511, 41 to 44 (2004). We did not open that paper. The book reference is `josephyang2008` in `refs/`.
2. Rough pipes: J. Nikuradse, "Laws of Flow in Rough Pipes", NACA Technical Memorandum 1292 (1950), <https://ntrs.nasa.gov/citations/19930093938>, a translation of a German report of 1933. Tables 2 to 7. The book reference is `nikuradse1950` in `refs/`.

## Files

| File | What it holds |
| --- | --- |
| `extract/smooth.csv` | `set`: Princeton or Oregon. `reynolds`: the Reynolds number. `friction_factor`: the Darcy friction factor. 85 rows, all that the table has |
| `extract/rough.csv` | `radius_over_grain`: the radius of the pipe divided by the size of the sand grains on its wall. `diameter_cm`, `speed_cm_s` (mean speed), `kinematic_viscosity_cm2_s`, `pressure_slope_gf_cm3`: the pressure lost for each centimetre of pipe. `log_reynolds`, `log_100_friction_factor`: the two results as they stand in the report. 273 rows |

## How the rough table was made

The report of 1950 is a scan, and a program turned its print into letters, with many faults. Our own program read the columns. A row went into the table only when the two results, computed again from the first four numbers, agree with the two printed results within 0.0125 in the logarithm, which is 3 percent. Of 354 rows that the program found, 274 passed. One of them (ratio 507, logarithm 5.608) does not fit the next column of the report and was left out. So this is a part of the tables, and rows are missing because the scan is poor, and not because of what they say.

The report prints the slope of the pressure as "dyn/cm³". The numbers fit the friction factor only as gram-force for each cubic centimetre, and so we name them.

## Uncertainty

The two reports give no error for each point. The spread around a curve is the best guide that the tables have.
