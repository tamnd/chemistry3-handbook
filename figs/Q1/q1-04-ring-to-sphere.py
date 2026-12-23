"""Q1, Chapter 4, fig:vib-ring-to-sphere. Two waves around a ring, and a function with J = 2 on a ball."""

from _q1_04 import FULL, INK, KINETIC, MINUS, PLUS, globe, great, math, np, page, text, tint

from chb.figlib import figure

H = 2.7
WAVES = 2
VIEW = (-35, 22)


@figure("q1-04-ring-to-sphere", size=(FULL, H), kind="orbital",
        alt="Left, a grey ring seen from above. A wave runs around it and closes after two full waves: two hills outside of the ring, blue, and two valleys inside of it, orange and dashed. Right, a ball with blue caps at the poles "
            "and an orange belt around the middle, with some great circles.")
def closing(c):
    page(c, FULL, H)
    x0, y0, r = 3.4, 3.65, 2.0
    c.circle((x0, y0), r, n=140, color=INK, width=0.6)
    for k in range(2 * WAVES):
        a = [(k - 0.5) * math.pi / WAVES + t for t in np.linspace(0, math.pi / WAVES, 60)]
        pts = [(x0 + (r + 0.62 * math.cos(WAVES * t)) * math.cos(t), y0 + (r + 0.62 * math.cos(WAVES * t)) * math.sin(t)) for t in a]
        back = [(x0 + r * math.cos(t), y0 + r * math.sin(t)) for t in reversed(a)]
        col = PLUS if k % 2 == 0 else MINUS
        c.path(pts + back, closed=True, color=None, fill=tint(col, 0.8))
        c.path(pts, color=col, width=1.8, dash="solid" if k % 2 == 0 else "dashed")
    c.path([(x0 + 1.2 * math.cos(t), y0 + 1.2 * math.sin(t)) for t in np.linspace(0.3, 5.6, 60)], color=KINETIC, width=1.2, arrow="->")
    text(c, x0, y0, "once around", KINETIC)
    text(c, x0, 0.45, "ring, two waves", INK)
    x1, r = 10.0, 2.45
    globe(c, (x1, y0), r, 2, 0, view=VIEW, step=6)
    for n in ((0, 0, 1), (1, 0, 0), (0, 1, 0)):
        great(c, (x1, y0), r, VIEW, n, width=0.7, back=False)
    text(c, x1, 0.45, "ball, $J = 2$, $M = 0$", INK)
