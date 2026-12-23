"""Q1, Chapter 5, fig:hat-both-partners-move. Two bodies with the masses 1 and 4 and their circles around the common centre, at two moments."""

from _q1_05 import GREY, INK, KINETIC, PLUS, WALL, WIDE, math, np, page, text

from chb.figlib import figure

H = 2.6
BIG, SMALL_R = 2.4, 0.6
assert BIG / SMALL_R == 4


@figure("q1-05-both-partners-move", size=(WIDE, H), kind="drawing",
        alt="A large dashed circle and a small one around the same centre. A small body with the mass 1 is on the large circle, and a heavy body with the mass 4 is on the small one, exactly on the other side of the centre. Arrows show that both go "
            "around in the same sense. Pale copies show them a moment earlier.")
def pair(c):
    page(c, WIDE, H)
    x0, y0 = 3.4, 3.3
    ring = np.linspace(0, 2 * math.pi, 121)
    for r in (BIG, SMALL_R):
        c.path([(x0 + r * math.cos(t), y0 + r * math.sin(t)) for t in ring], color=WALL, width=0.8, dash="dashed")
    for deg, pale in ((-25, True), (35, False)):
        u = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        a, b = (x0 + BIG * u[0], y0 + BIG * u[1]), (x0 - SMALL_R * u[0], y0 - SMALL_R * u[1])
        c.segment(a, b, color=GREY if pale else INK, width=0.6 if pale else 1.0)
        for p, r, col in ((a, 0.17, KINETIC), (b, 0.27, PLUS)):
            c.circle(p, r, n=40, color=col, fill="white" if pale else col, width=0.8)
    c.arc((x0, y0), BIG + 0.35, 45, 80, color=KINETIC, width=1.4, arrow="->")
    c.arc((x0, y0), SMALL_R + 0.45, 225, 265, color=PLUS, width=1.4, arrow="->")
    c.segment((x0 - 0.1, y0), (x0 + 0.1, y0), color=INK, width=1.4)
    c.segment((x0, y0 - 0.1), (x0, y0 + 0.1), color=INK, width=1.4)
    text(c, 6.6, 5.1, "mass 1: a large circle", KINETIC, "right", gap=0)
    text(c, 6.6, 1.9, "mass 4: a small circle", PLUS, "right", gap=0)
    text(c, 6.6, 3.5, "the common centre", INK, "right", gap=0)
    text(c, 6.6, 3.05, "stays at rest", INK, "right", gap=0)
