"""A2, Chapter 8, fig:cpl-through-the-bonds. The news from one nucleus to the next through three pairs of electrons."""

from _a2_08 import FULL, GREY, STRUT, UP, figure, listener, neighbour, page, tint

ELECTRON = "#1F2328"


@figure("a2-08-through-the-bonds", size=(FULL, 1.95), aspect="auto", kind="mechanism",
        alt="Four atoms in a row, H, C, C and H, with three bonds. In each bond two electrons stand with arrows in opposite directions, down and up. The first "
            "nucleus has an arrow up, and the last one is the empty blue ring we listen to. Under the bonds are the numbers 1, 2 and 3.")
def through(c):
    page(c, FULL, 1.95)
    y, atoms = 2.65, (1.3, 4.9, 8.5, 12.1)
    for k, (a, b) in enumerate(zip(atoms, atoms[1:], strict=False)):
        m = (a + b) / 2
        c.rounded_rect(m - 1.05, y - 0.62, m + 1.05, y + 0.62, 0.6, color=GREY, width=0.8, fill=tint(GREY, 0.9))
        for d, up in ((-0.42, False), (0.42, True)):
            e = 0.4 if up else -0.4
            c.arrow((m + d, y - e), (m + d, y + e), color=ELECTRON, width=1.6)
        c.text((m, y - 0.95), STRUT + f"bond {k + 1}", color="mutedtext")
        for p, q in ((a + 0.45, m - 1.1), (m + 1.1, b - 0.45)):
            c.segment((p, y), (q, y), color="ink", width=1.4)
    neighbour(c, atoms[0], y, True, 0.4)
    listener(c, atoms[3], y, 0.4)
    for x in atoms[1:3]:
        c.circle((x, y), 0.4, color="ink", fill="white", width=1.2)
        c.text((x, y), STRUT + "C")
    c.text((atoms[0], y - 0.95), STRUT + "neighbour", color=UP)
    c.text((atoms[3], y - 0.95), STRUT + "our H")
    c.arrow((1.3, 4.05), (12.1, 4.05), color=UP, width=1.3, dash="dashed")
    c.text((6.7, 4.05), STRUT + "the news, weaker after each bond", pos="above", color=UP)
    c.text((6.7, 0.75), STRUT + "in each pair: one electron up, one down")
