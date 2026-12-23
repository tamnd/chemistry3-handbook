"""P4, Chapter 12, fig:cro-hold. Three hills for one step: the start held better, nobody held, the pass held better. Invented."""

from _p4_12 import ACT, FORWARD, FULL, math, page

from chb.figlib import figure

FREE = (0.0, 6.0, -1.5)
HILLS = (("the start is held", (-1.8, 5.7, -1.5)), ("nobody is held", FREE), ("the pass is held", (-0.3, 3.9, -1.5)))


def hill(x0, levels, y):
    """The curve of one hill in 3.4 cm: flat, up, down, flat."""
    s, t, e = levels
    out = []
    for k in range(81):
        u = k / 80
        if u < 0.2:
            v = s
        elif u < 0.52:
            v = s + (t - s) * math.sin(math.pi / 2 * (u - 0.2) / 0.32) ** 2
        elif u < 0.84:
            v = e + (t - e) * math.cos(math.pi / 2 * (u - 0.52) / 0.32) ** 2
        else:
            v = e
        out.append((x0 + 3.7 * u, y(v)))
    return out


@figure("p4-12-hold-start-hold-pass", size=(FULL, 2.75), kind="energy-profile",
        alt="Three curves with a start, a pass and an end. In the middle nobody is held. On the left the start lies much lower and the pass a little lower, so the "
            "arrow from the start to the pass is longer than in the middle. On the right the pass lies much lower and the arrow is shorter. On the left and on "
            "the right the hill of the middle is repeated as a dashed line.")
def hold(c):
    page(c, FULL, 2.75)
    y = lambda e: 2.25 + 0.5 * e  # noqa: E731
    heights = []
    for i, (words, levels) in enumerate(HILLS):
        x0 = 0.75 + 4.3 * i
        if levels is not FREE:
            c.path(hill(x0, FREE, y), color="muted", width=1.0, dash="dashed")
        c.path(hill(x0, levels, y), color=ACT, width=2.2)
        s, t, _ = levels
        top = x0 + 3.7 * 0.52
        c.helper((x0 + 0.5, y(s)), (top + 0.05, y(s)))
        c.arrow((top, y(s)), (top, y(t) - 0.06), color=FORWARD, width=1.6)
        c.text((x0 + 1.85, 6.4), words)
        c.text((x0 + 1.85, 0.35), ("a higher hill, slower", "", "a lower hill, faster")[i], color=FORWARD)
        heights.append(t - s)
        for px, e, dy in ((x0 + 0.37, s, -0.35), (x0 + 3.45, levels[2], -0.35)):
            c.text((px, y(e) + dy), "start" if px < x0 + 1 else "end", size="footnotesize")
    c.arrow((0.35, 1.3), (0.35, 5.9), color="muted", width=0.9)
    c.label((0.35, 6.0), "G", pos="above", gap=1, color="muted")
    assert heights[0] > heights[1] > heights[2]
