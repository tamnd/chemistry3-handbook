"""P4, Chapter 12, fig:cro-check-salt. Three invented reactions of ions: products +2, -1 and -3."""

from _p4_12 import FULL, frame, page, salt

from chb.figlib import figure

LINES = (("1", 2), ("2", -1), ("3", -3))


@figure("p4-12-check-salt", size=(FULL, 2.9), kind="graph",
        alt="Three straight lines with rings from one point at zero. At 0.2 on the lower axis line 1 stands at 0.41, line 2 at minus 0.20 and line 3 at minus "
            "0.61.")
def check(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 0.25), (-0.8, 0.6), (1.9, 1.1, 11.7, 6.6))
    ys = (-0.8, -0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6)
    f.axes(r"\frac{\sqrt{I}}{1+\sqrt{I}}", r"\lg(k/k_0)", "", "", xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25), yticks=ys, yticklabels=[f"{y:g}" for y in ys])
    for name, z in LINES:
        f.curve(((0, 0.24), (0, 1.02 * z * 0.24)), color="ink", width=1.6)
        for i in (0.002, 0.01, 0.025, 0.05, 0.09):
            f.point(salt(i), 1.02 * z * salt(i), hollow=True, r=2.5)
        c.text(tuple(f(0.24, 1.02 * z * 0.24) + (0.25, 0)), name, pos="right", gap=0, size="large")
    assert [round(1.02 * z * 0.2, 2) for _, z in LINES] == [0.41, -0.20, -0.61]
