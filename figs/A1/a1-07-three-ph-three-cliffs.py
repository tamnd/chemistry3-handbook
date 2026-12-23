"""A1, Chapter 7, fig:edt-three-cliffs. The same calcium at three pH values (still picture of cliff-by-constant)."""

from _a1_07 import ANALYTE, INDICATOR, PRODUCT, STRUT, curve, draw, graph, logk, page, pm

from chb.figlib import FULL, figure

ROWS = ((10, ANALYTE, "solid", "3.4"), (7, PRODUCT, "dashed", "0.7"), (5, INDICATOR, "dash dot", "0.02"))
for ph, _, _, jump in ROWS:
    k = logk("Ca", ph)
    assert f"{pm(12.6, k) - pm(12.4, k):.{len(jump) - 2}f}" == jump


@figure("a1-07-three-ph-three-cliffs", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="pCa against the volume of EDTA at pH 10, 7 and 5. All curves start at 2.6 and lie on each other up to 11 mL at pH 10 and 7. The jump at 12.50 mL is 3.4 units at pH 10, 0.7 at pH 7 and 0.02 at pH 5. "
            "At 25 mL they stand at 10.25, 7.39 and 4.26.")
def cliffs(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 25), (2, 11), (1.0, 1.1, 9.7, 6.0), range(0, 26, 5), range(2, 12), x="volume of EDTA in mL", y="pCa")
    for ph, colour, dash, jump in ROWS:
        k = logk("Ca", ph)
        draw(c, f, curve(k), colour, 2.4, dash)
        y = f(0, pm(25, k))[1]
        c.text((9.95, y + 0.25), STRUT + f"pH {ph}", pos="right", gap=0, color=colour)
        c.text((9.95, y - 0.25), STRUT + f"jump of {jump}", pos="right", gap=0, color=colour)
    c.text((f(6, 0)[0], f(0, 4.4)[1]), STRUT + "one curve", color="mutedtext")
