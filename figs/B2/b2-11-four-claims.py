"""B2, Chapter 11, fig:mtc-four-claims. What must be true, and what would show that it is wrong."""

from _b2_11 import GREY, PROTON, SMALL, WRONG, atp, card, cross, heat, lines, machine, page, proton, rect, say, small, tint, wall, wheel
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-11-four-claims", size=(FULL, H), kind="drawing",
        alt="Four cards. One: a closed sac with a crossed-out hole, the wall is closed; wrong if a sac with a hole makes ATP as before. Two: a "
            "machine that pushes a hydrogen ion out, the chain pumps; wrong if the water outside does not become acidic. Three: a wheel with ATP "
            "beside it, a wheel makes ATP; wrong if a push by hand makes no ATP. Four: a wall with a leak and a crossed-out ATP; wrong if ATP is "
            "made without a push.")
def draw(c):
    page(c, FULL, H)
    from_x = (1.75, 5.12, 8.49, 11.86)
    heads = ("1. The wall is closed", "2. The chain pumps", "3. A wheel makes ATP", "4. No push, no ATP")
    wrongs = (("a sac with a hole", "makes ATP as before"), ("the water outside", "does not get acidic"),
              ("a push by hand", "makes no ATP"), ("the push is gone,", "and ATP still comes"))
    for x, t, w in zip(from_x, heads, wrongs, strict=True):
        card(c, x - 1.6, 0.25, x + 1.6, 7.35)
        say(c, x, 6.95, t, size=SMALL)
        c.segment((x - 1.45, 2.35), (x + 1.45, 2.35), color="light", width=0.8)
        say(c, x, 1.95, "It is wrong if", color=WRONG)
        lines(c, x, 1.4, w, line=0.48)
    x = from_x[0]
    c.circle((x, 4.6), 1.15, fill=tint(GREY, 0.55), color=GREY, width=1.2)
    c.circle((x, 4.6), 0.93, fill="white", color=GREY, width=1.2)
    for u, v in ((-0.3, 0.25), (0.35, 0.1), (0.0, -0.4)):
        proton(c, x + u, 4.6 + v)
    for u in (-1.35, 1.35):
        proton(c, x + u, 5.6)
    rect(c, x - 0.2, 3.3, x + 0.2, 3.8, "white")
    cross(c, x, 3.55, 0.24)
    x = from_x[1]
    wall(c, x - 1.4, x + 1.4, 4.1, 4.95, 0.09, back=False)
    machine(c, x - 0.45, 3.8, x + 0.45, 5.25)
    c.arrow((x, 3.35), (x, 5.75), color=PROTON, width=2.0)
    proton(c, x, 6.05)
    proton(c, x, 3.05)
    for u, v in ((-1.1, 5.6), (-0.65, 5.95), (0.7, 5.75), (1.15, 6.1)):
        proton(c, x + u, v)
    x = from_x[2]
    wall(c, x - 1.4, x + 1.4, 4.9, 5.7, 0.09, back=False)
    wheel(c, x - 0.1, 5.3, 0.62)
    c.arrow((x + 0.57, 6.4), (x + 0.57, 5.8), color=PROTON, width=1.6)
    c.arrow((x + 0.42, 4.75), (x + 0.42, 4.2), color=PROTON, width=1.6)
    atp(c, x - 1.15, 3.7, 0.26, "")
    say(c, x - 1.15, 3.2, "ATP", size=SMALL)
    x = from_x[3]
    wall(c, x - 1.4, x - 0.05, 4.9, 5.7, 0.09, back=False)
    wall(c, x + 0.35, x + 1.4, 4.9, 5.7, 0.09, back=False)
    c.arrow((x + 0.15, 6.2), (x + 0.15, 4.35), color=PROTON, width=2.0)
    proton(c, x + 0.15, 6.45)
    proton(c, x + 0.15, 4.05)
    small(c, x - 0.75, 5.3, 270, 0.36)
    atp(c, x - 0.75, 3.5, 0.3, "")
    cross(c, x - 0.75, 3.5, 0.36)
    heat(c, x + 0.85, 3.8, 3, 0.7)
