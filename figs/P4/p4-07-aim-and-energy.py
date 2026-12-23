"""P4, Chapter 7, fig:hit-aim. The still picture of the moving figure: 100 kJ/mol against a threshold of 50, half a diameter to the side."""

from _p4_07 import FULL, INK, ONE, OTHER, READY, SHAPE, WARM, ball, bar, label, math, np, page, tint

from chb.figlib import figure

H = 3.05
E, AIM, GATE = 100, 0.5, 50
LINE, SPOT = E * (1 - AIM ** 2), math.sqrt(1 - GATE / E)
assert (LINE, round(SPOT, 2)) == (75, 0.71)


@figure("p4-07-aim-and-energy", size=(FULL, H), kind="drawing",
        alt="On the left two balls touch, and the way of the flying one goes half a diameter past the centre of the other. In the middle the target disc "
            "with a green good spot of 0.71 diameters and the point of this meeting inside it. On the right two bars: 75 kJ/mol along the line, above the "
            "threshold of 50.")
def aim_and_energy(c):
    page(c, FULL, H)
    r0, q = 0.72, np.array([3.35, 3.3])
    u = np.array([math.sqrt(1 - AIM ** 2), -AIM])
    p = q - 2 * r0 * u
    ball(c, *q, r0, OTHER, centre=True)
    ball(c, *p, r0, ONE, centre=True)
    c.segment(tuple(p - 1.1 * u), tuple(q + 1.1 * u), color="muted", width=0.6, dash="dashed")
    c.arrow((p[0] - 1.5, p[1]), tuple(p), color=INK, width=1.4)
    c.arrow(tuple(p - 1.5 * u[0] * u), tuple(p), color=READY, width=1.8)
    label(c, 2.5, 6.6, "the meeting", INK, "center")
    c.circle((7.0, 3.3), 1.55, n=60, color=INK, width=1.1, fill=tint(INK, 0.88))
    c.circle((7.0, 3.3), 1.55 * SPOT, n=60, color=SHAPE, width=1.0, fill=tint(SHAPE, 0.6))
    c.point((7.0, 3.3 + 1.55 * AIM), color=ONE, r=2.6)
    label(c, 7.0, 6.6, "the target, seen along the way", INK, "center")
    label(c, 7.0, 2.9, "good spot", SHAPE, "center")
    label(c, 7.0, 1.2, f"up to {SPOT:.2f} $d$", SHAPE, "center")
    x0, k = 10.2, 4.0 / 120
    for x, e, col, word in ((x0 + 0.5, E, INK, "all"), (x0 + 1.9, LINE, READY, "along the line")):
        bar(c, x, 1.5, 0.8, e * k, col, 0.55)
        label(c, x, 1.5 + e * k, f"{e:.0f}", col, "above", 3, size="")
        label(c, x, 1.15, word, col, "center")
    c.segment((x0 - 0.1, 1.5 + GATE * k), (x0 + 2.6, 1.5 + GATE * k), color=WARM, width=1.0, dash="dashed")
    label(c, x0 + 2.65, 1.5 + GATE * k + 0.2, "50", WARM)
    c.segment((x0 - 0.1, 1.5), (x0 + 2.6, 1.5), color="muted", width=0.7)
    label(c, x0 + 1.2, 6.6, "energy, kJ/mol", INK, "center")
    label(c, 6.7, 0.4, "75 is more than 50: this meeting can react", SHAPE, "center")
