"""P5, Chapter 8, fig:fcp-edge. The lines of the band to v' = 30 against the turning number, and their sum."""

from _p5_08 import FULL, GREY, JUMP, TURN, Frame, W, figure, hill, math, np, page, say, says
from _p5_iodine import turn_lower, turn_upper

H = 3.35
B1, B0 = turn_upper(30), turn_lower(0)
KT = 0.69503 * 295


def lines():
    """(J, distance from the origin, weight) for the lines up and down of a molecule with the turning number J."""
    out = []
    for J in range(131):
        crowd = (2 * J + 1) * math.exp(-B0 * J * (J + 1) / KT)
        for K in (J + 1, J - 1):
            if K >= 0:
                out.append((J, B1 * K * (K + 1) - B0 * J * (J + 1), crowd * max(J, K) / (2 * J + 1), K > J))
    return out


@figure("p5-08-edge-of-a-band", size=(FULL, H), kind="graph",
        alt="Above, dots for the lines of one band: the turning number J upwards, the distance from the edge to the right. The dots begin near the edge at the right, turn back at once, and run in a bow to the left, further for larger J. Below, their sum: a curve that is steep on the right at the edge and has a long foot to the left.")
def draw(c):
    page(c, FULL, H)
    all_lines = lines()
    f = Frame(c, (-200, 12), (0, 110), (1.35, 4.0, 13.0, 7.75))
    c.segment(f(-200, 0), f(12, 0), color=GREY, width=0.7)
    c.segment(f(-200, 0), f(-200, 110), width=0.9)
    for J in (0, 50, 100):
        c.segment(f(-200, J), f(-200, J) + (-0.1, 0), width=0.8)
        say(c, *(f(-200, J) + (-0.18, 0)), str(J), pos="left", size="footnotesize")
    for J, k, _, up in all_lines:
        if J <= 108 and k > -199:
            c.circle(f(k, J), 0.028, color=JUMP if up else TURN, width=0.3, fill=JUMP if up else TURN)
    say(c, *(f(-196, 104)), "turning number $J$", color="mutedtext")
    p = [k for J, k, _, up in all_lines if J == 52]
    assert -41 < max(p) < -36 or -45 < min(p) < -36
    c.segment(f(-200, 52), f(min(p), 52), color=GREY, width=0.7, dash="dashed")
    say(c, *(f(-196, 58)), "$J = 52$, the most common", color=GREY)
    x = np.arange(-200, 12, 0.25)
    y = sum(w * np.exp(-((x - k) ** 2) / 2 / 1.2**2) for _, k, w, _ in all_lines)
    g = Frame(c, (-200, 12), (0, 1.05), (1.35, 1.3, 13.0, 3.6))
    hill(c, g, x, y / y.max(), JUMP, 0.8)
    c.segment(g(-200, 0), g(12, 0), width=0.9)
    for t in (-200, -150, -100, -50, 0):
        c.segment(g(t, 0), g(t, 0) + (0, -0.1), width=0.8)
        say(c, *(g(t, 0) + (0, -0.32)), f"${t}$" if t else "0", pos="center", size="footnotesize")
    say(c, *(g(-196, 0.85)), "all lines together", color="mutedtext")
    say(c, *(g(-6, 1.12)), "the edge", pos="left")
    say(c, 1.35, 0.4, "distance from the place without turning, in cm⁻¹", color="mutedtext")
    says(c, W - 0.46, 0.4, "computed")
