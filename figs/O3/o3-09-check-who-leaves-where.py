"""O3, Chapter 9, fig:cuh-check-who-leaves-where. Three halls with shares in the rooms and numbers at the exits."""

from _o3 import leave
from _o3_09 import A_INK, B_INK, model, page, rooms, say

from chb.figlib import FULL, figure


@figure("o3-09-check-who-leaves-where", size=(FULL, 1.95), kind="drawing",
        alt="Three halls with two rooms each. Hall X: 80 of 100 people in the left room and 20 in the right one, a wide door, exits with 1 "
            "and 16 of 100 per minute. Hall Y: the same shares and exits, and a wall without a door. Hall Z: 70 and 30, a wide door, and 5 "
            "of 100 at each exit.")
def views(c):
    page(c, FULL, 1.95)
    for k, (name, a, b, p, q, wide) in enumerate((("X", 80, 20, 1, 16, True), ("Y", 80, 20, 1, 16, False), ("Z", 70, 30, 5, 5, True))):
        x = 0.85 + 4.45 * k
        left, right, mid = rooms(c, x, 1.55, 2.9, 2.3, wide=wide)
        say(c, x + 1.45, 4.35, f"hall {name}")
        say(c, *left, f"{a}", color=A_INK, size="large")
        say(c, *right, f"{b}", color=B_INK, size="large")
        c.arrow((x + 0.15, mid), (x - 0.6, mid), color=A_INK, width=1.2)
        c.arrow((x + 2.75, mid), (x + 3.5, mid), color=B_INK, width=1.2)
        say(c, x - 0.45, mid + 0.42, f"{p}", color=A_INK)
        say(c, x + 3.35, mid + 0.42, f"{q}", color=B_INK)
        say(c, x + 1.45, 1.1, "wide door" if wide else "a wall", color="mutedtext")
    say(c, 0.2, 0.4, "In the rooms: people of 100. At an exit: how many of 100 leave in a minute.", pos="right", size="footnotesize")
    model(c, 13.3, 0.4)
