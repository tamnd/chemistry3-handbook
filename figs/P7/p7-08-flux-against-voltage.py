"""P7, Chapter 8, fig:wal-flux-against-voltage. The outward flux of potassium, of sodium and their sum against the voltage."""

from _p7 import CATION, GREY, STRUT, page
from _p7_08 import CELL_IN, CELL_OUT, MARK, balance, flux, goldman, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

EASE = 0.01


def flows(mv):
    return flux(1, CELL_IN["K"], CELL_OUT["K"], mv), flux(EASE, CELL_IN["Na"], CELL_OUT["Na"], mv)


ZERO = goldman((1, EASE, 0))
assert round(ZERO, 1) == -77.8 and abs(sum(flows(ZERO))) < 1e-9 and [round(v, 2) for v in flows(ZERO)] == [4.44, -4.44]
assert abs(flows(balance(4, 100))[0]) < 1e-9


@figure("p7-08-flux-against-voltage", size=(FULL, 3.1), kind="graph",
        alt="The flux out of the cell against the voltage from minus 110 to minus 40 millivolts. The line of potassium rises and crosses zero at minus 86. The "
            "line of sodium is almost flat and stays below zero, near minus 4. The sum of both crosses zero at minus 78. There an arrow up to the "
            "potassium line and an arrow down to the sodium line have the same length.")
def against(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (-110, -40), (-12, 24), box=(1.4, 1.3, 9.9, 6.6))
    f.axes("", "", "", "", xticks=(-100, -80, -60, -40), yticks=(-10, 0, 10, 20), xat=-12, over=0.12)
    names(c, f, "inside minus outside, mV", "flux out of the cell", down=0.85, up=0.2)
    c.segment(f(-110, 0), f(-40, 0), color=GREY, width=0.8)
    xs = [-110 + 0.35 * k for k in range(201)]
    keep = [x for x in xs if flows(x)[0] <= 24]
    f.curve((keep, [flows(x)[0] for x in keep]), color=CATION, width=1.8)
    f.curve((xs, [flows(x)[1] for x in xs]), color=CATION, width=1.8, dash="dashed")
    keep = [x for x in xs if -12 <= sum(flows(x)) <= 24]
    f.curve((keep, [sum(flows(x)) for x in keep]), color="ink", width=2.4)
    for v in flows(ZERO):
        c.arrow(f(ZERO, 0), f(ZERO, v), color=CATION, width=1.2)
    c.circle(f(ZERO, 0), 0.1, color="ink", width=0.8, fill="ink", layer=MARK)
    c.text(f(-76.5, -1.6), r"$-78$", pos="right", gap=3)
    for y, words, dash, col, w in ((5.9, "potassium", "solid", CATION, 1.8), (5.2, "sodium", "dashed", CATION, 1.8), (4.5, "sum of both", "solid", "ink", 2.4)):
        c.segment((10.2, y), (10.85, y), color=col, width=w, dash=dash)
        c.text((11.0, y), STRUT + words, pos="right", gap=0)
    for y, words in ((3.3, "Above zero:"), (2.85, "out of the cell."), (2.2, "Below zero:"), (1.75, "into the cell.")):
        c.text((10.2, y), STRUT + words, pos="right", gap=0, color="mutedtext")
