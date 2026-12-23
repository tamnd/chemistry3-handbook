"""S2, Chapter 1, fig:pud-sock-in-three-places. Three equal wet socks: in a cupboard, in a room, on a line in the wind."""

from _s2 import INK, Art, box, dense, floor, gust, page, pattern, peg, sock, strip, thing, yard
from _s2_01 import grass

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-sock-in-three-places", size=(FULL, 2.9), kind="drawing",
        alt="Three pictures with the same wet red sock. One: the sock hangs in a cupboard of wood, and the door is nearly shut. Two: the sock hangs on a "
            "hook in a room. Three: the sock hangs on a line in the yard, the Sun shines, and the wind blows it to the side.")
def sock_in_three_places(c):
    page(c, FULL, 2.9)
    one, two, three = strip(c, 3, FULL, 2.9)
    x, y = one[0], one[1]
    floor(c, one, 1.0)
    a = Art(c)
    a.shape(box(x + 0.5, y + 0.7, x + 3.75, y + 6.1, 0.08), "#DDAE74", "#7A4B22", 1.6)
    a.shape(box(x + 0.75, y + 0.95, x + 3.5, y + 5.85, 0.04), "#5B4632", "#7A4B22", 1.2)
    a.stroke([(x + 0.75, y + 5.2), (x + 3.5, y + 5.2)], "#C9B99C", 3.0, soft=False)
    sock(Art(c, (x + 1.45, y + 5.1), 1.25), drops=2)
    door = dense([(x + 2.75, y + 0.95), (x + 3.95, y + 0.55), (x + 3.95, y + 6.25), (x + 2.75, y + 5.85)])
    a.shape(door, "#DDAE74", None)
    pattern(a, door, "wood", 90)
    a.c.path(door, closed=True, color="#7A4B22", width=1.6)
    a.dot((x + 2.98, y + 3.3), 0.1, "#F6C34C", "#7A4B22", 1.0)
    x, y = two[0], two[1]
    floor(c, two, 1.0)
    thing(Art(c, (x + 3.05, y + 3.5), 0.72), "window", "glass")
    thing(Art(c, (x + 3.1, y + 0.6), 0.85), "chair", "wood")
    a.shape(box(x + 0.75, y + 5.3, x + 1.75, y + 5.6, 0.05), "#DDAE74", "#7A4B22", 1.2)
    a.dot((x + 1.25, y + 5.28), 0.09, INK)
    sock(Art(c, (x + 1.25, y + 5.1), 1.25), drops=2)
    x, y = three[0], three[1]
    yard(c, three, 1.6, sun=(x + 3.4, y + 6.3), n=3)
    grass(a, (x + 0.5, x + 2.2, x + 3.7), y + 1.6)
    a.stroke([(x + 0.02, y + 5.35), (x + 2.1, y + 5.1), (x + 4.23, y + 5.35)], INK, 2.0)
    g = Art(c, (x + 1.35, y + 5.1), 1.25, turn=24)
    sock(g, drops=2)
    peg(g.sub((-0.12, 0.05), 1.2))
    gust(Art(c, (x + 0.25, y + 2.45), 1.1), 1.5)
