"""F4, Chapter 2, fig:sym-opening. Water as Dalton drew it in 1808, as Berzelius wrote it in 1814, and as we write it."""

from _f4_signs import MARK, STRUT, page, row

from chb.figlib import FULL, figure


@figure("f4-02-opening-three-waters", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="Three ways to write water. Dalton, 1808: a circle with a dot that touches an empty circle, one atom of each element. "
            "Berzelius, 1814: 2 H plus O, two volumes and one volume. Today: H2O, two atoms and one atom.")
def opening_three_waters(c):
    page(c, FULL, 1.55)
    for x, who, what in ((2.2, "Dalton, 1808", "one atom and one atom"), (6.73, "Berzelius, 1814", "two volumes and one"),
                         (11.26, "today", "two atoms and one")):
        c.text((x, 3.55), STRUT + who)
        c.text((x, 0.4), STRUT + what, color="mutedtext")
    for x in (4.47, 8.99):
        c.segment((x, 0.2), (x, 3.75), color="light", width=0.8)
    row(c, 2.2, 1.95, ("hydrogen", "oxygen"), r=0.6)
    c.label((6.73, 1.95), r"\mathrm{2\,H + O}", pos="center", size="Large", color=MARK)
    c.label((11.26, 1.95), r"\mathrm{H_2O}", pos="center", size="Large", color=MARK)
