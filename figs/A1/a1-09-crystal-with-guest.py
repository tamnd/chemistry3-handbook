"""A1, Chapter 9, fig:grv-crystal-guest. A block of silver chloride with a bromide ion on one of the places for chloride."""

from _a1_09 import AG, CL, GUEST, STRUT, page, tint

from chb.figlib import FULL, figure

WIDE, H = 0.8 * FULL, 2.75
NX, NY, NZ = 6, 5, 4
PLACE = (2, 2)                           # the guest, in the front layer
assert sum(PLACE) % 2 == 0


def shaded(c, x, y, r, colour):
    c.circle((x, y), r, n=48, fill=tint(colour, 0.25), color=colour, width=0.8)
    c.circle((x - 0.28 * r, y + 0.3 * r), 0.36 * r, n=24, fill=tint(colour, 0.6), color=None)


@figure("a1-09-crystal-with-guest", size=(WIDE, H), aspect="auto", kind="molecule-3d",
        alt="A block of balls in space. Small orange silver ions and large blue chloride ions take turns in all three directions. In the front layer one blue ball is replaced by a slightly larger violet one, "
            "a bromide ion.")
def block(c):
    page(c, WIDE, H)
    a, dx, dy = 0.92, 0.42, 0.34
    x0, y0 = 1.0, 0.85
    radius = {"Cl": 0.5 * a * 0.99, "Ag": 0.5 * a * 0.74}
    count = {"Cl": 0, "Ag": 0, "guest": 0}
    for k in range(NZ - 1, -1, -1):
        for j in range(NY):
            for i in range(NX):
                x, y = x0 + i * a + k * dx, y0 + j * a + k * dy
                if k == 0 and (i, j) == PLACE:
                    count["guest"] += 1
                    at = (x, y)
                    continue
                kind = "Cl" if (i + j + k) % 2 == 0 else "Ag"
                count[kind] += 1
                shaded(c, x, y, radius[kind], CL if kind == "Cl" else AG)
    shaded(c, *at, 0.5 * a * 1.08, GUEST)
    assert count["guest"] == 1 and count["Cl"] + 1 == count["Ag"]
    x = 8.35
    for y, colour, r, t in ((4.4, CL, 0.3, "chloride"), (3.6, AG, 0.22, "silver"), (2.8, GUEST, 0.33, "bromide")):
        shaded(c, x, y, r, colour)
        c.text((x + 0.5, y), STRUT + t, pos="right")
