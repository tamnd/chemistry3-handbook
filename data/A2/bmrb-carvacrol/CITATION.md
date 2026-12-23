# Citation

Biological Magnetic Resonance Data Bank (BMRB), <https://bmrb.io>, one record of its metabolomics part, taken on 23 December 2026. The reference of the book is `bmrb2026`; the paper on the data bank is Hoch and colleagues, *Nucleic Acids Research* 51, D368 to D376 (2023), <https://doi.org/10.1093/nar/gkac1050>.

## Record

| Record | Substance | Solvent | Instrument | Depositors | Date | DOI |
| --- | --- | --- | --- | --- | --- | --- |
| 001154 | carvacrol, 100 mM, 298 K | CDCl3 | Bruker, 500 MHz | Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson, John Markley | 2016-02-16 | <https://doi.org/10.13018/BMSE001154> |

## Files

The raw HMBC map is the processed file `2rr` of the record, with the scales in `procs` and `proc2s`. A height here is the height in the file divided by the noise of the map, without its sign. The noise is 1.4826 times the median distance of the points from their median.

- `extract/axes.csv`: the first shift and the step of the rows and columns of the map.
- `extract/cells-hmbc.csv`: the points of the map that lie above 150 times the noise. The limit is ours.
- `extract/spots.csv`: for each proton signal and each carbon line the largest height in a small window around the place where a spot would be. Letters go from left to right through the spectrum, as in the book.
- `extract/lines.csv`: the line lists of the record for the proton, the carbon, the DEPT90 and the HSQC, as they stand there.
- `extract/trace.csv`: the proton spectrum in steps of 0.002 ppm. The tallest step is 1.

## Uncertainty

The record gives no uncertainty for a shift or for a height. What we saw when we made the tables:

- A row of the map is 0.23 ppm of carbon wide and a column 0.006 ppm of proton.
- The heights of spots cannot be compared like areas. They depend on the coupling, on the width of a signal and on the waiting times of the measurement.
- The record has no list of spots for the HMBC map. We read them from the file ourselves, and nobody else has checked our reading.
- Under the CH3 signal at 2.21 ppm the map has weak spots at 148.4 and 113.0 ppm (498 and 344 times the noise). In the structure the carbon atom at 113.0 is four bonds away from these hydrogen atoms, and the one at 148.4 five. The three spots of two and three bonds are 15 to 24 times taller.
