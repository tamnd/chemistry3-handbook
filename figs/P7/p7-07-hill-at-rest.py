"""P7, Chapter 7, fig:btv-hill-at-rest. The hill between the two forms, equally high from both sides."""

from _p7 import OXIDIZED, REDUCED, STRUT, page
from _p7_07 import draw_hill

from chb.figlib import FULL, figure


@figure("p7-07-hill-at-rest", size=(FULL, 2.5), kind="graph",
        alt="A curve of the energy along the way of one electron. Two flat ends at the same height and a hill between them, 50 kilojoules for each mole "
            "above both. Below the left end stands: oxidized form, electron still in the metal. Below the right end: reduced form.")
def rest(c):
    page(c, FULL, 2.5)

    def put(x, e):
        return 1.6 + 10.2 * x, 1.6 + 0.066 * e
    c.arrow((1.1, 1.0), (1.1, 5.9), width=0.8)
    c.text((1.0, 5.85), STRUT + "energy", pos="right", gap=5)
    draw_hill(c, put)
    c.segment(put(0.14, 0), put(0.86, 0), dash="dotted", width=0.9)
    c.segment(put(0.27, 50), put(0.73, 50), dash="dotted", width=0.9)
    for x in (0.29, 0.71):
        c.arrow(put(x, 0), put(x, 50), both=True, width=0.9)
    c.text(put(0.28, 41), STRUT + "50 kJ/mol", pos="left", gap=2)
    c.text(put(0.72, 41), STRUT + "50 kJ/mol", pos="right", gap=2)
    c.text(put(0.5, 25), STRUT + r"$\Delta G^\ddagger_0$ from both sides", pos="center")
    for y, words in ((1.2, "oxidized form,"), (0.78, "electron still in the metal")):
        c.text((1.3, y), STRUT + words, pos="right", color=OXIDIZED, gap=0)
    c.text((12.0, 1.2), STRUT + "reduced form", pos="left", color=REDUCED, gap=0)
    c.arrow((5.3, 0.45), (8.2, 0.45), width=0.8)
    c.text((8.3, 0.45), STRUT + "way of the electron", pos="right", gap=2)
