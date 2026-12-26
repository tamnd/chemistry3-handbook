"""P7, Chapter 10, fig:duk-check-fold-it. Five moments and five places, for question 1. The answers are in solutions.md."""

from _p7 import STRUT, page
from _p7_10 import MARK, draw, duck, moment, names, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()
AT = [moment(CURVE, N, -100), moment(CURVE, N, 28.5), N, moment(CURVE, N, 100, True), moment(CURVE, N, -29.7, True)]
LETTERS = "CEADB"
SIDE = {"A": "right", "B": "below", "C": "above", "D": "below", "E": "above"}


@figure("p7-10-check-fold-it", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of one scan. Left, the current against the time from 0 to 8 seconds with five numbered points: 1 at 1.0 second, before the climb; 2 at the peak, 2.3 seconds; 3 at 4 seconds; 4 at 5 seconds; "
            "5 at the lowest point, 6.3 seconds. Right, the folded curve with five points that have the letters A to E.")
def fold(c):
    page(c, FULL, 3.0)
    curve = [(x, 1000 * y) for x, y in CURVE]
    ts = [8 * (k + 0.5) / len(curve) for k in range(len(curve))]
    g = ph.Frame(c, (0, 8), (-230, 270), box=(1.35, 1.25, 6.15, 6.3))
    g.axes("", "", "", "", xticks=(0, 2, 4, 6, 8), yticks=(-200, -100, 0, 100, 200), over=0.12)
    names(c, g, "time, s", r"µA/cm$^2$", down=0.85, up=0.2)
    zero(c, g)
    g.curve((ts, [p[1] for p in curve]), color="accent", width=2.1)
    f = ph.Frame(c, (-200, 200), (-230, 270), box=(7.7, 1.25, 12.5, 6.3))
    f.axes("", "", "", "", xticks=(-200, 0, 200), yticks=(-200, -100, 0, 100, 200), over=0.12)
    names(c, f, "potential past the middle, mV", r"µA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    draw(c, f, curve, N)
    for k, (i, letter) in enumerate(zip(AT, LETTERS, strict=True), 1):
        i = min(i, len(curve)) - 1
        for p, name, pos in ((g(ts[i], curve[i][1]), str(k), "below" if k == 5 else "above" if k == 1 else 45), (f(*curve[i]), letter, SIDE[letter])):
            c.circle(p, 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
            c.text(p, name, pos=pos, gap=5)
