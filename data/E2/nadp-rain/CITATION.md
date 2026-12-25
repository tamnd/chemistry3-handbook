# Citation

National Atmospheric Deposition Program (NRSP-3). 2022. NADP Program Office, Wisconsin State Laboratory of Hygiene, 465 Henry Mall, Madison, WI 53706. Yearly grids of the National Trends Network, 1985 to 2025, <https://nadp.slh.wisc.edu/maps-data/ntn-gradient-maps/>, downloaded in December 2026.

The book reference is `nadp2026`.

## What it holds

- `extract/places.csv`: for eight places and each year from 1985 to 2025 the pH of the rain and its sulfate in milligrams per litre. Each is the mean of a year, weighted with the amount of rain.
- `extract/map-ph.csv`: the pH in 1985 and in 2025 at points 40 km apart. `x_km` and `y_km` are the coordinates of the grid, an equal-area map with its middle at 96 degrees west and 23 degrees north.
- `extract/ions.csv`: eight ions in the rain at Hubbard Brook in 1985 and 2024, in milligrams per litre. The grids of magnesium, sodium and potassium are in micrograms, and we divided them by 1000.

## Uncertainty

- The grids are not measured at each point. The program measures at some hundred stations and fills the space between them by calculation. The value for a town is therefore calculated from the stations round it, and not measured in the town.
- In the west the stations stand far apart, and on high mountains few stand at all. There the grid is a rough one.
- The network says on its maps that the pH was measured in the laboratory. A sample can change a little on its way there.
- The charges of the ions at Hubbard Brook, with the hydrogen ions from the pH, close to 5 micromoles in a litre in 1985 and to 6 in 2024. We computed this. In 2024 the minus side is too small. Hydrogencarbonate and the acids of plants are not in the table.
- One bad year or one new station can move a value. A trend over many years is safer than one step.
- Two files of the pH have a fault, and we left their values out. The file of 2017 has a pH between 6.9 and 8.0 at all eight places, 1.7 to 2.2 above the years beside it. The file of 2022 has the numbers of 2020 again at five of the eight places. The two files of sulfate are good. We have not asked the network about it.
