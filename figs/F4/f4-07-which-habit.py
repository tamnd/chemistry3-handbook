"""F4, Chapter 7, fig:arr-which-habit. Three steps that tell how an unknown book draws the arrow of a dipole."""

from _f4_arrows import INK, crossed
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, molecules, tint

H = 1.95


@figure("f4-07-which-habit", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three steps from left to right. First: look for a molecule that you know, H-Cl or water. Second: say which end is "
            "negative, chlorine or oxygen. Third, two cases: the tip is at the negative end, so the tips of this book are negative; "
            "or the tip is at the positive end, so the tips of this book are positive.")
def which_habit(c):
    page(c, FULL, H)
    for x, w, head in ((0.2, 3.5, "1. Find one you know"), (4.2, 3.5, "2. Which end is minus?"), (8.2, 5.1, "3. Where is the tip?")):
        c.rounded_rect(x, 0.2, x + w, 4.75, 0.1, color="muted", width=0.7)
        c.text((x + w / 2, 4.4), STRUT + head, pos="center")

    def hcl(x, y, colour=None):
        c.segment((x + 0.2, y), (x + 1.02, y), width=0.8)
        molecules._letters(c, (x, y), "H", color=colour)
        molecules._letters(c, (x + 1.3, y), "Cl", color=colour)

    hcl(1.3, 3.2)
    c.text((1.95, 2.45), "or", pos="center", color="muted")
    c.label((1.95, 1.75), r"\mathrm{H_2O}", pos="center")
    c.text((1.95, 0.75), STRUT + "in the unknown book", pos="center", color="muted")
    hcl(5.3, 2.5)
    c.label((5.05, 3.0), r"\delta^+", pos="center")
    c.label((6.95, 3.0), r"\delta^-", pos="center")
    c.text((5.95, 0.75), STRUT + "Cl and O hold more", pos="center", color="muted")
    for y, minus in ((3.05, True), (1.1, False)):
        x = 8.6
        c.rounded_rect(x - 0.2, y - 0.75, x + 4.5, y + 0.85, 0.08, color=None, fill=tint("ink", 0.95))
        hcl(x + 0.25, y - 0.1)
        if minus:
            crossed(c, (x + 0.25, y + 0.4), (x + 1.6, y + 0.4), INK, 1.4)
        else:
            c.path([(x + 1.6, y + 0.4), (x + 0.25, y + 0.4)], color=INK, width=1.4, arrow="->")
        c.text((x + 2.1, y + 0.3), "all tips of this", pos="right", gap=0)
        c.text((x + 2.1, y - 0.22), "book: " + ("minus" if minus else "plus"), pos="right", gap=0, color=INK)
