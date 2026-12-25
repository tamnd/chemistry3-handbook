"""A3, Chapter 6, fig:flm-check-name. Four cases with one clue each."""

from _a3 import ANALYTE, GREY, model, page, tint
from _a3_06 import words

from chb.figlib import FULL, figure

H = 2.6
CASES = ((("zinc,", "read at two lines"), (("line 1", 0.30, "0.30"), ("line 2", 0.20, "0.20")), 0.35),
         (("sodium, then with", "as much clean water"), (("before", 100, "100"), ("after", 60, "60")), 110),
         (("calcium with", "much phosphate"), (("in it", 5, "5"), ("read", 3.8, "3.8")), 6.5),
         (("sodium with", "much potassium"), (("in it", 5, "5"), ("read", 6, "6")), 6.5))


@figure("a3-06-check-name-the-disturbance", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four cards with two bars each. 1: zinc at two lines, 0.30 and 0.20. 2: sodium, reading 100, and 60 after the same amount of clean water is added. "
            "3: calcium with much phosphate, 5 in it and 3.8 read. 4: sodium with much potassium, 5 in it and 6 read.")
def cards(c):
    page(c, FULL, H)
    for k, (title, bars, top) in enumerate(CASES):
        x = 0.2 + 3.3 * k
        c.rounded_rect(x, 0.65, x + 3.12, 6.4, 0.15, fill="white", color="muted", width=0.8)
        c.circle((x + 0.35, 6.0), 0.24, n=32, fill=tint(GREY, 0.8), color=GREY, width=0.8)
        words(c, x + 0.35, 6.0, str(k + 1))
        words(c, x + 1.56, 5.4, *title)
        for (name, v, tag), at, ink in zip(bars, (0.95, 2.2), (GREY, ANALYTE)):
            up = 1.45 + 2.9 * v / top
            c.polygon([(x + at - 0.38, 1.45), (x + at + 0.38, 1.45), (x + at + 0.38, up), (x + at - 0.38, up)], fill=tint(ink, 0.6), color=ink, width=1.0)
            words(c, x + at, up + 0.25, tag)
            words(c, x + at, 1.05, name, color="mutedtext")
        c.segment((x + 0.3, 1.45), (x + 2.85, 1.45), color="ink", width=1.0)
    model(c, 13.3, 0.25)
