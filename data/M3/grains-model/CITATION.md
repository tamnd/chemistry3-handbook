# Citation

**Invented.** Nobody measured these numbers, and no such piece exists. A program made the pattern, and we chose the masses and sizes of the blocks by hand. Cite the set as "invented numbers, Chemistry 3.0, data set grains-model". Do not use it as evidence about a real solid. The source is the program `fetch.py` in this folder of https://github.com/tamnd/chemistry3-handbook, and `SHA256SUMS` has its checksum.

## What it is

The numbers of the two labs of Chapter 2 of M3, `lab:spo-count-on-a-grid` and `lab:spo-pores-from-density`.

- `extract/starts.csv`: the 60 starts of the pattern in a square with an edge of 20 steps, and whether the grain is dark (1) or not (0). The grain of a start is all that lies nearer to it than to any other start. The dark share of the area is 0.3103.
- `extract/nets.csv`: three places of a net of 100 points, two steps apart, and the hits on dark that the program counted.
- `extract/blocks.csv`: mass, three sizes and taken-up water of six blocks, with the density and the porosity that follow. Block E has a wrong size on purpose, so its porosity is negative. The density of alumina without pores, 3.987 g/cm³, is not invented: it is from the encyclopedia page on aluminium oxide (https://en.wikipedia.org/wiki/Aluminium_oxide, `wikipediaaluminiumoxide2026` in `refs/`), read on 2026-12-28.

## Uncertainty

The dark share is exact for this pattern. The pattern has 60 grains, so it says little about any other cut of the same solid. A computer pattern from starts has straight borders and no holes, and the grains of a real metal are more unequal. The sizes of the blocks are meant as read to 0.1 mm.
