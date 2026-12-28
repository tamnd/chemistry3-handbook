# Citation

**Invented.** Nobody measured these numbers, and no such piece of alumina exists. A program made the four pictures. Cite the set as "invented pictures, Chemistry 3.0, data set four-routes-model". Do not use it as evidence about a real solid. The source is the program `fetch.py` in this folder of https://github.com/tamnd/chemistry3-handbook, and `SHA256SUMS` has its checksum.

## What it is

The four pictures of the lab `lab:rte-four-routes` in Chapter 11 of M3. Each is a field of 60 µm by 32 µm.

- `extract/starts.csv`: the starts of the grains, in micrometres from the lower left corner. The grain of a start is all that lies nearer to it than to any other start. Picture B has one start, because it is one crystal.
- `extract/pores.csv`: the pores as ovals, with the middle, half the width and half the height.
- `extract/counts.csv`: what the program counts: the borders on two level lines (at 10 µm and 21 µm), the borders on five upright lines (at 10, 20, 30, 40 and 50 µm), the points of a net of 100 that lie on pores, and the true share of the pores. A pore between two grains counts as one border.

## Uncertainty

The counts are exact for these pictures. We chose the forms so that each picture shows the signs of one route, and we chose them strong. In a real solid the signs are mixed, and one field says little about a whole piece. In picture D two rows of the net lie on two rows of pores. That is on purpose: there the count of points is three times too high.
