"""P7, Chapter 8, fig:wal-data-goldman-of-1949. Nine waters: measured changes of the voltage against those of Goldman's equation."""

from _p7 import CATION, GREY, STRUT, measured, page
from _p7_08 import FIBRE, MADE_SEA, REST, SEA, TOP, WARM, goldman, names, table

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = []
for r in table("nine-solutions"):
    out = {"K": float(r["K_mmol_L"]), "Na": float(r["Na_mmol_L"]), "Cl": float(r["Cl_mmol_L"])}
    base = MADE_SEA if r["solution"] in "ABC" else SEA
    pair = [goldman(e, out, FIBRE, WARM) - goldman(e, base, FIBRE, WARM) for e in (REST, TOP)]
    ROWS.append((r["solution"], pair[0], -float(r["rest_change_mV"]), pair[1], -float(r["peak_change_mV"])))
assert [round(r[1], 1) for r in ROWS] == [-4.8, 2.1, 4.0, -0.9, -1.6, -2.5, -3.1, -0.1, -0.2]
assert [round(r[3], 1) for r in ROWS] == [0.5, -0.3, -0.5, -7.7, -16.0, -25.5, -37.9, 5.2, 9.9]
SIDE = {"D": 170, "E": 0, "F": 180, "G": 60, "H": 0, "I": 0, "C": -45, "A": 90, "B": 0}
SIDE_REST = {"A": 0, "B": 0, "C": 0, "D": 100, "E": -45, "F": 180, "G": -30, "H": -60, "I": 90}


@figure("p7-08-data-goldman-of-1949", size=(FULL, 3.2), kind="graph",
        alt="Two graphs of the measured change of the voltage against the computed one, each with a line where both are equal and nine dots with the letters A to "
            "I. Left, at rest, all dots lie near the line, between minus 5 and plus 4 millivolts. Right, at the top of the signal, E, F and G fall "
            "below the line; G is measured at minus 59 and computed at minus 38.")
def data(c):
    page(c, FULL, 3.2)
    for x0, (lo, hi), ticks, a, b, words, sides in ((1.2, (-6, 6), (-6, -3, 0, 3, 6), 1, 2, "at rest", SIDE_REST), (7.75, (-60, 20), (-60, -40, -20, 0, 20), 3, 4, "at the top of the signal", SIDE)):
        f = ph.Frame(c, (lo, hi), (lo, hi), box=(x0, 1.3, x0 + 5.2, 6.5))
        f.axes("", "", "", "", xticks=ticks, yticks=ticks, xat=lo, over=0.12)
        names(c, f, "computed change, mV", "measured change, mV" if x0 < 2 else "", down=0.85, up=0.65)
        c.segment(f(lo, lo), f(hi, hi), color=GREY, width=1.0)
        measured(c, [f(r[a], r[b]) for r in ROWS], CATION, 0.09)
        for r in ROWS:
            c.text(f(r[a], r[b]), STRUT + r[0], pos=sides[r[0]], gap=4)
        c.text((x0 + 2.6, 6.6), STRUT + words, pos="above", gap=0)
