"""F6, Chapter 5, fig:tpo-who-knew. What each desk knew at four moments. The moving figure tpo-who-knew has the other ones."""

from _f6_05 import FULL, GREY, LAVOISIER, PRIESTLEY, SCHEELE, box, card, figure, page, say


def mark(c, x, y, kind, colour, r=0.3):
    """A full circle, an open circle, a square, or a small line for nothing."""
    if kind == "s":
        box(c, x - r, y - r, x + r, y + r, colour, colour)
    elif kind == "-":
        c.segment((x - 0.12, y), (x + 0.12, y), color=GREY, width=0.9)
    else:
        c.circle((x, y), r, n=40, color=colour, fill=colour if kind == "f" else "white", width=1.8)


@figure("f6-05-who-knew-what-when", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four columns: before 1773, October 1774, April 1775 and 1778. Scheele has a full circle in all four. Priestley has "
            "none in the first and a full circle in the others. Lavoisier has none, then an open circle, then a full circle, then a "
            "square.")
def who_knew_what_when(c):
    page(c, FULL, 2.6)
    moments = ("before 1773", "October 1774", "April 1775", "1778")
    rows = (("Scheele", "Uppsala", SCHEELE, "ffff"), ("Priestley", "England", PRIESTLEY, "-fff"), ("Lavoisier", "Paris", LAVOISIER, "-ofs"))
    xs = [3.85 + 2.8 * k for k in range(4)]
    for x, word in zip(xs, moments, strict=True):
        card(c, x - 1.1, 1.35, x + 1.1, 6.45, GREY, k=0.96)
        say(c, x, 6.05, word)
    for k, (who, where, colour, marks) in enumerate(rows):
        y = 5.05 - 1.45 * k
        say(c, 0.1, y + 0.2, [rf"\textbf{{{who}}}", where], pos="right", color=colour)
        for x, m in zip(xs, marks, strict=True):
            mark(c, x, y, m, colour)
    x = 0.55
    for m, words, wide in (("f", "had the gas", 2.9), ("o", "had heard of it", 3.3), ("s", "said in print where it goes in a fire", 0)):
        mark(c, x, 0.6, m, GREY, 0.17)
        say(c, x + 0.35, 0.6, words, pos="right")
        x += wide
