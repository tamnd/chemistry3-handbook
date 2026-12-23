"""S13, Chapter 1, fig:ray-problem-odd. Three drawings of a rubbed balloon and the hair; only B keeps the sum of the charges."""

from _s13_01 import FULL, balloon, electron, figure, page, proton

CASES = (("A", -4, 0), ("B", -4, 4), ("C", -4, -4))
assert [a + b for _, a, b in CASES] == [-4, 0, -8]
BALL = [(-0.4, -0.35), (0.4, -0.35), (-0.4, 0.3), (0.4, 0.3)]


@figure("s13-01-problem-odd-one-out", size=(FULL, 2.0), kind="drawing",
        alt="Three drawings of a balloon beside a tuft of hair. A: four minus on the balloon, no sign on the hair. B: four minus on the "
            "balloon, four plus on the hair. C: four minus on the balloon and four minus on the hair.")
def odd(c):
    page(c, FULL, 2.0)
    for k, (name, _, hair) in enumerate(CASES):
        x = 2.2 + 4.5 * k
        balloon(c, x - 0.95, 3.1, 0.85, BALL, string=0.6)
        for i in range(9):
            u = x + 0.5 + 0.15 * i
            c.curve([(u, 1.45), (u + 0.015 * (i - 4), 2.7), (u + 0.06 * (i - 4) - 0.1, 3.9)], color="muted", width=0.8)
        c.path([(x + 0.35, 1.45), (x + 1.85, 1.45)], color="ink", width=1.2)
        for i in range(abs(hair)):
            (proton if hair > 0 else electron)(c, x + 0.7 + 0.75 * (i % 2), 2.2 + 0.8 * (i // 2), 0.13)
        c.text((x + 1.1, 1.4), "hair", pos="below", gap=2, color="mutedtext")
        c.text((x, 0.75), name, pos="below", gap=2)
        if k:
            c.segment((x - 2.2, 0.5), (x - 2.2, 4.8), color="light", width=0.7)
