"""T2, Chapter 5, fig:cnv-eddies-to-molecules. From the blade of the stirrer to the smallest eddy and to the sugar."""

from _t2 import GREY, MOLECULES, STILL, SUGAR, WATER, words
from _t2_05 import NU, SMALL, eddy, math, page, random, tank

from chb.figlib import FULL, figure

END = (NU**3 / SMALL["power"]) ** 0.25                              # m; the power in W for 1 kg
assert int(1e6 * END + 0.5) == 43


@figure("t2-05-eddies-to-molecules", size=(FULL, 3.0), kind="particles",
        alt="From the left to the right: a tank with a stirrer, large curls, smaller curls, the smallest curls, and at the end dots of "
            "sugar that walk by chance. A ruler below goes from 1 centimetre to 10 micrometres.")
def views(c):
    page(c, FULL, 3.0)
    at = lambda m: 1.0 + 11.6 * (-1 - math.log10(m)) / 4.2                                         # noqa: E731
    y = 1.55
    c.arrow((0.6, y), (13.1, y), color="ink", width=0.9)
    for m, name in ((1e-1, "10 cm"), (1e-2, "1 cm"), (1e-3, "1 mm"), (1e-4, "0.1 mm"), (1e-5, "10 µm")):
        c.segment((at(m), y - 0.1), (at(m), y + 0.1), color="ink", width=0.8)
        words(c, at(m), y - 0.42, name)
    tank(c, 0.55, 3.0, 1.7)
    eddy(c, 3.6, 4.0, 0.95, start=1, width=1.8)
    for x, z, r, t in ((5.35, 4.65, 0.45, 1), (5.75, 3.55, 0.42, -1), (6.6, 4.4, 0.42, -1), (6.75, 3.4, 0.36, 1)):
        eddy(c, x, z, r, turn=t, start=x, width=1.2)
    rng = random.Random(5)
    for i in range(20):
        eddy(c, 8.05 + 0.44 * (i % 5), 3.3 + 0.47 * (i // 5), 0.17, turn=1 if i % 3 else -1, start=rng.uniform(0, 6), width=0.7)
    for _ in range(9):
        p = [rng.uniform(11.1, 12.7), rng.uniform(3.3, 4.8)]
        pts = [tuple(p)]
        for _ in range(8):
            p = [p[0] + rng.uniform(-0.2, 0.2), p[1] + rng.uniform(-0.2, 0.2)]
            pts.append(tuple(p))
        c.path(pts, color=GREY, width=0.6)
        c.circle(pts[-1], 0.06, fill=SUGAR, color=SUGAR, width=0.4)
    for x, a, b, ink in ((1.4, "the blade", "3.6 cm", "ink"), (4.3, "large eddies", "carry", WATER), (7.4, "small eddies", "fold", WATER), (11.9, "only the coin", "works here", MOLECULES)):
        words(c, x, 6.55, [a, b], colour=ink)
    e = at(END)
    c.segment((e, y), (e, 2.75), color=STILL, width=1.0, dash="dashed")
    c.circle((e, y), 0.09, fill=STILL, color="ink", width=0.6)
    words(c, e - 0.15, 2.4, "the smallest eddy: 43 µm", colour=STILL, pos="left")
