"""E1, Chapter 3, fig:tee-views. Enamel in three views: the tooth, the ions at the edge of a crystal, and the formula."""

from _e1 import page
from _e1_03 import STRUT, ion, tooth

from chb.figlib import FULL, figure


@figure("e1-03-tooth-in-three-views", size=(FULL, 2.05), kind="three-views",
        alt="What you see: a white tooth. What the particles do: calcium, phosphate and hydroxide ions lie side by side in a crystal. What the symbols say: "
            "Ca5(PO4)3OH, with ten plus charges and ten minus charges.")
def views(c):
    page(c, FULL, 2.05)
    for x, t in ((1.9, "what you see"), (6.4, "what the particles do"), (11.3, "what the symbols say")):
        c.text((x, 4.85), STRUT + t)
    tooth(c, 1.9, 2.45, 0.68, inside=False)
    rows = (("Ca", "PO4", "Ca", "PO4", "Ca", "OH"), ("PO4", "Ca", "OH", "Ca", "PO4", "Ca"), ("Ca", "PO4", "Ca", "PO4", "Ca", "Ca"))
    every = [k for row in rows for k in row]
    assert [every.count(k) for k in ("Ca", "PO4", "OH")] == [10, 6, 2]
    for j, row in enumerate(rows):
        for i, k in enumerate(row):
            ion(c, (4.2 + 0.86 * i, 1.6 + 0.95 * j), k)
    c.text((1.9, 0.32), STRUT + "hard, white, smooth")
    c.text((6.4, 0.32), STRUT + "ions hold each other")
    c.label((11.3, 3.4), r"\mathrm{Ca_5(PO_4)_3OH}", pos="center")
    c.label((11.3, 2.55), r"5\times(+2) = +10", pos="center")
    c.label((11.3, 1.95), r"3\times(-3) + (-1) = -10", pos="center")
    c.text((11.3, 0.32), STRUT + "the charges add up to zero")
