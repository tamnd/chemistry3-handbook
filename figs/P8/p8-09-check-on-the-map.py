"""P8, Chapter 9: the map without names, with four points and three arrows."""

from _p8_09 import FULL, HEAD, figure, kind, lands, page, plot, rect, state_at, words

POINTS = {"A": (50, 60), "B": (78, 65), "C": (60, 15), "D": (20, 40)}
WAYS = {1: ("A", (30, 60)), 2: ("B", (78, 35)), 3: ("D", (50, 40))}


def where(p):
    w, t = p
    return kind(state_at("SDS", 2 * round(t / 2), w))


assert [where(p) for p in POINTS.values()] == ["rods", "sheets", "mixed", "liquid"]
assert [where(p) for _, p in WAYS.values()] == ["liquid", "mixed", "rods"]


@figure("p8-09-check-on-the-map", size=(FULL, 3.2), kind="graph",
        alt="The same map of soap and water without names. Point A is at 50 percent and 60 °C, B at 78 percent and 65 °C, C at 60 percent and 15 °C, D "
            "at 20 percent and 40 °C. Arrow 1 goes from A to 30 percent, arrow 2 from B down to 35 °C, arrow 3 from D to 50 percent.")
def check(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.2, 1.2, 12.7, 7.1), (0, 100), (0, 100), (0, 20, 40, 60, 80, 100), (0, 20, 40, 60, 80, 100), "sodium dodecyl sulfate, \\% by mass", "temperature, °C")
    lands(c, at, "SDS", 0, 100)
    rect(c, 1.2, 1.2, 12.7, 7.1, "ink", 0.8)
    for n, (p, q) in WAYS.items():
        a, b = at(*POINTS[p]), at(*q)
        d = (b[0] - a[0], b[1] - a[1])
        s = (d[0] ** 2 + d[1] ** 2) ** 0.5
        c.path([(a[0] + 0.3 * d[0] / s, a[1] + 0.3 * d[1] / s), b], arrow="->", color=HEAD, width=2.0)
        m = (a[0] + 0.55 * d[0], a[1] + 0.55 * d[1])
        words(c, m[0] + (0.3 if abs(d[1]) > 1 else 0), m[1] + (0 if abs(d[1]) > 1 else 0.3), str(n), colour=HEAD)
    for n, p in POINTS.items():
        c.circle(at(*p), 0.27, color="ink", width=1.2, fill="white")
        words(c, *at(*p), n)
