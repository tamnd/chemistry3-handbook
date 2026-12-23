"""S13, Chapter 7, fig:roo-house-with-floors. The picture of the house: floor, flat, room."""

from _s13 import page
from _s13_07 import ROOMS, SUB, flat

from chb.figlib import FULL, figure, tint

FLOORS = (("1s",), ("2s", "2p"), ("3s", "3p", "3d"))
WALL = "#4B5563"


@figure("s13-07-house-with-floors", size=(FULL, 2.75), kind="drawing",
        alt="A house with three floors. Floor 1 has one flat with one room, 1s. Floor 2 has the flats 2s with one room and 2p with three rooms. Floor 3 "
            "has 3s with one room, 3p with three and 3d with five. Words at the side: a floor is a shell, a flat is a subshell, a room is an "
            "orbital, and two electrons fit into a room.")
def house(c):
    page(c, FULL, 2.75)
    side, high, x0, w = 0.62, 1.55, 0.9, 7.35
    for k, names in enumerate(FLOORS):
        y = 0.25 + high * k
        c.path([(x0, y), (x0 + w, y), (x0 + w, y + high), (x0, y + high)], closed=True, color=WALL, width=1.4, fill="#F9FAFB", layer=0)
        c.label((x0 - 0.42, y + high / 2), str(k + 1), pos="center", size="Large")
        x = x0 + 0.35
        for name in names:
            n = ROOMS[name[1]]
            c.rounded_rect(x - 0.12, y + 0.12, x + n * side + 0.12, y + high - 0.22, 0.08, color=SUB[name[1]], width=0.8, fill=tint(SUB[name[1]], 0.93))
            flat(c, x, y + 0.62, name, side=side)
            x += n * side + 0.5
    top = 0.25 + 3 * high
    c.path([(x0 - 0.3, top), (x0 + w / 2, top + 1.7), (x0 + w + 0.3, top)], closed=True, color=WALL, width=1.4, fill="#E5E7EB", layer=0)
    for y, a, b in ((5.55, "floor", "shell"), (4.55, "flat", "subshell"), (3.55, "room", "orbital")):
        c.text((8.75, y), a, pos="right")
        c.arrow((10.1, y), (10.75, y), color="ink", width=0.9)
        c.text((10.85, y), rf"\textbf{{{b}}}", pos="right")
    c.text((8.75, 2.45), "A room has two places.", pos="right", size="footnotesize")
    c.text((8.75, 1.55), "Where the picture fails:", pos="right", size="footnotesize", color="#BE123C")
    c.text((8.75, 1.05), "a room has walls,", pos="right", size="footnotesize", color="#BE123C")
    c.text((8.75, 0.55), "an orbital has none.", pos="right", size="footnotesize", color="#BE123C")
