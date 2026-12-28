"""M3, Chapter 5, fig:idx-lab-paper. The empty paper with powers of ten for the data lab, with the dot of steel."""

from _propmap import FULL, figure, page, paper, solids


@figure("m3-05-lab-map-of-your-own", size=(FULL, 3.6), kind="graph",
        alt="Empty paper with powers of ten on both sides, the density from 0.1 to 20 grams per cubic centimetre and the modulus from 0.5 to 1000 gigapascals. Only the dot of steel is there, at 7.86 and 200.")
def sheet(c):
    page(c, FULL, 3.6)
    at = paper(c, (1.7, 1.3, 12.8, 8.2), (0.1, 20), (0.5, 1000), "density in g/cm³", "modulus in GPa")
    solids(c, at, ("St",))
