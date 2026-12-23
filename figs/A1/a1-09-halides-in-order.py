"""A1, Chapter 9, fig:grv-halides. Iodide, bromide and chloride in one flask, titrated with silver: three stairs."""

from _a1_09 import ANALYTE, STRUT, TITRANT, page, silver_curve

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.9
ENDS = (25.0, 50.0, 75.0)


def pag(v):
    return silver_curve(v, 50.0, 0.1000, {"I": 0.0500, "Br": 0.0500, "Cl": 0.0500})


assert [round(pag(v), 2) for v in (24.9, 25.1, 49.0, 62.5, 75.0, 80.0)] == [12.20, 10.79, 9.27, 7.79, 4.87, 2.41]


@figure("a1-09-halides-in-order", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve of pAg against the volume of silver nitrate with three steps down. From 0 to 25 millilitres iodide falls, pAg is above 12. From 25 to 50 bromide falls, pAg is near 10. From 50 to 75 chloride "
            "falls, pAg is near 8. After 75 pAg is near 2.")
def stairs(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 100), (0, 16), box=(1.0, 1.1, 12.9, 6.6))
    f.axes("", "", "", "", xticks=(0, 25, 50, 75, 100), yticks=(0, 4, 8, 12, 16), grid=True)
    c.text((1.1, 7.0), STRUT + "pAg", pos="right", color="mutedtext")
    c.text((7.0, 0.3), STRUT + "silver nitrate, 0.100 mol/L, in mL", color="mutedtext")
    vs = sorted({0.3 + 0.25 * k for k in range(399)} | {e + 0.02 * k for e in ENDS for k in range(-50, 51)})
    c.path([f(v, pag(v)) for v in vs], color=TITRANT, width=1.9)
    for v, y, t in ((12.5, 14.6, "iodide falls"), (37.5, 11.4, "bromide falls"), (62.5, 9.0, "chloride falls"), (88, 3.2, "silver is left over")):
        c.text(f(v, y), STRUT + t, color=ANALYTE if v < 80 else TITRANT)
