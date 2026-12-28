"""T2, Chapter 5, fig:cnv-check-same-number. Pipe P with water and pipe Q with air lie on the same point of the curve for friction."""

from _t2 import GREY, MOLECULES, WATER, hatch, words
from _t2_05 import AIR, BACK, MARK, NU, PIPE, RE_PIPE, SPEED, logs, page, rect, stream

from chb.figlib import FULL, figure

WIND = RE_PIPE * AIR["eta"] / AIR["rho"] / PIPE
assert round(SPEED * PIPE / NU, -2) == 20000 and round(WIND) == 12


@figure("t2-05-check-same-number", size=(FULL, 2.6), kind="graph",
        alt="On the left two pipes of 25 millimetres: P with water at 0.8 metres per second and Q with air at 12 metres per second. On "
            "the right the falling curve of the friction factor with one point, which has the names P and Q.")
def views(c):
    page(c, FULL, 2.6)
    for name, y, ink, speed, long in (("P", 4.6, WATER, "water, 0.80 m/s", 1.0), ("Q", 2.0, MOLECULES, "air, 12 m/s", 3.6)):
        rect(c, 1.0, y - 0.6, 5.9, y + 0.6, colour=None, fill=ink, k=0.88, width=0, layer=BACK)
        hatch(c, 1.0, y + 0.6, 5.9, y + 0.8)
        hatch(c, 1.0, y - 0.8, 5.9, y - 0.6)
        stream(c, (1.4, y - 0.1), (1.4 + long, y - 0.1), colour=ink, width=2.0)
        words(c, 0.5, y, name)
        words(c, 3.6, y + 0.32, speed, colour=ink)
    words(c, 3.45, 0.45, "both pipes are 25 mm wide", colour="mutedtext")
    names = {-2: "0.01", -1: "0.1"}
    g = logs(c, (8.2, 1.5, 12.8, 5.5), (2.6, 5.4), (-2.1, -0.7), "Reynolds number", "friction factor $f$", yword=lambda k: names[k])
    c.path([g(400, 0.16), g(2100, 64 / 2100)], color=GREY, width=1.8)
    c.path([g(10 ** (3.6 + 0.045 * k), 0.316 * 10 ** (-0.25 * (3.6 + 0.045 * k))) for k in range(41)], color=GREY, width=1.8)
    c.circle(g(2e4, 0.0266), 0.12, fill="ink", color="ink", width=0.6, layer=MARK)
    words(c, g(2e4, 1)[0] + 0.1, g(1, 0.052)[1], "P and Q")
