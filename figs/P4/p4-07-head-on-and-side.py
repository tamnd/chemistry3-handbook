"""P4, Chapter 7, fig:hit-side. Three meetings with one speed: head on, half to the side and nearly past, with the energy along the line."""

from _p4_07 import FULL, INK, ONE, OTHER, READY, SMALL, ball, both, label, math, np, page, tint

from chb.figlib import figure

H = 2.35


@figure("p4-07-head-on-and-side", size=(FULL, H), kind="drawing",
        alt="Three meetings of two balls with the same speed. In the first the way goes through the centre of the other ball, and all of the energy lies "
            "along the line of the centres. In the second it goes half a diameter past the centre, and 75 percent lie along the line. In the third it goes "
            "0.9 diameters past, and 19 percent do.")
def head_on_and_side(c):
    page(c, FULL, H)
    r0, y, v = 0.62, 2.55, 1.45
    for i, b in enumerate((0, 0.5, 0.9)):
        qx = 3.05 + 4.45 * i
        d = 2 * r0
        u = np.array([math.sqrt(1 - b * b), -b])                  # from the flying ball to the other one
        q = np.array([qx, y])
        p = q - d * u
        ball(c, *q, r0, OTHER, centre=True)
        ball(c, *p, r0, ONE, centre=True)
        c.segment(tuple(p - 0.95 * u), tuple(q + 1.0 * u), color="muted", width=0.6, dash="dashed")
        c.arrow((p[0] - v, p[1]), tuple(p), color=INK, width=1.4)
        if b:
            c.arrow(tuple(p - v * u[0] * u), tuple(p), color=READY, width=1.8)
            c.segment((p[0], p[1]), (qx + 0.95, p[1]), color=INK, width=0.6, dash="dotted")
            both(c, (qx + 0.8, y), (qx + 0.8, p[1]), r"$b$", INK, 3, "right", size=SMALL)
            c.segment((qx, y), (qx + 0.9, y), color="muted", width=0.5)
        else:
            c.arrow((p[0] - v, p[1]), tuple(p), color=READY, width=1.8)
        x0 = qx - 2.1
        e = 1 - b * b
        label(c, x0 + 1.5, 5.25, r"$b=0$" if not b else f"$b={b}\\,d$", INK, "center", size="")
        c.polygon([(x0, 0.85), (x0 + 3, 0.85), (x0 + 3, 1.13), (x0, 1.13)], color=READY, width=0.6, fill="white")
        c.polygon([(x0, 0.85), (x0 + 3 * e, 0.85), (x0 + 3 * e, 1.13), (x0, 1.13)], color=READY, width=0.6, fill=tint(READY, 0.4))
        label(c, x0 + 1.5, 0.45, f"{100 * e:.0f}\\,\\% along the line", READY, "center")
