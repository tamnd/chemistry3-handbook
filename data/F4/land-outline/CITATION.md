# Citation

Natural Earth, "Land", 1:110m physical vectors, https://www.naturalearthdata.com/, read on 2026-12-23 from the project's own repository, https://github.com/nvkelso/natural-earth-vector, file `geojson/ne_110m_land.geojson`.

## File

`extract/land.csv` is the outline of the land for small world maps, in degrees.

| Column | What it holds |
| --- | --- |
| `ring` | the number of a closed line. Its last point is its first point |
| `lon` | the longitude in degrees, east is positive |
| `lat` | the latitude in degrees, north is positive |

## How it was made

`fetch.py` rounds each point to a tenth of a degree, leaves out Antarctica and all land smaller than 12 square degrees, and takes out each point that is less than one degree away from a straight line through its neighbours. 27 lines with 607 points are left.

## Uncertainty

The outline is for the eye only. Many islands are missing, a coast can be a degree away from its true place, and there are no borders of countries.
