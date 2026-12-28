"""E3, Chapter 11, fig:hur-check-who. Four foods and what somebody has seen."""

from _e3 import drop
from _e3_11 import FAT_LIGHT, FULL, GREY, INK, LIVE, figure, lines, math, page, panel, tint, words

BROWN, TAN = "#92400E", "#D9A066"


@figure("e3-11-check-who-did-it", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Four pictures. A pot of yoghurt with green fur on top. A biscuit that bends. A bowl of nuts that smells of old paint. Half an "
            "avocado whose cut face has turned brown.")
def who(c):
    page(c, FULL, 2.4)
    for k, (name, seen) in enumerate((("A, yoghurt", ["green fur", "on top"]), ("B, a biscuit", ["dry before,", "soft now"]), ("C, nuts", ["a smell of", "old paint"]), ("D, an avocado", ["brown after", "half an hour"]))):
        x0 = 0.12 + 3.34 * k
        panel(c, x0, 0.15, x0 + 3.2, 5.95)
        words(c, x0 + 1.6, 5.5, rf"\textbf{{{name}}}")
        lines(c, x0 + 1.6, 0.85, seen)
    c.polygon([(0.95, 4.0), (2.5, 4.0), (2.3, 1.9), (1.15, 1.9)], fill="white", color=INK, width=1.3)
    for i in range(7):
        x = 1.12 + 0.2 * i
        c.circle((x, 4.05 + 0.08 * math.sin(3 * i)), 0.16, fill=tint(LIVE, 0.35), color=LIVE, width=0.8)
    c.polygon([(3.85 + 0.23 * i, 2.6 + 0.5 * math.sin(math.pi * i / 10)) for i in range(11)] + [(6.15 - 0.23 * i, 3.1 + 0.5 * math.sin(math.pi * i / 10)) for i in range(11)], fill=TAN, color=BROWN, width=1.3)
    for i in range(3):
        c.circle((4.45 + 0.55 * i, 3.2 + (0.1 if i == 1 else 0)), 0.06, fill=BROWN, color=BROWN)
    for x in (4.3, 5.0, 5.7):
        drop(c, x, 4.35, 0.12)
    c.polygon([(7.35 + 0.98 * (1 - math.cos(math.pi * i / 20)), 3.1 - 1.15 * math.sin(math.pi * i / 20)) for i in range(21)], fill="white", color=INK, width=1.3)
    for x, y in ((7.8, 3.15), (8.3, 3.25), (8.8, 3.15), (8.05, 3.5), (8.55, 3.5)):
        c.circle((x, y), 0.25, fill=TAN, color=BROWN, width=1.0)
    for s in (-0.4, 0.0, 0.4):
        c.path([(8.33 + s + 0.08 * math.sin(6 * t / 10), 4.05 + 0.09 * t) for t in range(11)], color=GREY, width=1.2)
    egg = [(11.74 + (0.95 - 0.22 * math.sin(a)) * math.cos(a), 3.2 + 1.35 * math.sin(a)) for a in (2 * math.pi * k / 60 for k in range(60))]
    c.polygon(egg, fill="#166534", color=INK, width=1.0)
    c.polygon([(11.74 + 0.88 * (x - 11.74), 3.2 + 0.9 * (y - 3.2)) for x, y in egg], fill=FAT_LIGHT, color=None)
    for x, y, r in ((11.4, 4.05, 0.22), (12.1, 3.75, 0.2), (12.25, 2.75, 0.17), (11.2, 2.7, 0.2), (11.75, 4.2, 0.13)):
        c.circle((x, y), r, fill=TAN, color=None)
    c.circle((11.72, 2.85), 0.42, fill=BROWN, color=INK, width=1.0)
