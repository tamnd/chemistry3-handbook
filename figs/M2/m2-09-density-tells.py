"""Density of salt with calcium for two defects, with the cell of pure salt."""

from _m2_vac import *

NACL = (564.01, 22.990, 35.453)


@figure("m2-09-density-tells", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Density against the share of calcium from 0 to 2 percent. Both lines begin at 2.164 gram for each cubic centimetre. With chloride ions between the places the line rises to 2.203. With empty places for sodium it falls a little, to 2.159.")
def tells(c):
    page(c, FULL, 2.4)
    at = plot(c, 1.5, 1.25, 7.0, 3.9, (0, 2), (2.15, 2.21), [0, 0.5, 1, 1.5, 2], [2.15, 2.17, 2.19, 2.21], "calcium on sodium places, percent", "density in g/cm³", ywords=["2.15", "2.17", "2.19", "2.21"], below=0.85)
    for model, ink, rows, y in (("between", BLUE, ("chloride between", "the places"), 2.2045), ("empty", ROSE, ("empty places", "for sodium"), 2.1605)):
        curve(c, at, lambda x, m=model: density(*NACL, x / 100, 40.078, m), 0, 2, ink, 2.2, 2)
        x, q = at(2, y)
        for k, t in enumerate(rows):
            words(c, x + 0.25, q + 0.2 - 0.42 * k, t, "right", ink)
    c.circle(at(0, density(*NACL, 0, 40.078, "empty")), 0.09, fill="ink", color="ink")
    note(c, 13.45, 0.2, "computed, with the cell of pure salt")
