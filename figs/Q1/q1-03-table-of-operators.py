"""Q1, Chapter 3, fig:ope-table-of-operators. Four quantities of one electron on a line, with the operator of each and what it does to a function."""

from _q1_03 import BACK, FULL, GREY, INK, KINETIC, MINUS, POTENTIAL, TOTAL, page, text, tint

from chb.figlib import figure

H = 2.75
ROWS = (("place", r"\hat x", r"x\,\cdot", "multiply by the place", GREY),
        ("momentum", r"\hat p", r"-\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}", r"take the slope, times $-\mathrm{i}\hbar$", MINUS),
        ("energy of motion", r"\hat T", r"-\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2}{\mathrm{d}x^2}", r"take the bend, times $-\hbar^2/2m_\mathrm{e}$", KINETIC),
        ("energy of place", r"\hat V", r"V(x)\,\cdot", "multiply by the floor at this place", POTENTIAL),
        ("whole energy", r"\hat H", r"\hat T + \hat V", "do both and add", TOTAL))


@figure("q1-03-table-of-operators", size=(FULL, H), kind="drawing",
        alt="A table with five rows. Place: multiply by x. Momentum: minus i h-bar times the slope. Energy of motion: minus h-bar squared over two m times the second derivative. Energy of place: multiply by V of x. Whole "
            "energy: the sum of the last two.")
def table(c):
    page(c, FULL, H)
    top, d = 6.3, 1.13
    for x, words in ((0.25, "quantity"), (3.75, "sign"), (5.05, "rule"), (8.1, "in words")):
        text(c, x, top + 0.28, words, INK, "right", gap=0)
    c.segment((0.1, top), (13.3, top), color=INK, width=1.0)
    for i, (name, letter, rule, words, col) in enumerate(ROWS):
        y = top - d * (i + 0.5)
        c.path([(0.1, y - d / 2), (13.3, y - d / 2), (13.3, y + d / 2), (0.1, y + d / 2)], closed=True, color=None, fill=tint(col, 0.9 if i % 2 == 0 else 0.95), layer=BACK)
        c.path([(0.1, y - d / 2), (0.1, y + d / 2)], color=col, width=2.4)
        text(c, 0.3, y, name, INK, "right", gap=0)
        c.label((4.05, y), letter, pos="center", color=col, size="normalsize")
        c.label((5.05, y), rule, pos="right", gap=0, size="small")
        text(c, 8.1, y, words, INK, "right", gap=0)
    c.segment((0.1, top - 5 * d), (13.3, top - 5 * d), color=INK, width=1.0)
