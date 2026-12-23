"""A1, Chapter 12, fig:elc-table. What disturbs a reading, and what helps."""

from _a1_12 import RIGHT, SEA, STRUT, W, WRONG, beaker, bottle, meter, note, page, probe

from chb.figlib import FULL, figure


@figure("a1-12-cable-near-the-lamp", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table with a beaker, a stick in it, a cable to a meter, and a lamp whose mains cable runs beside the cable of the stick. In red: the mains beside the cable, rubbing, a dry ball. In green: a "
            "short still cable with a metal net, a wet ball above the plug, the same gentle stirring, two buffers at the same temperature.")
def table(c):
    page(c, FULL, 2.9)
    floor = 1.55
    c.segment((0.3, floor), (W - 0.3, floor), color="ink", width=1.6)
    beaker(c, 4.5, floor + 0.02, 2.2, 2.3, 0.75, SEA)
    probe(c, 4.2, 5.0, floor + 0.55, 0.16)
    c.polygon([(4.34, floor + 1.25), (4.44, floor + 1.25), (4.44, floor + 1.4), (4.34, floor + 1.4)], fill="#E7D9BE", color="ink", width=0.7)
    c.rounded_rect(4.75, floor + 0.12, 5.35, floor + 0.28, 0.07, color="ink", width=0.7, fill="white")
    c.path([(4.2, 5.0), (4.25, 5.6), (5.2, 5.75), (6.6, 5.2), (7.4, 4.0), (7.7, 2.8)], color="ink", width=2.4)
    meter(c, 8.3, floor + 0.62, "pH 6.42", 2.5, 1.2)
    # the lamp
    c.polygon([(11.0, floor), (12.2, floor), (12.2, floor + 0.14), (11.0, floor + 0.14)], fill="#4B5563", color="ink", width=0.7)
    c.path([(11.6, floor + 0.14), (11.6, 4.3), (10.9, 5.1)], color="ink", width=1.6)
    c.polygon([(10.55, 5.55), (11.25, 5.2), (10.95, 4.45), (10.05, 4.95)], fill="#FDE68A", color="ink", width=0.9)
    c.path([(11.6, floor + 0.3), (10.2, 3.1), (8.0, 4.15), (6.95, 5.4), (5.3, 6.02), (3.9, 6.0)], color=WRONG, width=1.3, dash="dashed")
    for k, x in enumerate((1.0, 2.05)):
        bottle(c, x, floor + 0.02, ("4.01", "6.86")[k], 0.9, 1.3)
    c.text((7.1, 5.75), STRUT + "the mains beside the cable", pos="right", gap=0, color=WRONG)
    note(c, 3.3, 5.35, "a short cable that lies still", (4.2, 5.35), "left", RIGHT)
    note(c, 3.05, 3.9, "wet above the plug", (4.32, floor + 1.33), "left", RIGHT)
    c.text((0.3, 0.95), STRUT + "Helps: rinse, touch off the drop, stir gently, wait.", pos="right", gap=0, color=RIGHT)
    c.text((0.3, 0.4), STRUT + "Harms: rubbing, a dry ball, a hand on the cable, a cold sample.", pos="right", gap=0, color=WRONG)
