"""F2, Chapter 14, fig:emg-when-to-leave. Four rooms from the side: fire, person and door."""

from _f2_14 import BAD, CLOTH, GOOD, STEEL, WOOD, door_side, flame, person, smoke, table, tint, words

from chb.figlib import FULL, figure

ARMS = [[(-0.12, 0.7), (-0.17, 0.56), (-0.14, 0.44)], [(0.12, 0.7), (0.17, 0.56), (0.14, 0.44)]]


def basket(c, x, y):
    c.polygon([(x - 0.27, y), (x + 0.27, y), (x + 0.36, y + 0.62), (x - 0.36, y + 0.62)], fill=tint(STEEL, 0.5), color="ink", width=0.9)


@figure("f2-14-when-to-leave", size=(FULL, 3.55), kind="drawing",
        alt="Four rooms from the side. 1: a waste basket burns at the left, a person stands in the middle, and the door is behind the person at the right: small, and the way out is free. 2: a whole bench burns: too large. 3: a waste basket burns between the person and the door: the way out can close. 4: a layer of smoke hangs under the ceiling: the air harms before the fire does. Under rooms 2 to 4 stands: leave.")
def rooms(c):
    c.view(0, 13.4, 0, 8.97)
    data = ((0, 1, "Small, and the way to the door is free.", "Only a trained person, after the alarm", GOOD), (1, 1, "Larger than a waste basket.", "Leave", BAD),
            (0, 0, "Small, but between person and door.", "Leave, by the other way out", BAD), (1, 0, "Smoke in the air.", "Leave, and stay low", BAD))
    for n, (i, j, head, verdict, colour) in enumerate(data):
        x, y = 0.1 + 6.75 * i, 1.05 + 4.55 * j
        w, h = 6.45, 3.2
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="white", width=1.3)
        if n == 3:
            smoke(c, x + 0.03, x + w - 0.03, y + 1.75, y + h - 0.03)
        door_side(c, x + 5.6, y, h=2.35, w=1.05)
        if n == 0:
            basket(c, x + 1.1, y)
            flame(c, x + 1.1, y + 0.5, 0.85)
            person(c, x + 3.4, y, 2.15, cloth=CLOTH[0], arms=ARMS)
            c.path([(x + 3.9, y + 0.55), (x + 4.95, y + 0.55)], color=GOOD, width=1.8, arrow="->")
        elif n == 1:
            table(c, x + 0.3, x + 2.7, y + 1.0, floor=y, colour=WOOD)
            for u, s in ((0.6, 1.1), (1.15, 1.6), (1.75, 1.9), (2.35, 1.3)):
                flame(c, x + u, y + 0.95, s)
            person(c, x + 4.1, y, 2.15, cloth=CLOTH[0], arms=ARMS)
        elif n == 2:
            basket(c, x + 3.4, y)
            flame(c, x + 3.4, y + 0.5, 0.85)
            person(c, x + 1.3, y, 2.15, cloth=CLOTH[0], arms=ARMS)
        else:
            basket(c, x + 1.0, y)
            flame(c, x + 1.0, y + 0.5, 0.6)
            person(c, x + 3.6, y, 2.15, cloth=CLOTH[0], arms=ARMS)
        c.circle((x + 0.38, y + h - 0.38), 0.25, fill="ink", color=None)
        c.text((x + 0.38, y + h - 0.38), r"\textbf{" + str(n + 1) + "}", color="white", gap=0)
        words(c, x + w / 2, y - 0.28, head, size="footnotesize")
        words(c, x + w / 2, y - 0.7, r"\textbf{" + verdict + "}", size="footnotesize", color=colour)
