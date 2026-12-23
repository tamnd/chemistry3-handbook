"""S13, Chapter 1, fig:ray-other-mass. Three masses with the charge -1 and the same speed between the same plates: the bend goes
as 1, 1/2, 1/4. The still picture of interactive/same-push-other-mass."""

from _s13_01 import ELECTRON, WIDE, bend, electron, figure, page, plate


@figure("s13-01-same-push-other-mass", size=(WIDE, 2.0), kind="graph",
        alt="Three paths start at the same place between two plates, the upper one plus. The path of mass 1 ends 4 steps up on a scale, "
            "that of mass 2 ends 2 steps up, and that of mass 4 ends 1 step up. Each has a ball with a minus, and the heavier balls "
            "are drawn larger.")
def masses(c):
    page(c, WIDE, 2.0)
    y, x0, x1, xs, one = 1.35, 1.4, 3.6, 7.2, 0.78
    plate(c, x0, x1, y + 1.0, 0.2, 1)
    plate(c, x0, x1, y - 0.85, 0.2, -1)
    c.segment((0.4, y), (x0, y), color=ELECTRON, width=1.5)
    c.segment((x0, y), (xs, y), color="muted", width=0.7, dash="dashed")
    c.segment((xs, y - 0.2), (xs, y + 4.3 * one), color="ink", width=1.0)
    for k in range(5):
        c.segment((xs - 0.08, y + k * one), (xs + 0.08, y + k * one), color="ink", width=0.7)
    for m, r in ((1, 0.13), (2, 0.18), (4, 0.25)):
        up = 4 / m * one
        pts = bend(x0, x1, y, up / (xs - (x0 + x1) / 2), xs)
        c.path(pts, color=ELECTRON, width=1.2)
        electron(c, *pts[-1], r)
        c.text((xs + 0.35, y + up), f"mass {m}, bend {4 // m}", pos="right", gap=0)
