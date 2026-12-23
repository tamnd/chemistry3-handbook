"""P4, Chapter 15, fig:clo-check-same-law. Three lists P, Q and S with a hidden X."""

from _p4_15 import FORMED, FULL, HIDDEN, NEW, OLD, card, page, pill

from chb.figlib import figure


@figure("p4-15-check-same-law",
        size=(FULL, 2.35),
        aspect="auto",
        kind="mechanism",
        alt="Three lists. In each, A and B give a hidden X, and X goes on with A to the product. P: X can go back when it meets B. "
        "Q: the same, and after X there is one more stop, Y, before the product. S: X can fall back to A and B with no partner.")
def check_same_law(c):
    page(c, FULL, 2.35)
    for y, name, stop, back in (
        (4.35, "P", False, "+\\mathrm{B}"),
        (2.45, "Q", True, "+\\mathrm{B}"),
        (0.55, "S", False, "\\text{no partner}"),
    ):
        card(c, 0.1, y - 0.45, 13.36, y + 1.3, "light", "white")
        c.text((0.6, y + 0.42), name, pos="center", color=HIDDEN)
        c.label((2.3, y + 0.6), "\\mathrm{A} + \\mathrm{B}", pos="center")
        pill(c, 5.4, y + 0.6, "\\mathrm{X}", HIDDEN, 1.0)
        c.path([(3.1, y + 0.6), (4.75, y + 0.6)], width=1.2, arrow="->")
        c.path([(5.4, y + 0.27), (5.2, y), (4.7, y - 0.02), (3.0, y - 0.02), (2.6, y + 0.3)], width=1.2, arrow="->", color=OLD)
        c.label((5.65, y), back, pos="right", gap=2, color=OLD)
        c.path([(6.05, y + 0.6), (7.9, y + 0.6)], width=1.2, arrow="->", color=NEW)
        c.label((6.95, y + 0.92), "+\\mathrm{A}", pos="center", color=NEW)
        if stop:
            pill(c, 8.5, y + 0.6, "\\mathrm{Y}", HIDDEN, 1.0)
            c.path([(9.1, y + 0.6), (10.9, y + 0.6)], width=1.2, arrow="->", color=NEW)
        c.text((11.05 if stop else 8.05, y + 0.6), "product", pos="right", gap=2, color=FORMED)
