"""T1, Chapter 5, Section 5. Four numbers of the ammonia plant against the size of the purge, 1 mol of argon in 100 mol of feed."""

from _t1 import GONE, ROUND, page, words
from _t1_05 import LOOP, NH3, curve, plot

from chb.figlib import FULL, figure

H = 3.6


def used(p):
    return 100 - p                                                       # 99 in, p - 1 of them leave


def recycle(p):
    return used(p) / 0.2 * 0.8 / (1 - 1 / p) - p


def argon(p):
    left = 1 / p * (recycle(p) + p)
    return 100 * left / (left + used(p) / 0.2)


CURVES = [("ammonia, mol", lambda p: used(p) / 2, (0, 50), (0, 25, 50), NH3), ("recycle, mol", recycle, (0, 1000), (0, 500, 1000), ROUND),
          ("used by the plant, percent", lambda p: 100 * used(p) / 99, (0, 100), (0, 50, 100), "#1F5FBF"),
          ("argon before the reactor, percent", argon, (0, 50), (0, 25, 50), GONE)]
for y, p in LOOP.items():                                                # the six rows of Table E
    q = LOOP[y]
    assert abs(q["purge"] * y - 100) < 1e-6 and abs(q["ammonia"] - used(q["purge"]) / 2) < 1e-6
    rest = {k: v for k, v in q["after"].items() if k != "NH3"}
    assert abs(sum(rest.values()) - q["purge"] - recycle(q["purge"])) < 1e-6
    assert abs(100 * q["before"]["Ar"] / sum(q["before"].values()) - argon(q["purge"])) < 1e-6
low = 1.7


@figure("t1-05-four-curves-of-the-purge", size=(FULL, H), kind="graph",
        alt="Four small graphs over the purge from 0 to 50 mol, with a dot for each of the six rows of the table. Ammonia is a straight line from nearly 50 mol down to 25. The recycle is 154 mol at 50, 390 at 10, 508 at 4, and shoots up below that. The share used by the plant falls from 97 percent to 50.5. Argon before the reactor is 1.6 percent at 50, 8.2 at 10, 21.1 at 4, and shoots up below that.")
def way(c):
    page(c, FULL, H)
    for k, (name, f, span, ticks, colour) in enumerate(CURVES):
        x0, y0 = 1.25 + 6.75 * (k % 2), 5.65 - 4.5 * (k // 2)
        at = plot(c, (x0, y0, x0 + 4.9, y0 + 2.55), (0, 50), span, (0, 10, 20, 30, 40, 50), ticks, "purge, mol" if k > 1 else "", grid=True)
        words(c, x0 - 0.5, y0 + 3.07, name, pos="right", gap=0, colour=colour)
        start = low
        while f(start) > span[1] * 1.0001:
            start += 0.01
        curve(c, at, f, start, 50, colour=colour)
        for q in LOOP.values():
            c.circle(at(q["purge"], f(q["purge"])), 0.085, color=colour, fill="white", width=1.1)
