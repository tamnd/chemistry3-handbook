"""S14, Chapter 2, fig:giv-summary-give. The way from the periodic table to four properties of a salt."""

from _s14_02 import MARK, STRUT, floor, page, tint

from chb.figlib import FULL, figure

WAY = (("the column", "how many outer electrons"), ("the charge", r"$\mathrm{Na^{+}},\ \mathrm{O^{2-}}$"), ("the formula", "the sum is zero"))
ENDS = (("it snaps", "plus over plus"), ("it melts late", "each ion has many holds"), ("it dissolves", "water takes the ions"), ("it conducts", "when the ions can walk"))


def box(c, x, y, w, h, head, below, colour):
    c.rounded_rect(x, y, x + w, y + h, 0.12, color=colour, width=1.1, fill=tint(colour, 0.9))
    c.text((x + w / 2, y + h - 0.36), STRUT + head)
    if below.startswith("$"):
        c.label((x + w / 2, y + 0.36), below.strip("$"), pos="center", color="mutedtext", size="footnotesize")
    else:
        c.text((x + w / 2, y + 0.36), STRUT + below, color="mutedtext", size="footnotesize")


@figure("s14-02-summary-give", size=(FULL, 2.6), kind="map",
        alt="A map. In the upper row three boxes with arrows between them: the column, the charge, the formula. In the middle a floor of plus and minus with the words: the pull in all directions holds it. "
            "From it four arrows go down to four boxes: it snaps, it melts late, it dissolves, it conducts.")
def summary_give(c):
    page(c, FULL, 2.6)
    w = 3.85
    for k, (head, below) in enumerate(WAY):
        x = 0.1 + 4.7 * k
        box(c, x, 5.2, w, 1.25, head, below, "#6B7280")
        if k:
            c.arrow((x - 0.8, 5.82), (x - 0.06, 5.82), color="ink", width=1.6)
    c.arrow((6.72, 5.14), (6.72, 4.52), color="ink", width=1.6)
    floor(c, 4.75, 4.1, 3, 5, 0.5, r=(0.3, 0.44))
    c.text((7.3, 3.85), STRUT + "every ion is held", pos="right", gap=0, color=MARK)
    c.text((7.3, 3.35), STRUT + "by all the ions around it", pos="right", gap=0, color=MARK)
    c.text((4.35, 3.6), STRUT + "the lattice", pos="left", gap=0, color=MARK)
    for k, (head, below) in enumerate(ENDS):
        x = 0.1 + 3.36 * k
        box(c, x, 0.12, 3.18, 1.25, head, below, MARK)
        m = x + 1.59
        c.arrow((6.72 + 0.35 * (k - 1.5), 2.72), (m, 1.45), color=MARK, width=1.4)
