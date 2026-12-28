# Citation

Three sources stand in this folder.

- NASA, *Planetary Fact Sheet* and the sheets of Mercury, Venus, the Earth, the Moon and Mars, <https://nssdc.gsfc.nasa.gov/planetary/factsheet/>, read on 2026-12-28. In the references of the book it is `nasaplanets2026`.
- P. A. Sossi, R. C. Hin, T. Kleine, A. Morbidelli and F. Nimmo, *Physicochemical Controls on the Compositions of the Earth and Planets*, Space Science Reviews 221, 118, 2025, <https://doi.org/10.1007/s11214-025-01243-w>, Tables 1 and 4. The recipe of the whole Earth in Table 4 is that of Fischer and McDonough (2025), as the paper says. In the references of the book it is `sossi2025`.
- Pages of the English Wikipedia, read on 2026-12-28: *Moment of inertia factor*, *Mercury (planet)*, *Earth's outer core*, *Internal structure of the Moon*, *Mars*.

## Files

| File | What it holds |
| --- | --- |
| `extract/sheets.csv` | Mass, mean radius and mean density of five bodies, from the sheets of NASA. |
| `extract/cores.csv` | The share of the core in the mass, the FeO of the mantle in percent and the share of iron in the whole body, for six bodies, each with its uncertainty, from Table 1 of the paper. |
| `extract/whole-earth.csv` | Seven elements of the whole Earth in percent by mass, from Table 4 of the paper. |
| `extract/turning.csv` | The turning number (moment of inertia factor) and the radius of the core, from the encyclopedia. |
| `extract/airs.csv` | Sunlight, albedo, black body temperature, mean temperature of the ground, gravity, speed to leave, pressure, mass of the air, mean molar mass and the main gases of five bodies, from the sheets of NASA. An empty cell means that there is no such number or that the sheet does not give one. |

## Uncertainty

- The mass and the radius of a planet are known to four digits and more. This cannot be said of anything that concerns its core.
- The paper gives an uncertainty for the share of the core and for the iron of each body. For the Earth it gives none. Its two tables have two values for the iron of the whole Earth, 32.68 and 33.5 percent.
- The central values of Mars do not fit together: they would give a core with 104 percent iron. Inside of the uncertainties they do.
- The core of Venus has no radius here. The turning number of Venus is too uncertain for one.
- The sheet of Mars still has an older radius for its core, 1830 km, and says in a note that newer results are smaller.
- The black body temperatures of the sheets differ from the sum with sunlight and albedo by up to 1.1 K, for the Earth. The sheets do not say how they were computed.
- The pressure of Mars goes from 4.0 to 8.7 millibar with the seasons. The file holds the value at the mean radius, 6.36. The gases of the Earth are those of dry air.
- The pressure of the Earth gives 5.27 × 10¹⁸ kg of air and the sheet has 5.1. Land stands higher than the sea, so the mean pressure at the ground is lower than at the shore.
