"""I2, Chapter 7, fig:hmp-cycle. The heat of nickel(II) going into water as the difference of two heats of formation."""

from _i2_07 import INSIDE, METAL, RIGHT, WRONG, page, say
from chb.figlib import FULL, figure


@figure("i2-07-where-the-numbers-come-from", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="A ladder of heats for nickel. In the middle solid nickel, at zero. Up by 2930.1 kJ/mol to the ion in the gas. A little down, by 54.0, to the ion in water. The long arrow from the gas to the water is 2984.1 kJ/mol.")
def where_the_numbers_come_from(c):
    page(c, FULL, 3.0)
    top, zero, low = 6.6, 1.75, 1.0
    for x0, x1, y, words, side in ((0.6, 3.6, zero, "solid nickel", 1), (4.7, 8.0, top, "nickel(II) in the gas", 1), (9.1, 12.4, low, "nickel(II) in water", 1)):
        c.segment((x0, y), (x1, y), width=2.4, color=METAL)
        say(c, (x0 + x1) / 2, y + 0.35 if y != low else y - 0.4, words)
    c.segment((3.6, zero), (13.0, zero), color="muted", width=0.8, dash="dashed")
    c.segment((8.0, top), (11.6, top), color="muted", width=0.8, dash="dashed")
    c.arrow((4.4, zero), (5.2, top - 0.08), color=WRONG, width=1.6)
    say(c, 4.35, 4.3, "+2930.1", pos="left", bold=True, hue=WRONG)
    c.arrow((10.6, top), (10.6, low + 0.08), color=RIGHT, width=2.0)
    say(c, 10.85, 4.3, "2984.1 given out", pos="right", bold=True, hue=RIGHT)
    c.arrow((9.45, zero), (9.45, low + 0.06), color=INSIDE, width=1.6)
    c.text((9.25, 1.38), r"\strut $-54.0$", pos="left", gap=0, color=INSIDE)
    say(c, 0.6, 0.45, "in kJ/mol, heats of formation from the table", pos="right", hue="muted")
