"""E1, Chapter 6, fig:pan-tomato. Iron that goes into food: measured values of Shi and others, 2024.

Left: tomato soup in an iron pot whose surface was hardened with nitrogen, milligrams of iron in a kilogram, after 10 to 60 minutes.
Right: weak citric acid of pH 5.5 at 97 degrees for one hour, milligrams of iron in a litre, in four pots.
"""

from _e1 import page
from _e1_06 import CHAIN, IRON, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as ph

SOUP = ((10, 1.28), (20, 2.19), (30, 3.07), (40, 3.78), (50, 4.46), (60, 5.23))
POTS = (("cast iron", 7.68), ("refined iron", 6.85), ("hardened iron", 6.42), ("stainless steel", 2.84))


@figure("e1-06-tomato-on-iron", size=(FULL, 2.35), kind="graph",
        alt="Left a graph of the iron in tomato soup against the time in a pot of hardened iron. It rises from 1.3 milligrams in a kilogram after 10 "
            "minutes to 5.2 after 60 minutes, a little more slowly at the end. Right four bars for the iron in one litre of weak citric acid after an "
            "hour: cast iron 7.7 milligrams, refined iron 6.9, hardened iron 6.4, stainless steel 2.8.")
def tomato(c):
    page(c, FULL, 2.35)
    p = ph.Frame(c, (0, 60), (0, 6), box=(0.8, 1.2, 5.6, 4.6))
    p.axes("", "", "", "", xticks=[0, 20, 40, 60], yticks=[0, 2, 4, 6])
    p.curve(([t for t, _ in SOUP], [v for _, v in SOUP]), color=CHAIN)
    for t, v in SOUP:
        c.circle(p(t, v), 0.085, fill=CHAIN, color=CHAIN, width=0.4)
    c.text((3.2, 5.6), "in tomato soup", pos="center")
    c.text((0.8, 5.0), "iron, mg in 1 kg", pos="right", gap=0)
    c.text((3.2, 0.35), "time, minutes", pos="center")
    c.text((10.0, 5.6), "in weak citric acid, after an hour", pos="center")
    for i, (name, v) in enumerate(POTS):
        y = 4.1 - 0.85 * i
        long = 3.0 * v / 8
        c.path([(9.1, y), (9.1 + long, y), (9.1 + long, y + 0.5), (9.1, y + 0.5)], closed=True, color=IRON, width=0.7, fill=tint("#5B6470" if i == 3 else IRON, 0.25 if i == 3 else 0.5),
               layer=FILL)
        c.text((8.95, y + 0.25), name, pos="left", gap=0)
        c.text((9.25 + long, y + 0.25), f"{v + 1e-9:.1f} mg", pos="right", gap=0)
    c.text((10.0, 0.75), "iron in one litre", pos="center")
