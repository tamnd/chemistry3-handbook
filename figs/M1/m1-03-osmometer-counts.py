"""M1, Chapter 3, fig:avg-osmometer. The same mass in many short chains and in a few long ones, and how high each lifts the liquid."""

from _m1_03 import FULL, GREY, INK, LIQUID, MASS, NUM, bold, coil, figure, page, places, rect, say

MANY, FEW = 8, 2                                        # chains with the same mass in all: 8 of length 3 and 2 of length 12
assert MANY * 3 == FEW * 12
CM = 0.36                                               # height of the liquid for each chain


def vessel(c, x, y, chains, ink, r, seed):
    w, h, room = 5.6, 2.1, 3.7
    mid, top, px, high = x + w / 2, y + h, x + 0.78 * w, CM * chains
    rect(c, x, y, x + w, top, None, LIQUID, 0)
    rect(c, px - 0.16, top, px + 0.16, top + high, None, "#A9CFE6", 0)
    c.segment((px - 0.16, top + high), (px + 0.16, top + high), color=INK, width=1.6)
    c.path([(px - 0.16, top + room), (px - 0.16, top), (mid, top), (mid, top + 0.25)], color=GREY, width=1.3)
    c.path([(px + 0.16, top + room), (px + 0.16, top), (x + w, top), (x + w, y), (x, y), (x, top + 0.25)], color=GREY, width=1.3)
    c.segment((x, top), (mid, top), color="#7FA8C4", width=0.9)
    for k in range(9):
        a = y + h * k / 9
        c.segment((mid, a + 0.05), (mid, a + h / 9 - 0.05), color=INK, width=2.2)
    for k, (a, b) in enumerate(places(seed, (mid + r + 0.12, y + r + 0.1, x + w - r - 0.1, top - r - 0.1), chains, 1.75 * r)):
        coil(c, a, b, r, seed + k, ink, 1.4)
    c.segment((px + 0.3, top), (px + 0.75, top), color=GREY, width=0.8)
    c.segment((px + 0.3, top + high), (px + 0.75, top + high), color=GREY, width=0.8)
    c.arrow((px + 0.55, top), (px + 0.55, top + high), color=ink, width=1.4)
    say(c, x + 0.3, top + 3.2, [bold(f"{chains} chains")], pos="right", color=ink, size="small")
    say(c, x + w / 4, y + h / 2 + 0.2, ["pure", "solvent"], color=GREY)


@figure("m1-03-osmometer-counts", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="Two vessels, each with a wall with fine holes. Left of the wall is pure solvent, right of it a solution with a pipe on top. In the first there are 8 small coils and the liquid in the pipe stands high. In the second there are 2 large coils "
            "and it stands a quarter as high.")
def osmometers(c):
    page(c, FULL, 2.6)
    vessel(c, 0.3, 0.3, MANY, NUM, 0.27, 11)
    vessel(c, 7.4, 0.3, FEW, MASS, 0.56, 4)
    say(c, 0.6, 5.1, ["each as long", "as three beads"], pos="right", color=GREY)
    say(c, 7.7, 5.1, ["each as long", "as twelve beads"], pos="right", color=GREY)
