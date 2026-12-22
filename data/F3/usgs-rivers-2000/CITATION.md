# Citation

T. B. Coplen and C. Kendall, *Stable Hydrogen and Oxygen Isotope Ratios for Selected Sites of the U.S. Geological Survey's NASQAN and Benchmark Surface-water Networks*, U.S. Geological Survey Open-File Report 00-160, 2000, <https://doi.org/10.3133/ofr00160>. The data are the file <https://pubs.usgs.gov/of/2000/ofr00-160/nbdata_updated.xlsx>, version of 15 September 2014, in which 125 wrong dates were corrected.

## Files

| File | What it holds |
| --- | --- |
| `extract/stations.csv` | the 391 places on rivers, with the name, the state, the latitude north and the longitude west in degrees, and the altitude in feet |
| `extract/samples.csv` | 4795 samples of water with the date, the delta of deuterium and the delta of oxygen-18 in permil against the water standard VSMOW |

`fetch.py --write` makes both from the file of the source. No number was typed. A cell that is empty in the source is `nan`; 4791 samples have a value for hydrogen.

## Uncertainty

- The report gives an uncertainty of two standard deviations: 2 permil for hydrogen and 0.2 permil for oxygen.
- Four samples stand far from the line on which the rain and the rivers of the earth lie, by more than 40 permil in hydrogen. The report does not explain them. They stay as they are; we do not know if they are errors of typing or real water.
- A river changes through the year. A place with few samples has a mean that depends on the months in which they were taken.
- A river at a station carries water from all the land above it, so the value belongs to the whole basin and not to the place.
