"""Q1, Chapter 13, fig:scf-ionize-water. The levels of water with the sign turned, and the measured prices."""
from _q1_13 import FULL, ONE, TOTAL, frame, page, rows

from chb.figlib import figure

MEASURED = (12.62, 14.82, 18.72, 32.4)


@figure("q1-13-problem-ionize-water", size=(FULL, 2.3), kind="graph",
        alt="Two rows of lines over a scale from 10 to 40 eV. Upper row, blue, the levels with the sign turned: 13.73, 15.72, 19.30 and 36.61. Lower row, black, measured: 12.62, 14.82, 18.72 and 32.4. A thin line joins each pair, and each blue line stands to the right of its black one.")
def prices(c):
    page(c, FULL, 2.3)
    levels = sorted(-float(r["level_ev"]) for r in rows("water.csv") if r["set"] == "cc-pvtz")[:4]
    assert [round(v, 2) for v in levels] == [13.73, 15.72, 19.30, 36.61]
    f = frame(c, (10, 40), (0, 1), (0.6, 1.0, 11.7, 5.6))
    f.axes("", "", xticks=range(10, 41, 5), yticks=(), over=0.2)
    c.text((12.2, 1.0), "eV", pos="right")
    for a, b in zip(levels, MEASURED, strict=True):
        c.segment(f(a, 0.68), f(a, 0.9), color=ONE, width=2.4)
        c.segment(f(b, 0.22), f(b, 0.44), color=TOTAL, width=2.4)
        c.segment(f(a, 0.67), f(b, 0.45), color="muted", width=0.8)
        c.text(f(a, 0.9), f"{a:.2f}", pos="above", gap=3, color=ONE, size="footnotesize", tick=True)
        c.text(f(b, 0.22), f"{b:.2f}" if b != 32.4 else "32.4", pos="below", gap=3, size="footnotesize", tick=True)
    c.text(f(23.5, 0.79), "levels, fixed orbitals", pos="right", color=ONE)
    c.text(f(23.5, 0.33), "measured", pos="right")
