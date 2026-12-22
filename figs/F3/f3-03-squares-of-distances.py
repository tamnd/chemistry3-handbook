"""F3, Chapter 3, fig:sca-squares-of-distances. The squares on the distances, and the square with the side s."""

from _f3_03 import FIVE, READ, SPREAD, deviation, percent, tint

from chb.figlib import FULL, figure

U = 0.62                  # cm for 0.001 percent
AREAS = [(v - 69) ** 2 for v in FIVE]
SIDE = deviation(FIVE)
assert AREAS == [0, 4, 1, 4, 9] and sum(AREAS) == 18 and abs(SIDE ** 2 - 4.5) < 1e-9


@figure("f3-03-squares-of-distances", size=(FULL, 2.0), kind="drawing",
        alt="Four squares stand in a row. Their sides are the distances 2, 1, 2 and 3 and their areas are 4, 1, 4 and 9; the "
            "result on the mean has a point only. The areas add to 18. Beside them stands one more square, of the area "
            "18 divided by 4, which is 4.5. Its side is 2.12, the standard deviation.")
def squares_of_distances(c):
    x = 0.0
    c.segment((-0.3, 0), (7.6, 0), color="muted", width=0.5)
    for v, a in zip(FIVE, AREAS, strict=True):
        w = U * abs(v - 69)
        if w:
            c.polygon([(x, 0), (x + w, 0), (x + w, w), (x, w)], fill=tint(READ, 0.6), color=READ, width=0.7)
            c.label((x + w / 2, w / 2), str(a), pos="center")
        else:
            c.point((x, 0), color=READ, r=2.2)
            c.label((x, 0.1), "0", pos="above")
        c.text((x + w / 2, 0), percent(v), pos="below", gap=3, size="footnotesize")
        x += w + 0.6
    c.label((8.3, 0.95), r"\frac{18}{5-1}", pos="center")
    c.arrow((8.95, 0.95), (9.6, 0.95), color="ink", width=0.8)
    w, x = U * SIDE, 9.85
    c.polygon([(x, 0), (x + w, 0), (x + w, w), (x, w)], fill=tint(SPREAD, 0.7), color=SPREAD, width=1.0)
    c.label((x + w / 2, w / 2), "4.5", pos="center")
    c.brace((x + w, -0.08), (x, -0.08), r"s = 2.12", color=SPREAD)
