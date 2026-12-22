"""F2, Chapter 12, fig:nbk-from-pages. Three pages of a notebook become one written procedure."""

from _f2_12 import ASK, OK, hand, page, said, title

from chb.figlib import FULL, figure, tint

HIGH = 5.6
PAGES = [("p. 23", "from 14 April", ["a filter leaks", "0.6 g missing"], "fold the paper well"), ("p. 31", "5 May", ["sand on the paper:", "87 min of dripping"], "let the sand settle"),
         ("p. 38", "12 May", ["sand stays in the cup:", "14 min, 0.2 g missing"], "it works; tried twice")]


@figure("f2-12-procedure-from-pages", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="Three pages on the left. " + " ".join(f"{a}, {b}: {' '.join(s)}; learned: {t}." for a, b, s, t in PAGES) + " Arrows lead to a printed sheet on the right: To part sand, salt and clips, "
            "version 1, 13 May 2026, six steps, from pages 23, 31 and 38, written by L., read by M.")
def from_pages(c):
    c.view(0, 13.46, 0, HIGH)
    for i, (a, b, s, t) in enumerate(PAGES):
        y0 = HIGH - 1.78 - 1.87 * i
        page(c, 0.05, y0 + 0.08, 4.35, y0 + 1.72, step=0.5, first=0.32)
        hand(c, 0.2, y0 + 1.42, a)
        hand(c, 4.2, y0 + 1.42, b, pos="left")
        hand(c, 0.2, y0 + 0.92, s[0])
        hand(c, 0.2, y0 + 0.42, s[1])
        c.arrow((4.5, y0 + 0.75), (8.55, 2.8 + 0.5 * (1 - i)), color=OK, width=1.3)
        said(c, 4.6, y0 + (1.28 if i < 2 else 0.35), t, color=ASK)
    c.polygon([(8.75, 0.35), (13.4, 0.35), (13.4, HIGH - 0.3), (8.75, HIGH - 0.3)], fill="white", width=1.1)
    c.polygon([(8.75, HIGH - 1.3), (13.4, HIGH - 1.3), (13.4, HIGH - 0.3), (8.75, HIGH - 0.3)], fill=tint(OK, 0.85), width=1.1)
    title(c, 11.07, HIGH - 0.6, "Sand, salt and clips")
    said(c, 11.07, HIGH - 1.02, "version 1, 13 May 2026", pos="center")
    for k in range(6):
        y = HIGH - 1.65 - 0.33 * k
        said(c, 8.95, y, f"{k + 1}")
        c.segment((9.3, y), (12.9 - 0.5 * (k % 3), y), color="muted", width=1.4)
    said(c, 8.95, 1.35, "from pages 23, 31 and 38")
    said(c, 8.95, 0.9, r"written: L.\quad read: M.")
