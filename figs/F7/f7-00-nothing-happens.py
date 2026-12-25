"""F7, Preface, fig:f7-nothing-happens. A snowflake before and after a turn by 60 degrees, and after one by 40 degrees."""

import math

from _f7 import RIGHT, STRUT, TURN, WRONG, around, page

from chb.figlib import WIDE, figure

ICE = "#5B8DB8"
BRANCH = ((0.42, 0.34), (0.63, 0.26), (0.82, 0.15))                             # how far out on the arm, and how long


def flake(turn):
    """The lines of the flake: six equal arms, each with three pairs of side arms at 60 degrees."""
    out = []
    for k in range(6):
        a = math.radians(90 + 60 * k + turn)
        end = (math.cos(a), math.sin(a))
        out.append(((0.0, 0.0), end))
        for d, long in BRANCH:
            for s in (-1, 1):
                b = a + s * math.pi / 3
                out.append(((d * end[0], d * end[1]), (d * end[0] + long * math.cos(b), d * end[1] + long * math.sin(b))))
    return out


def places(turn):
    return {(round(x + 0.0, 6) + 0.0, round(y + 0.0, 6) + 0.0) for _, (x, y) in flake(turn)}


assert places(0) == places(60) and places(0) != places(40)                      # the claim of the picture
R = 1.35
SHOWN = ((0, 1.75, "before", "", "ink"), (60, 5.4, "after 60°", "the same picture", RIGHT), (40, 9.05, "after 40°", "now you can tell", WRONG))


@figure("f7-00-nothing-happens", size=(WIDE, 1.85), kind="drawing",
        alt="Three drawings of a snowflake with six equal arms. A red dot marks one arm for us. In the first picture it is on the arm that points up. After a turn by 60 degrees it is on the next arm to the left, and the flake covers its old picture. "
            "After a turn by 40 degrees no arm stands where an arm was, and thin grey lines show the old places.")
def flakes(c):
    page(c, WIDE, 1.85)
    y = 2.75
    for turn, x, one, two, ink in SHOWN:
        if turn == 40:
            for k in range(6):
                a = math.radians(90 + 60 * k)
                c.segment((x, y), (x + R * math.cos(a), y + R * math.sin(a)), color="muted", width=0.7, dash="dashed")
        for p, q in flake(turn):
            c.segment((x + R * p[0], y + R * p[1]), (x + R * q[0], y + R * q[1]), color=ICE, width=2.2)
        a = math.radians(90 + turn)
        c.circle((x + 1.13 * R * math.cos(a), y + 1.13 * R * math.sin(a)), 0.1, color=None, fill=WRONG)
        if turn:
            around(c, (x, y), 1.33 * R, 92, turn - 6, TURN)
        c.text((x, 0.82), STRUT + one, gap=0)
        if two:
            c.text((x, 0.35), STRUT + two, color=ink, size="small", gap=0)
