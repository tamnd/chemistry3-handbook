"""P3, Chapter 1, fig:zer-three-views-warm-hand. A finger on a steel spoon in three views."""

from _p3 import HEAT, STRUT, tint
from _p3_01 import SKIN, STEEL, finger, shaking

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("p3-01-three-views-warm-hand", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of a finger on steel. What you see: a finger touches a steel spoon on a table. What the particles do: atoms of the skin above with long marks for a strong motion, atoms "
            "of the steel below with short marks, and an arrow of energy downwards. What the symbols say: the skin has 32 degrees, the steel 20, the touching place 22; heat flows until the "
            "temperatures are equal.")
def warm_hand(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.polygon([(0, 0), (10, 0), (10, 2.2), (0, 2.2)], fill=tint("#C8A27A", 0.6), color=None)
    see.segment((0, 2.2), (10, 2.2), color="#8B6B4A", width=0.9)
    see.polygon([(0.8, 2.25), (9.2, 2.25), (9.2, 2.95), (0.8, 2.95)], fill=tint(STEEL, 0.5), color=STEEL, width=0.9)
    finger(see, 5.0, 2.98, length=5.0, w=2.1)
    see.text((1.9, 7.2), STRUT + "32 °C")
    see.text((1.9, 3.75), STRUT + "20 °C")
    do.polygon([(0, 4.5), (10, 4.5), (10, 9), (0, 9)], fill=tint(SKIN, 0.85), color=None)
    do.polygon([(0, 0), (10, 0), (10, 4.5), (0, 4.5)], fill=tint(STEEL, 0.88), color=None)
    shaking(do, (0.2, 4.6, 9.8, 8.9), 4, 2, 0.42, "#8A5A3C", 2.0, seed=3)
    shaking(do, (0.2, 0.1, 9.8, 4.4), 4, 2, 0.42, STEEL, 1.35, seed=5)
    do.arrow((5.0, 5.75), (5.0, 3.2), color=HEAT, width=2.4)
    for y, t, colour in ((7.4, r"T_\mathrm{skin} > T_\mathrm{steel}", "ink"), (5.6, r"q\ \text{into the steel}", HEAT), (3.6, r"T_\mathrm{touch} \approx 22\,\mathrm{°C}", "ink")):
        symbols.label((5, y), t, pos="center", color=colour)
    symbols.text((5, 1.6), STRUT + "no flow when equal", color="mutedtext")
