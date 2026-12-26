"""P5, Chapter 5, fig:hcl-line-temperature. The logarithms of five divided areas against the height of the lower rung."""

from _p5_05 import FULL, LIGHT, LOST, MARKED, STATE0, Frame, crowd, figure, heat, math, page, say, says, side

H = 3.1


def rung(j):
    return LIGHT[1] * j * (j + 1) - LIGHT[3] * (j * (j + 1)) ** 2


@figure("p5-05-line-gives-the-temperature", size=(FULL, H), kind="graph",
        alt="Five dots on a falling straight line. Across, the height of the lower rung, from 0 to 450 waves in a centimetre. Up, the logarithm of the area divided by J + 1 and by the place, 0 at the first dot and minus 1.68 at the dot of R(6). A dashed line for 298 K falls more steeply, to minus 2.1.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 460), (-2.3, 0), (1.6, 0.75, 12.6, 6.3))
    c.arrow(f(0, 0), f(460, 0) + (0.3, 0), width=0.8)
    for x in range(100, 401, 100):
        c.tick(f(x, 0), (0, 1))
        say(c, *(f(x, 0) + (0, 0.27)), f"{x}", pos="center", size="footnotesize")
    side(c, f, "", (0, -0.5, -1, -1.5, -2), over=0.4)
    say(c, 1.3, 7.2, r"$\ln\dfrac{\mathrm{area}}{(J+1)\,\tilde\nu}$", color="mutedtext")
    say(c, 12.9, 7.05, "height of the lower rung, cm⁻¹", pos="left", color="mutedtext")
    n = crowd(LIGHT[1], 373, LIGHT[3])
    pts = []
    for j in (0, 1, 2, 4, 6):
        pts.append((rung(j), math.log(n[j] / (2 * j + 1) / n[0])))
        c.circle(f(*pts[-1]), 0.09, color=STATE0, fill=STATE0)
        assert abs(pts[-1][1] + rung(j) / heat(373)) < 1e-9
        say(c, *(f(*pts[-1]) + ((-0.25, -0.75) if j == 1 else (0.12, 0.25))), f"R({j})", size="footnotesize")
    c.segment(f(0, 0), f(455, -455 / heat(373)), color=MARKED, width=1.4)
    c.segment(f(0, 0), f(455, -455 / heat(298)), color=LOST, width=1.2, dash="dashed")
    say(c, *(f(300, -300 / heat(373)) + (0.3, 0.3)), "373 K", color=MARKED)
    say(c, *(f(300, -300 / heat(298)) + (-0.35, -0.25)), "298 K", pos="left", color="mutedtext")
    says(c, 1.8, 0.95, "calculated", pos="right")
