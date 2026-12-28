# Citation

- J. A. Ober, *Materials Flow of Sulfur*, U.S. Geological Survey Open-File Report 02-298, 2002. doi:[10.3133/ofr02298](https://doi.org/10.3133/ofr02298), <https://pubs.usgs.gov/of/2002/of02-298/>
- U.S. Geological Survey, *Historical Statistics for Mineral and Material Commodities in the United States*, Data Series 140, <https://pubs.usgs.gov/publication/ds140>. The rows for sulfur were read from an open copy, <https://github.com/datasets/us-mineral-statistics>.

The book references are `ober2002` and `usgsds140` in `refs/`.

## What it is

The numbers behind the data lab of Chapter 6 of volume T4, "Sulfuric Acid": how much sulfur the United States took from mines in each year of the 20th century, how much was taken out of oil and gas, and how much sulfur of all kinds the world made.

## Files

| File | What it holds |
| --- | --- |
| `extract/mined-and-recovered.csv` | Year; sulfur from mines and sulfur recovered from oil and gas in the United States, in million tonnes; and for each value the word `point` or `line` |
| `extract/world.csv` | Year; sulfur of the world in all forms and sulfur of the United States in all forms, in tonnes of sulfur, 1900 to 2022 |

## Uncertainty

- The report prints the two series as charts and not as tables. The charts are made of straight lines, and a program read the ends of these lines from the PDF. The scale was set with the marks of the axes. The reading is good to about 0.03 million tonnes.
- `line` says that the chart has no point for this year, because it lies on a straight line between its neighbours. The value was computed from them. This is so for a few years only, and 1979 is one of them.
- The report says in words that the mines reached more than 8 million tonnes in 1974 and that recovered sulfur passed them for the first time in 1982. Both agree with our reading.
- Recovered sulfur was counted from 1938 on. The first values are so small that the chart shows zero.
- The sum of the two is less than all sulfur of the country, because the acid of the metal works and pyrites are not in it.
- The series of the world jumps between 1969 and 1970 from 31 to 42 million tonnes. From 1970 on more kinds of sulfur were counted. So it cannot be read as one curve.

## Who has read the numbers

A program read them, and nobody has compared the points with the printed charts by eye. `fetch.py` reads the charts again and finds the same.
