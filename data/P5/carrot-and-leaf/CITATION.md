# Citation

The spectra belong to the collection PhotochemCAD 2, and Scott Prahl put them on open pages in 2017:

- Beta-carotene in hexane, measured by R.-C. A. Fuh in 1995: <https://omlc.org/spectra/PhotochemCAD/html/041.html>. The book reference is `omlccarotene2026`.
- Chlorophyll a in diethyl ether, measured by J. Li in 1997: <https://omlc.org/spectra/PhotochemCAD/html/123.html>, `omlcchlorophylla2026`.
- Chlorophyll b in diethyl ether, measured by M. Taniguchi in 2001: <https://omlc.org/spectra/PhotochemCAD/html/125.html>, `omlcchlorophyllb2026`.
- The collection: J. M. Dixon, M. Taniguchi, J. S. Lindsey, *PhotochemCAD 2*, Photochemistry and Photobiology 81, 2005, 212 to 213, `dixon2005`. We did not read this paper.

All pages were read on 2026-12-25.

## File

`extract/coefficients.csv` has the decadic molar coefficient of the three dyes in L/(mol cm), from 380 to 700 nm in steps of 2 nm. The files of the pages have a point at each quarter of a nanometre or at each nanometre. We took the value on the straight line between the two neighbours of each even wavelength and rounded it to a whole number.

## Uncertainty

The pages give none. Each curve was measured with an unknown amount of dye and then stretched, so that its top has the height of an older paper: 139,500 at 451 nm for beta-carotene, 111,700 at 427.8 nm for chlorophyll a, and 159,100 at 453 nm for chlorophyll b. An error of this height goes into all numbers of the curve and into each area. Other papers have other heights, and some percent of difference are normal. The coefficients hold for the dyes in these liquids and not for a leaf, where the dyes sit in proteins.
