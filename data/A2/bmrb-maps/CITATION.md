# Citation

Biological Magnetic Resonance Data Bank (BMRB), <https://bmrb.io>, two records of its metabolomics part, taken on 23 December 2026. The reference of the book is `bmrb2026`; the paper on the data bank is Hoch and colleagues, *Nucleic Acids Research* 51, D368 to D376 (2023), <https://doi.org/10.1093/nar/gkac1050>.

## Records

| Record | Substance | Solvent | Instrument | Depositors | Date | DOI |
| --- | --- | --- | --- | --- | --- | --- |
| 001138 | linalool, 100 mM | CDCl3 | Bruker Avance III, 500 MHz | Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson, John Markley | 2016-02-17 | <https://doi.org/10.13018/BMSE001138> |
| 000597 | vanillin, saturated | DMSO | Bruker DMX, 500 MHz | Francisca Jofre, Mark Anderson, John Markley | 2009-03-04 | <https://doi.org/10.13018/BMSE000597> |

## Files

The raw maps are the processed files `2rr` of the records, with the scales in `procs` and `proc2s`. A height here is the height in the file divided by the noise of that map, without its sign. The noise is 1.4826 times the median distance of the points from their median.

- `extract/axes.csv`: the first shift and the step of the rows and columns of each map.
- `extract/cells-NAME.csv`: the points of a map that lie above a limit. The limit is 12 times the noise for the HMBC maps and the HSQC map of linalool, 25 for the HSQC map of vanillin and 600 for the COSY map. The limits are ours. `cells-1138-cosy-twins.csv` keeps from each pair of points on the two sides of the diagonal the smaller height, with a limit of 250.
- `extract/spots.csv`: for each proton signal and each carbon line (or second proton signal) the largest height in a small window around the place where a spot would be. Letters go from left to right through the spectrum, as in the book.
- `extract/lines.csv`: the line lists of the two records, as they stand there.
- `extract/cuts-1138.csv`: two cuts down through the HMBC map of linalool, at 1.284 ppm, where the tall CH3 signal stands, and at 0.95 ppm, where no signal is.
- `extract/trace-1138.csv`: the proton spectrum of linalool in steps of 0.002 ppm. The tallest step is 1.

## Uncertainty

The records give no uncertainty for a shift or for a height. What we saw when we made the tables:

- The rows of the maps are wide: 0.16 ppm of carbon in the HSQC map of linalool, 0.22 ppm in its HMBC map and 0.43 ppm in the HMBC map of vanillin. Two carbon lines that are closer than two rows cannot be told apart.
- The heights of spots cannot be compared like areas. They depend on the coupling, on the width of a signal and on the waiting times of the measurement.
- The COSY map of linalool has a row of false points at 4.62 ppm, the middle of the spectrum, and stripes above and below the tall CH3 signals. The HMBC map has a stripe at 1.28 ppm with false points up to about 90 times the noise.
- In the HMBC map of linalool the CH3 signals at 1.69 and 1.61 ppm have weak spots at 42 ppm (172 and 120 times the noise). In the structure this carbon is five bonds away. We have no explanation for them.
- Record 000597 lists only two spots for the HMBC map. We read the others from the file ourselves, and nobody else has checked our reading. The table of assigned shifts of this record lies 0.36 ppm above its list of carbon peaks; we use the list of peaks.
- The COSY file of record 000597 (folder `HH_COSY`) has an axis down that is stretched. The signals at 3.84, 6.96 and 9.77 ppm stand on it at 3.41, 7.70 and 11.56 ppm, a factor of 1.374. So this data set has no table of it, and `fetch.py` does not get it. The book takes one fact from the file, read by us after we had taken the stretch out: a pair of spots joins 7.42 with 6.96 ppm. The column at 6.96 has a spot at 8.33 in the file, which is 7.42 (3356 times the noise), and the column at 7.42 has one at 7.70, which is 6.96 (2091 times). Nobody else has checked this reading.
- The COSY map of linalool has marks on both sides of the diagonal that the structure does not explain: 1.28 with 1.61 and with 1.69 ppm (1488 and 1287 times the noise), 1.69 with 2.03 (1430) and 2.03 with 5.20 (547). They may be the crossing feet of tall signals. We have not proved it.
