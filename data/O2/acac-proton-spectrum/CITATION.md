# Citation

Two open sources, taken on 24 December 2026.

1. Biological Magnetic Resonance Data Bank (BMRB), <https://bmrb.io>, record bmse000944, ethyl 3-oxobutanoate (100 mM, CDCl3, 298 K, 500 MHz). Depositors: Francisca Jofre, Mark Anderson, John Markley, 2012-04-13, <https://doi.org/10.13018/BMSE000944>. The reference of the book is `bmrb2026`.
2. Wikimedia Commons, file `1H-300-acac.png` by the user Hugo, 17 December 2020, <https://commons.wikimedia.org/wiki/File:1H-300-acac.png>: a proton spectrum of pentane-2,4-dione at 300 MHz. The page does not name the solvent. The reference of the book is `commonsacac2020`.

## Files

- `extract/tube-one-areas.csv`: the areas of seven lines of the first record. `fetch.py` sums the points of the raw file `1r` between two shifts, above the mean of the first and the last 40 points, and sets the area of the keto CH2 to 2.
- `extract/tube-one-trace.csv`: the same spectrum in steps of 0.004 ppm. The tallest step is 1.
- `extract/tube-two-heights.csv`: the places and the heights of the lines in the picture. We read them by hand from the pixels, in units of our own. The line at 15.27 ppm has a place and no height, because it is low and wide. `fetch.py` cannot make this table again; it only checks what the book computes from it.

## Uncertainty

- The areas of the first tube are no exact count. The keto CH3 has 2.79 in place of 3, and the CH3 of the ethyl group has 3.46 in place of 3.
- The record names "Ethyl acetoacetate sodium salt" as the product that went into the tube. The lines are those of the free ester with its two forms, and no line of the salt is seen. We do not know how this came about.
- The heights of the second tube are not areas. The two ways to a share give 86 % and 72 %. We could read a height to about one unit.
- Nobody else has checked our reading of the picture.
