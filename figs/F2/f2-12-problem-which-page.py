"""F2, Chapter 12, fig:nbk-problem-which-page. Three records of one event, for a problem. All three are made up."""

from datetime import date

from _f2_12 import ASK, INK, STEEL, hand, page, said, title

from chb.figlib import FULL, figure, tint

HIGH = 5.5
assert date(2026, 3, 12).strftime("%a") == "Thu"
A = ["Found it!!", "The mixture went green,", "first time ever.", "(in March)"]
B = ["Thu 12 March 2026", "15:20, mixture 7 (p. 40)", "green after 4 min,", "photo 118. Not planned.", "written: R., 12 March", "read: M., 13 March"]
C = ["12 March 2026, 15:20:", "mixture 7 turned green", "after 4 minutes."]


@figure("f2-12-problem-which-page", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="Three records of one event. A, a loose sheet by hand: " + " ".join(A) + " B, a page with the number 41 in a bound book, by hand: " + "; ".join(B)
            + " C, a typed file in a window with the name result-final: " + " ".join(C) + " Changed: 30 June 2026.")
def which_page(c):
    c.view(0, 13.46, 0, HIGH)
    top = HIGH - 0.6
    for x, s in ((1.95, "A: a loose sheet"), (6.7, "B: a bound book"), (11.35, "C: a file")):
        title(c, x, HIGH - 0.25, s)
    # A: a torn sheet, no lines
    edge = [(0.1 + 0.37 * i, 1.35 + (0.14 if i % 2 else 0.0)) for i in range(11)]
    c.polygon([(0.1, top - 0.15), (3.8, top - 0.15)] + edge[::-1], fill="white", width=0.9)
    for i, s in enumerate(A):
        hand(c, 0.3, top - 0.65 - 0.55 * i, s)
    # B: a bound page, the next page behind it
    c.polygon([(4.5, 0.35), (4.72, 0.5), (4.72, top), (4.5, top - 0.15)], fill=tint(STEEL, 0.5), width=0.8)
    line = page(c, 4.72, 0.5, 8.75, top, step=0.55, first=0.85)
    said(c, 8.6, top - 0.3, "41", pos="left")
    for y in (1.1, 2.1, 3.1, 4.1):
        c.segment((4.5, y - 0.1), (4.72, y), color=INK, width=1.4)
    for i, s in enumerate(B):
        hand(c, 4.9, line(i), s)
    # C: a window
    c.rounded_rect(9.4, 0.75, 13.38, top - 0.15, 0.1, fill="white", width=1.0)
    c.polygon([(9.42, top - 0.75), (13.36, top - 0.75), (13.36, top - 0.22), (9.42, top - 0.22)], fill=tint(STEEL, 0.65), color=None)
    said(c, 9.6, top - 0.47, "result-final")
    for i in range(2):
        c.circle((12.8 + 0.3 * i, top - 0.47), 0.09, fill="white", color=STEEL, width=0.8)
    for i, s in enumerate(C):
        said(c, 9.6, top - 1.2 - 0.5 * i, s)
    c.segment((9.55, 1.4), (13.2, 1.4), color=STEEL, width=0.6)
    said(c, 9.6, 1.08, "changed: 30 June 2026", color=ASK)
