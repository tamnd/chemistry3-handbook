# Citation

Five open reports and papers stand behind these tables.

- H. J. Grover, S. M. Bishop and L. R. Jackson, "Fatigue strengths of aircraft materials: axial-load fatigue tests on unnotched sheet specimens of 24S-T3 and 75S-T6 aluminum alloys and of SAE 4130 steel", NACA Technical Note 2324 (1951). <https://ntrs.nasa.gov/citations/19930083007>. Book reference `grover1951`.
- C. M. Hudson, "Effect of stress ratio on fatigue-crack growth in 7075-T6 and 2024-T3 aluminum-alloy specimens", NASA Technical Note D-5390 (1969). <https://ntrs.nasa.gov/citations/19690025326>. Book reference `hudson1969`.
- S. S. Manson and A. Mendelson, "Optimization of parametric constants for creep-rupture data by means of least squares", NASA Memorandum 3-10-59E (1959). <https://ntrs.nasa.gov/citations/19980230599>. Book reference `manson1959`.
- P. W. Neurath and J. S. Koehler, "Creep of lead at various temperatures", NACA Technical Note 2322 (1951). <https://ntrs.nasa.gov/citations/19930083004>. Book reference `neurath1951`.
- S.-J. Oh, K.-H. Kwon, H.-T. Yang and N. Kim, "Lifetime prediction of talc-reinforced virgin/recycled hybrid polypropylene composites using the Arrhenius model", *International Journal of Molecular Sciences* 27, 8425 (2026). doi:[10.3390/ijms27188425](https://doi.org/10.3390/ijms27188425). Book reference `oh2026`.

## What was measured

Grover and his colleagues put flat bars of sheet metal into a machine that loads a bar about 1,100 times a minute, and counted the loads until it broke. Hudson cut a slit of 2.54 mm half length into the middle of a wide sheet and wrote down after how many loads the crack had reached each line of a grid. The bars of the nickel alloy hung under a steady load in a furnace until they broke. The crystal of lead got a little more load from time to time, and its length was read. The plastic lay in an oven, and pieces of it were pulled apart from time to time.

## Files

| File | Column | What it holds |
| --- | --- | --- |
| `lives.csv` | `ratio` | lowest stress over highest stress of one load; −1 means equal pull and push |
| | `highest_stress_psi` | in pounds for each square inch, as printed |
| | `end` | `critical`: broke in the middle section; `outside`: broke beside it, and the report leaves it out of its curve; `held`: did not break |
| `ten-bars.csv` | `finish`, `loads` | how the bar was polished, and its life at 55,000 psi with the ratio 0.25 |
| `two-stresses.csv` | `first_…`, `second_…` | loads at one highest stress and then at another; `mean` rows are untouched bars |
| `crack-growth.csv` | `half_length_mm`, `loads` | loads from the start at 2.54 mm to this half length, swing from 0 to 69 MPa |
| `rupture.csv` | `stress_tons`, `hours` | steady stress in long tons for each square inch, and the time to the break |
| `lead.csv` | all | read off Figure 13 by us, as good as a ruler on a printed page |
| `plastic.csv` | `hours` | time in the oven until half of the tensile strength is left, from the model of the authors |

All tables but `lead.csv` were typed twice from the pages, and the two typings agree. The text that a machine has read from the scans is wrong in some digits, so the pictures of the pages decide.

## Uncertainty

- The scatter of the lives is the subject of the chapter: ten equal bars differ by a factor of 2.5 in one alloy and of 6.7 in the other. A line through four bars is no rule for a building.
- `lead.csv` is good to about 1 minute and 0.1 ten-thousandths.
- The lives of `rupture.csv` are printed without an uncertainty and come from an earlier source that we did not see.
- The hours of `plastic.csv` are values of a model through measured points. The authors give an activation energy of 139.86 kJ/mol with an interval from 123.74 to 155.98.
