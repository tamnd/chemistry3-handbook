# Citation

U.S. Geological Survey, *Historical Statistics for Mineral and Material Commodities in the United States*, Data Series 140, <https://pubs.usgs.gov/publication/ds140>. The rows were read on 2026-12-28 from an open copy of its tables, <https://github.com/datasets/us-mineral-statistics>.

The book reference is `usgsds140` in `refs/`.

## What it is

How much of six materials the world made or mined in each year from 1950 to 2022: ammonia, phosphate rock, potash, salt, soda ash and sulfur. It is the source of the graph "Fifty years of tonnes" in Chapter 2 of volume T4, "Feedstocks and the Product Tree".

## Files

| File | What it holds |
| --- | --- |
| `extract/world.csv` | Year; ammonia in tonnes of nitrogen, phosphate rock in tonnes of rock, potash in tonnes of K₂O, salt in tonnes, soda ash in tonnes, sulfur in tonnes of sulfur |

## What to know before you use it

- Ammonia is counted by its nitrogen. One tonne of nitrogen is in 1.216 tonnes of ammonia.
- Soda ash begins in 1955, and salt ends in 2021. An empty cell means that the source has no number.
- The series of sulfur jumps from 31 to 42 million tonnes between 1969 and 1970. From 1970 on more kinds of sulfur were counted. The graph of the chapter begins in 1970.
- Phosphate rock is counted as rock, and the phosphate in it differs from mine to mine.
- There is no open series of the same kind for ethene, methanol or chlorine that we found. So these three are not in the table.

## Uncertainty

- The source gives no error for a number. It gives two or three figures that count. The last years are estimates, and later editions change them.
- The sums rest on reports from many countries. A country that reports late or not at all is estimated.

## Who has read the numbers

A program copied them from the open copy, and `fetch.py` compares every cell with it. Nobody has compared the copy with the workbooks of the survey.
