"""I3, Chapter 2, the two labs and the summary. fig:ctn-seats, fig:ctn-fifty, fig:ctn-card."""

from collections import Counter

from _i3 import (
    DISC,
    EDGE,
    GIFT,
    METAL,
    SHORE,
    SOFT,
    bold,
    gift,
    guest,
    own,
    page,
    panel,
    say,
)
from _i3_numbers import table

from chb.figlib import FULL, figure, tint


def seat(c, x, y, word="", r=0.52, taken=0):
    """One cloud of the sheet: a circle with two seats. taken seats hold a dot."""
    c.circle((x, y), r, fill="white", color=METAL, width=1.2)
    for k, d in enumerate((-0.2, 0.2)):
        c.circle((x + d, y), 0.13, fill=GIFT if k < taken else "white", color=SHORE, width=0.8, dash="solid" if k < taken else "dashed")
    if word:
        say(c, x, y - r - 0.22, word, size="footnotesize", color="mutedtext")


@figure("i3-02-seats-and-beads", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A sheet of paper with nine circles, two seats in each, and a long bench below. Beside it a cup with numbered slips and paper dots in two colours, "
            "and a tray on a cloth for those who use beads.")
def seats(c):
    page(c, FULL, 2.6)
    panel(c, 0.15, 0.15, 7.95, 6.4)
    say(c, 0.45, 6.02, bold("nine clouds, 18 seats"), pos="right")
    for k in range(5):
        seat(c, 1.05 + 1.5 * k, 4.95)
    for k in range(4):
        seat(c, 1.8 + 1.5 * k, 3.45)
    c.rounded_rect(0.5, 0.75, 7.6, 1.75, 0.1, color=METAL, width=1.2, fill=SOFT)
    for k in range(8):
        c.circle((1.0 + 0.87 * k, 1.25), 0.13, fill="white", color=SHORE, width=0.8, dash="dashed")
    say(c, 0.55, 2.1, bold("the bench"), pos="right")
    say(c, 7.5, 2.1, "for those who find no seat", pos="left", color="mutedtext")
    say(c, 8.5, 6.02, bold("what you need"), pos="right")
    say(c, 8.5, 5.35, "paper dots, two colours", pos="right")
    own(c, 8.65, 4.85, 6, r=0.11, step=0.3, pair=0.0)
    gift(c, 10.9, 4.85, 6, r=0.11, step=0.3, pair=0.0)
    say(c, 8.5, 4.1, "a cup with numbered slips", pos="right")
    c.polygon([(8.8, 3.75), (10.1, 3.75), (9.9, 2.65), (9.0, 2.65)], fill=tint(METAL, 0.85), color=EDGE, width=1.1)
    for k, (x, y) in enumerate(((10.7, 3.4), (11.45, 3.05), (12.2, 3.45))):
        c.rounded_rect(x - 0.26, y - 0.24, x + 0.26, y + 0.24, 0.03, color=SHORE, width=0.9, fill="white")
        say(c, x, y, f"${k + 1}$", size="footnotesize")
    say(c, 8.5, 2.05, "or beads in a tray, on a cloth", pos="right", color="mutedtext")
    c.polygon([(8.55, 0.35), (12.9, 0.35), (13.2, 1.7), (8.85, 1.7)], fill=tint(METAL, 0.92), color=SHORE, width=0.8)
    c.rounded_rect(9.4, 0.6, 12.3, 1.45, 0.12, color=EDGE, width=1.3, fill=DISC)
    for k in range(6):
        c.circle((9.8 + 0.42 * k, 0.92 + 0.22 * (k % 2)), 0.12, fill="white" if k % 2 else GIFT, color=METAL if k % 2 else GIFT, width=1.0)


@figure("i3-02-histogram-of-fifty", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars for the totals of fifty complexes. 12: 2, 14: 2, 15: 1, 16: 8, 17: 2, 18: 31, 19: 1, 20: 2, 21: 1. The filled part of each bar are the complexes "
            "with carbon monoxide. Most of them stand at 18.")
