# Citation

Three reports, read on 24 December 2026 at the NASA Technical Reports Server.

- World Meteorological Organization and others, *Atmospheric Ozone 1985*, volume I, Table 7-4 on pages 355 to 362: <https://ntrs.nasa.gov/citations/19870001179>. The book reference is `wmo1985` in `refs/wmo1985.yaml`.
- NOAA, NASA and U.S. Air Force, *U.S. Standard Atmosphere, 1976*, Table 18 on page 38: <https://ntrs.nasa.gov/citations/19770009539>. The book reference is `noaa1976`.
- W. B. DeMore and others, *Chemical Kinetics and Photochemical Data for Use in Stratospheric Modeling*, JPL Publication 97-4 (1997), Tables 1 and 2: <https://ntrs.nasa.gov/citations/19970037557>. The book reference is `demore1997`.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/light.csv` | 158 intervals of wavelength from 175 to 852 nm. For each: the photons of sunlight that reach the top of the air, for each square centimetre and second, and how large a molecule looks to this light: the cross section of air for scattering, of oxygen, and of ozone at 203 K and at 273 K, in square centimetres |
| `extract/profile.csv` | how many molecules of ozone stand in a cubic metre at each height, for a mean day at middle latitudes. The first typing |
| `typed-again/profile.csv` | the same table, typed a second time |
| `extract/rates.csv` | six rate constants: k = A exp(-E/(R T)), and for the reaction with a third partner k = A (T/300 K)^-n |

For oxygen below 200 nm the table of the report gives the smooth part of the absorption. The narrow bands of oxygen there (Schumann-Runge bands) are in another table and are left out here. Below about 60 km the smooth part makes most of the oxygen atoms.

## Uncertainty

- Sunlight: the report of 1985 gives 10 to 15 percent from 175 to 210 nm and about 10 percent or better above that.
- The rate constants at 298 K: the report gives a factor for each of them, between 1.1 and 1.2 for most. In the cold the uncertainty is larger.
- The ozone of a mean day: the table gives a spread of the days of 14 to 21 percent between 20 and 30 km and of 48 to 109 percent between 10 and 16 km.
- The report JPL 97-4 is from 1997, and its series went on. We did not compare its numbers with the newest ones.
