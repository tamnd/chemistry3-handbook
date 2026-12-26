"""P5, Chapter 2, fig:jmp-aerial. A dipole that turns, at five moments, and the shadow of its arrow on a wall."""

from _p5_02 import FULL, GREY, TURN, atom, figure, math, page, say, says, tint

H = 2.05
R = 0.62


@figure("p5-02-turning-dipole-is-an-aerial", size=(FULL, H), kind="drawing",
        alt="Five moments of a molecule with an arrow from its minus end to its plus end. It turns from up over level to down. Beside each a wall with the shadow of the arrow: long and up, short and up, a point, short and down, long and down.")
def draw(c):
    page(c, FULL, H)
    y = 3.0
    for k in range(5):
        t = math.radians(90 - 45 * k)
        x = 0.95 + 2.72 * k
        u = (math.cos(t), math.sin(t))
        c.circle((x, y), 0.95 * R, color="light", width=0.7)
        c.segment((x - R * u[0], y - R * u[1]), (x + R * u[0], y + R * u[1]), color=GREY, width=2.0)
        atom(c, x - R * u[0], y - R * u[1], "Cl", 0.27)
        atom(c, x + R * u[0], y + R * u[1], "H", 0.19)
        w = x + 1.35
        c.rounded_rect(w - 0.17, y - 1.05, w + 0.17, y + 1.05, 0.05, color=GREY, width=0.7, fill=tint(GREY, 0.75))
        if abs(u[1]) > 1e-9:
            c.arrow((w, y - 0.8 * u[1]), (w, y + 0.8 * u[1]), color=TURN, width=1.8)
        else:
            c.circle((w, y), 0.07, color=TURN, width=0.5, fill=TURN)
    c.arrow((0.4, 1.35), (12.9, 1.35), color=GREY, width=0.8)
    say(c, 12.9, 1.0, "time", pos="left", color="mutedtext")
    say(c, 0.4, 0.85, "grey: the wall", color=GREY)
    say(c, 3.2, 0.85, "green: the shadow of the dipole", color=TURN)
    say(c, 0.4, 4.75, "the molecule and its dipole have the same length at each moment", color="mutedtext")
    says(c, 13.3, 0.3, "drawn")
