"""F2, Chapter 3, fig:eha-hood-in-section. A fume hood from the side, with a person in front of it and the way of the air."""

from _f2_03 import STEEL, flask, hood, person, stream, vapour

from chb.figlib import WIDE, figure


@figure("f2-03-hood-in-section", size=(WIDE, 3.1), kind="drawing",
        alt="A box in section. On the left a person stands and reaches in through the opening under a glass window, the sash. A flask stands well inside. Arrows go from the "
            "room through the opening, over the floor to a slot at the bottom of a second wall at the back, the baffle, and to a slot at its top. Behind the baffle they go up "
            "into the duct, where a label says that they go to the fan and the roof.")
def section(c):
    c.view(0, 10.7, 0, 7.8)
    at = (4.2, 1.15)
    hood(c, at, sash=1.7)
    stream(c, at, 1.0)
    person(c, (3.0, 3.15), 1.0, reach=(2.35, -1.2))
    flask(c, (5.95, 1.15))
    vapour(c, (5.95, 2.0), [(0, 0.1), (0.12, 0.3), (-0.06, 0.45), (0.3, 0.62), (0.45, 0.95), (0.2, 1.2), (0.5, 1.6)])
    for y, words, x in ((3.6, "sash", 4.32), (4.6, "baffle", 6.85), (1.42, "lower slot", 6.95), (5.5, "upper slot", 5.98)):
        if words == "sash":
            c.segment((x, y + 1.0), (3.4, 5.45), color=STEEL, width=0.6)
            c.text((3.4, 5.45), words, pos="above", gap=2)
        else:
            c.segment((x, y - (0.25 if words == "upper slot" else 0)), (7.75, y), color=STEEL, width=0.6)
            c.text((7.8, y), words, pos="right", gap=2)
    c.text((7.2, 6.75), "duct, to the fan and the roof", pos="right", gap=2)
    c.text((1.0, 1.75), "air of the room", pos="above", gap=2)
