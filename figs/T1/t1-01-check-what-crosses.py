"""T1, Chapter 1, a check question. A small plant for yoghurt with four lines."""

from _t1 import LINE, dotted_box, page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.9


@figure("t1-01-check-what-crosses", size=(FULL, H), kind="drawing",
        alt="Three boxes in a row: part, ferment, mix. Stream 1 milk enters part. Stream 2 cream leaves part at the top. Stream 3 thin milk goes to ferment. Stream 4 a culture enters ferment from above. Stream 5 plain yoghurt goes to mix. Stream 6 fruit enters mix from above, and stream 7 fruit yoghurt leaves. Line A goes round everything, B round part, C round ferment, and D round ferment and mix.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 3.05
    for key, x in (("part", 3.0), ("ferment", 6.6), ("mix", 10.2)):
        s.unit(key, x, y, key, w=1.5)
    s.go(1, (0.1, y), "part", "milk", at=0.2, where=(0.05, y + 0.5, "right"))
    s.go(2, "part", (3.0, 6.9), "cream", out="top", at=0.86, where=(3.3, 6.75, "right"))
    s.go(3, "part", "ferment", ["thin", "milk{}"], where=(4.65, y - 0.72, "center"))
    s.go(4, (6.6, 6.9), "ferment", "culture", into="top", at=0.14, where=(6.9, 6.75, "right"))
    s.go(5, "ferment", "mix", ["plain", "yoghurt"], at=0.6, where=(8.53, y - 0.72, "center"))
    s.go(6, (10.2, 6.9), "mix", "fruit", into="top", at=0.14, where=(10.5, 6.75, "right"))
    s.go(7, "mix", (13.3, y), ["fruit{}", "yoghurt{}"], at=0.72, where=(13.4, y + 0.75, "left"))
    lines = {"A": (1.35, 0.55, 11.75, 5.85), "B": (2.0, 2.3, 4.0, 3.85), "C": (5.6, 2.3, 7.6, 3.85), "D": (5.3, 1.15, 11.35, 4.6)}
    want = {"A": ([1, 4, 6], [2, 7]), "B": ([1], [2, 3]), "C": ([3, 4], [5]), "D": ([3, 4, 6], [7])}
    for k, box in lines.items():
        dotted_box(c, *box)
        assert s.crossing(box) == want[k], k
    for k, (px, py) in {"A": (1.65, 5.5), "B": (2.25, 3.95), "C": (5.85, 3.95), "D": (11.05, 4.85)}.items():
        words(c, px, py + (0.12 if k in "BC" else 0), k, colour=LINE)
