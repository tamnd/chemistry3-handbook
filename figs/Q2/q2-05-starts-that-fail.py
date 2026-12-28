"""Q2, Chapter 5, fig:sad-starts. The end of the walk uphill for each of the 2475 starts of a grid."""
from _q2_05 import BACK, FULL, HIGH, LOW, PASS, STRUT, VALLEYS, climb, end_of, figure, frame, lines, num, page, tint

LOWEST = "#EA580C"


@figure("q2-05-starts-that-fail", size=(FULL, 3.5), kind="map",
        alt="A map made of 2475 small squares. Violet squares, 1200 of them, end on the high pass, and orange ones, 330, on the low pass. White ones, 945, never settle: a broad band around the left valley, and patches at the edges. Three black points are the valleys, and two crosses the passes.")
def chart(c):
    page(c, FULL, 3.5)
    f = frame(c, (-1.525, 1.225), (-0.225, 2.025), (1.2, 0.95, 10.37, 8.45))
    count = {"high pass": 0, "low pass": 0, None: 0}
    for i in range(55):
        for j in range(45):
            x, y = -1.5 + 0.05 * i, -0.2 + 0.05 * j
            path, ok = climb((x, y))
            name = end_of(path[-1]) if ok else None
            count[name] += 1
            if name:
                (x0, y0), (x1, y1) = f(x - 0.025, y - 0.025), f(x + 0.025, y + 0.025)
                color = tint(PASS if name == "high pass" else LOWEST, 0.45)
                c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=color, width=0.25, layer=BACK)
    assert count == {"high pass": 1200, "low pass": 330, None: 945}, count
    x0, y0, x1, y1 = 1.2, 0.95, 10.37, 8.45
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.8)
    for v in (-1.5, -1, -0.5, 0, 0.5, 1):
        c.text((f(v, 0)[0], y0 - 0.28), num(v, 1), size="footnotesize")
    for v in (0, 0.5, 1, 1.5, 2):
        c.text((x0 - 0.12, f(0, v)[1]), num(v, 1), pos="left", gap=0, size="footnotesize")
    c.text((x1 - 0.1, y0 - 0.28), "$x$", gap=0)
    c.text((x0 - 0.75, 4.7), "$y$", gap=0)
    for (name, p), d in zip(VALLEYS.items(), ((0.2, 0), (0.0, 0.38), (0.0, -0.4)), strict=True):
        c.point(f(*p), color="ink", r=3.0)
        c.text(f(*p) + d, STRUT + name, pos="right" if d[0] else "center", gap=0, halo=True)
    for q in (HIGH, LOW):
        a, b = f(*q)
        for s in (1, -1):
            c.segment((a - 0.17, b - 0.17 * s), (a + 0.17, b + 0.17 * s), color="ink", width=2.2)
    for y, color, words in ((7.5, PASS, ("high pass", "1200 starts")), (6.1, LOWEST, ("low pass", "330 starts")), (4.7, None, ("nowhere", "945 starts"))):
        c.polygon([(10.65, y - 0.1), (11.05, y - 0.1), (11.05, y + 0.3), (10.65, y + 0.3)], color="muted", fill=tint(color, 0.45) if color else "white", width=0.8)
        lines(c, 11.2, y + 0.2, *words, pos="right")
    lines(c, 10.65, 3.2, "crosses:", "the passes", pos="right", color="muted")
