"""P3, Chapter 1, fig:zer-hand-and-thermometer. The hand on steel and on wood, and a thermometer on both."""

from _p3 import HEAT, STRUT, page
from _p3_01 import BETA_PINE, BETA_STEEL, STEEL, WOOD, display, finger, slab, touch

from chb.figlib import FULL, figure

W, H = FULL, 2.6
S, P = round(touch(BETA_STEEL)), round(touch(BETA_PINE))
assert (S, P) == (22, 30)


@figure("p3-01-hand-and-thermometer", size=(W, H), kind="drawing",
        alt="Left: a finger on steel with a broad arrow of heat into the steel, and the skin goes to 22 degrees; a finger on wood with a narrow arrow, and the skin goes to 30 degrees. Right: a "
            "thermometer on steel and one on wood. No heat flows any more, and both show 20.0 degrees.")
def instruments(c):
    page(c, W, H)
    c.text((3.3, 6.2), STRUT + "the hand: heat flows all the time")
    c.text((10.2, 6.2), STRUT + "the thermometer: the flow has stopped")
    c.segment((6.73, 0.2), (6.73, 6.0), color="light", width=0.6)
    for x, colour, name, value, width in ((1.75, STEEL, "steel, 20 °C", f"skin {S} °C", 5.0), (4.95, WOOD, "wood, 20 °C", f"skin {P} °C", 1.1)):
        slab(c, x - 1.35, 0.9, 2.7, 1.35, colour, grain=colour == WOOD)
        finger(c, x, 2.28, length=2.0, w=0.95)
        c.arrow((x, 2.85), (x, 1.35), color=HEAT, width=width)
        c.text((x, 5.3), STRUT + value, color="ink")
        c.text((x, 0.45), STRUT + name)
    for x, colour, name in ((8.45, STEEL, "steel, 20 °C"), (11.7, WOOD, "wood, 20 °C")):
        slab(c, x - 1.35, 0.9, 2.7, 1.35, colour, grain=colour == WOOD)
        display(c, x + 0.35, 4.0, "20.0 °C", probe=None)
        c.path([(x + 0.35, 3.69), (x + 0.35, 3.0), (x - 0.75, 2.36)], color="muted", width=2.2, smooth=True)
        c.path([(x - 1.0, 2.33), (x + 0.1, 2.33)], color="ink", width=2.6)
        c.text((x, 0.45), STRUT + name)
