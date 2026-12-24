"""P7, Chapter 14, fig:abs-light-pulls-an-electron. The price of an electron in silver, and what is left."""

from _p7 import METAL, electron, page
from _p7_14 import rung, say, tint

from chb.figlib import FULL, figure

LIGHT, WORK = 1239.84198 / 250, 4.26
assert round(LIGHT, 2) == 4.96 and round(LIGHT - WORK, 2) == 0.70


@figure("p7-14-light-pulls-an-electron", size=(FULL, 2.7), kind="graph",
        alt="A ladder of energies. At the left the filled levels of silver end at zero. A level at 4.26 electronvolts is an electron at rest just outside. An arrow of light of 4.96 electronvolts "
            "goes from the top of the filled levels past this level, and 0.70 electronvolts are left for the flight.")
def light(c):
    page(c, FULL, 2.7)
    base, k = 1.35, 0.98

    def y(e):
        return base + k * e

    c.path([(1.0, 0.35), (5.2, 0.35), (5.2, base), (1.0, base)], closed=True, color=None, fill=tint(METAL, 0.62))
    rung(c, 1.0, 5.2, base)
    c.text((3.1, 0.85), r"\strut filled levels of silver")
    rung(c, 5.6, 9.4, y(WORK), dash="dashed")
    say(c, (9.4, y(WORK)), "at rest, just outside", gap=4)
    say(c, (9.4, y(LIGHT)), "in flight", gap=4)
    rung(c, 7.2, 9.4, y(LIGHT), width=1.0)
    c.arrow((3.1, base), (3.1, y(LIGHT)), color="accent", width=1.6)
    say(c, (3.1, y(2.4)), "a packet of light:", pos="left", gap=5, color="accent")
    say(c, (3.1, y(2.4) - 0.45), "4.96 eV", pos="left", gap=5, color="accent")
    c.segment((3.1, y(LIGHT)), (7.2, y(LIGHT)), width=0.7, dash="dotted", color="accent")
    c.arrow((6.4, base), (6.4, y(WORK)), both=True, width=0.9)
    c.segment((5.2, base), (6.8, base), width=0.7, dash="dotted")
    say(c, (6.4, y(2.4)), "work function:", gap=5)
    say(c, (6.4, y(2.4) - 0.45), "4.26 eV", gap=5)
    c.arrow((7.7, y(WORK)), (7.7, y(LIGHT)), both=True, width=0.9)
    say(c, (7.7, y((WORK + LIGHT) / 2)), "0.70 eV", gap=4)
    electron(c, 3.1, base)
    electron(c, 7.45, y(LIGHT))