def fifty(c):
    page(c, FULL, 2.6)
    rows = table("complexes.csv")
    whole = Counter(int(r["total_covalent"]) for r in rows)
    assert dict(whole) == {12: 2, 14: 2, 15: 1, 16: 8, 17: 2, 18: 31, 19: 1, 20: 2, 21: 1}
    with_co = Counter(int(r["total_covalent"]) for r in rows if "CO" in r["formula"])
    x = lambda n: 1.7 + 1.08 * (n - 12)
    y = lambda k: 1.15 + 0.15 * k
    for k in (0, 10, 20, 30):
        c.segment((1.1, y(k)), (13.2, y(k)), color="ink" if k == 0 else "light", width=0.9 if k == 0 else 0.7)
        say(c, 0.95, y(k), f"${k}$", pos="left")
    for n in range(12, 23):
        t, f = whole[n], with_co[n]
        if t:
            c.polygon([(x(n) - 0.36, y(0)), (x(n) + 0.36, y(0)), (x(n) + 0.36, y(t)), (x(n) - 0.36, y(t))], fill="white", color=GIFT, width=1.2)
            if f:
                c.polygon([(x(n) - 0.36, y(0)), (x(n) + 0.36, y(0)), (x(n) + 0.36, y(f)), (x(n) - 0.36, y(f))], fill=GIFT, color=GIFT, width=1.2)
            c.circle((x(n), y(t) + 0.28), 0.2, fill="white", color=None, width=0)
            say(c, x(n), y(t) + 0.28, f"${t}$")
        say(c, x(n), 0.8, f"${n}$")
    say(c, 7.1, 0.3, "electron count")
    say(c, 0.2, 6.3, "number of complexes", pos="right")
    c.rounded_rect(1.6, 5.0, 2.0, 5.3, 0.02, color=GIFT, width=1.2, fill=GIFT)
    say(c, 2.2, 5.15, "with carbon monoxide", pos="right")
    c.rounded_rect(1.6, 4.4, 2.0, 4.7, 0.02, color=GIFT, width=1.2, fill="white")
    say(c, 2.2, 4.55, "without it", pos="right")


@figure("i3-02-summary-count-card", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="An empty card for a count: metal, neighbours, bonds to metals, charge, total. The last line asks for the reason if the total is not 18.")
def card(c):
    page(c, FULL, 2.2)
    panel(c, 0.15, 0.15, 8.6, 5.45, hue=METAL)
    lines = (("metal", "its group"), ("neighbours", "X 1, L 2, a ring one for each atom"), ("bonds to metals", "one for each"), ("charge", "less the charge"))
    for k, (w, note) in enumerate(lines):
        y = 5.0 - 0.72 * k
        say(c, 0.4, y, w, pos="right")
        say(c, 7.2, y, note, pos="left", color="mutedtext", size="footnotesize")
        c.segment((7.4, y - 0.2), (8.35, y - 0.2), color=SHORE, width=0.9)
    c.segment((0.35, 2.48), (8.4, 2.48), color="ink", width=1.0)
    say(c, 0.4, 2.05, bold("total"), pos="right")
    c.segment((7.4, 1.85), (8.35, 1.85), color=SHORE, width=0.9)
    c.rounded_rect(0.35, 0.35, 8.4, 1.45, 0.08, color=None, fill=tint(GIFT, 0.9))
    say(c, 0.5, 1.12, "not 18? the reason:", pos="right")
    c.segment((3.9, 0.9), (8.25, 0.9), color=SHORE, width=0.9)
    say(c, 0.5, 0.62, "square, crowd, too few, weak neighbours", pos="right", size="footnotesize", color="mutedtext")
    say(c, 9.1, 5.0, bold("three kinds of dots"), pos="right")
    own(c, 9.2, 4.3, 1)
    say(c, 9.5, 4.3, "of the metal", pos="right")
    gift(c, 9.2, 3.75, 1)
    say(c, 9.5, 3.75, "of a neighbour", pos="right")
    guest(c, 9.2, 3.2)
    say(c, 9.5, 3.2, "of another metal", pos="right")
    say(c, 9.1, 2.2, bold("the same with ions"), pos="right")
    say(c, 9.1, 1.6, "d electrons and pairs", pos="right")
    say(c, 9.1, 1.1, "give the same total", pos="right")
