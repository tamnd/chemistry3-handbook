"""P4, Chapter 15, fig:clo-two-partners. The fork with roads as wide as the number of molecules."""

from _p4_15 import FORMED, FULL, HIDDEN, HOI, IOD, IOD2, NEW, OLD, PER, lines, page, pill, road

from chb.figlib import figure


@figure("p4-15-two-partners-for-one",
        size=(FULL, 2.2),
        aspect="auto",
        kind="mechanism",
        alt="One broad road of four parts leads to the hidden molecule HOI. From there a road of three parts goes forward to "
        "iodine, with an iodide ion as partner, and a road of one part goes back to iodide, with a peroxide molecule as "
        "partner. Here x is one third.")
def two_partners_for_one(c):
    page(c, FULL, 2.2)
    k = 0.32
    road(c, (1.95, 2.9), (4.55, 2.9), 4 * k, HIDDEN)
    road(c, (6.45, 3.25), (9.75, 4.25), 3 * k, NEW)
    road(c, (6.45, 2.45), (9.75, 1.25), k, OLD)
    lines(c, 0.1, 3.15, "$" + IOD + " + " + PER + "$", "four times", step=0.55)
    pill(c, 5.5, 2.9, HOI, HIDDEN, 1.7, 1.3)
    pill(c, 10.55, 4.45, IOD2, FORMED, 1.2, 0.7)
    pill(c, 10.55, 1.05, IOD, FORMED, 1.2, 0.7)
    c.text((7.7, 4.95), "three meet $" + IOD + "$ first", pos="center", color=NEW)
    c.text((7.3, 1.1), "one meets $" + PER + "$ first", pos="center", color=OLD)
    c.text((11.3, 4.45), "one vitamin C", pos="right", gap=0)
    c.text((11.3, 3.95), "is used", pos="right", gap=0)
    c.text((11.3, 1.3), "nothing", pos="right", gap=0)
    c.text((11.3, 0.8), "has changed", pos="right", gap=0)
    c.label((12.0, 2.65), "x = \\frac{1}{3}", pos="center")
