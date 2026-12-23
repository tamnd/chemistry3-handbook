"""P3, Chapter 2, fig:acc-problem-fridge. An open fridge in a closed kitchen, with one border around each."""

from _p3 import HEAT, STRUT, WORK, page, tint
from _p3_02 import COOL, STEEL
from _p3_border import border

from chb.figlib import FULL, figure

W, H = FULL, 2.7


@figure("p3-02-problem-two-borders", size=(W, H), kind="drawing",
        alt="A closed kitchen with a dashed border around it. In it stands a fridge with an open door and its own dashed border. An arrow of 100 watts comes from outside to the motor of the fridge. Heat goes from the kitchen into the cold "
            "inside, and heat comes out at the back.")
def borders(c):
    page(c, W, H)
    border(c, 7.55, 3.05, 10.6, 5.4, name="border 2: the kitchen, 50 m³ of air")
    border(c, 6.9, 2.6, 4.1, 3.7, name="border 1: the fridge", fill="white")
    c.polygon([(5.9, 1.0), (7.9, 1.0), (7.9, 4.2), (5.9, 4.2)], fill=tint(STEEL, 0.75), color=STEEL, width=1.2)
    c.polygon([(6.1, 1.75), (7.72, 1.75), (7.72, 4.02), (6.1, 4.02)], fill=tint(COOL, 0.82), color=COOL, width=0.8)
    for y in (2.5, 3.25):
        c.segment((6.1, y), (7.72, y), color=COOL, width=0.8)
    c.polygon([(7.9, 1.0), (8.6, 1.25), (8.6, 4.45), (7.9, 4.2)], fill=tint(STEEL, 0.55), color=STEEL, width=1.2)
    c.circle((6.9, 1.38), 0.24, color=STEEL, width=1.0, fill="white")
    c.text((6.9, 1.38), "M")
    c.arrow((0.6, 1.38), (6.6, 1.38), color=WORK, width=2.2)
    c.text((0.35, 1.75), STRUT + "100 W", pos="right", gap=0, color=WORK)
    c.arrow((10.1, 3.0), (7.2, 3.0), color=HEAT, width=1.8)
    c.text((10.2, 3.0), STRUT + "heat into the cold", pos="right", gap=0, color=HEAT)
    c.arrow((5.85, 3.6), (4.0, 3.6), color=HEAT, width=2.8)
    c.text((3.9, 3.95), STRUT + "heat", pos="left", gap=0, color=HEAT)
    c.text((3.9, 3.5), STRUT + "from the", pos="left", gap=0, color=HEAT)
    c.text((3.9, 3.05), STRUT + "back", pos="left", gap=0, color=HEAT)
