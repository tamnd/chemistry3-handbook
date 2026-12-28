"""Q2, Chapter 4, fig:min-push. The walk of water from 179 degrees. The moving twin is interactive/push-it-off-the-ridge."""
from _q2_04 import FULL, HYBRID, KJ, SLOPE, STRUT, angle, computed, figure, frame, lines, math, np, page, walk, water


@figure("q2-04-push-it-off-the-ridge", size=(FULL, 3.4), kind="graph",
        alt="Two graphs under each other against the number of the calculation, 1 to 13, and six small molecules above. The angle stays near 180 degrees at first, then falls faster and faster, overshoots, and ends at 104.6. The energy above the end stays near 146 kJ/mol for four calculations, falls to 22, jumps back to 143 and then goes to zero.")
def chart(c):
    page(c, FULL, 3.4)
    w = walk("water-nearly-straight")
    a, h = [angle(q["xyz"]) for q in w], [(q["E"] - w[-1]["E"]) * KJ for q in w]
    assert len(w) == 13 and h[7] > 140 and round(a[-1], 1) == 104.6
    top = frame(c, (0.5, 13.5), (60, 185), (1.7, 4.0, 12.9, 6.5))
    low = frame(c, (0.5, 13.5), (0, 165), (1.7, 1.1, 12.9, 3.6))
    top.axes("", "", xticks=(), yticks=(90, 120, 150, 180), grid=True, over=0)
    low.axes("", "", xticks=range(1, 14), yticks=(0, 50, 100, 150), grid=True, over=0)
    for f, v, color in ((top, a, HYBRID), (low, h, SLOPE)):
        p = [f(k + 1, q) for k, q in enumerate(v)]
        c.path(p, color=color, width=1.5)
        for q in p:
            computed(c, q, color)
    c.text((12.8, 6.2), STRUT + "angle, degrees", pos="left", gap=0, color=HYBRID, halo=True)
    c.text((12.8, 3.35), STRUT + "energy above the end, kJ/mol", pos="left", gap=0, color=SLOPE, halo=True)
    lines(c, 7.3, 0.4, "number of the calculation")
    for k in (1, 4, 6, 8, 10, 13):
        x = top(k, 0)[0]
        water(c, (x, 7.55), flat(w[k - 1]["xyz"]), scale=0.0062, ro=0.17, rh=0.12)
        c.text((x, 8.25), STRUT + str(k), gap=0, color="muted", size="footnotesize")


def flat(xyz):
    """The molecule in the plane of the page with the oxygen atom above and the hydrogen atoms below."""
    r1, r2 = np.linalg.norm(xyz[1] - xyz[0]), np.linalg.norm(xyz[2] - xyz[0])
    t = math.radians(angle(xyz)) / 2
    return np.array([[0, 0, 0], [r1 * math.sin(t), -r1 * math.cos(t), 0], [-r2 * math.sin(t), -r2 * math.cos(t), 0]])
