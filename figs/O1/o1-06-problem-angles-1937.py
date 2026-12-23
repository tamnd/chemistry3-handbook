"""O1, Chapter 6, fig:mir-problem-1937. Five angles of (1-chloroethyl)benzene in a tube of 10 cm, from a paper of 1937."""

import csv

from _o1_06 import IN, LIGHT, grey, page, tint, words

from chb.figlib import FULL, figure, physics

W = 0.95 * FULL
BEST = 53.8
with open("data/O1/angles-1937/extract/phenylethyl.csv", encoding="utf-8") as _f:
    PAPER = {round(float(r["halide_angle"]), 1) for r in csv.DictReader(_f) if r["halide"].endswith("chloride")}
FIVE = (-11.6, -34.0, 35.5, -39.2, -47.1)
assert set(FIVE) <= PAPER, PAPER


@figure("o1-06-problem-angles-1937", size=(W, 2.45), aspect="auto", kind="graph",
        alt="Five bars from zero: sample 1 at -11.6, sample 2 at -34.0, sample 3 at +35.5, sample 4 at -39.2 and sample 5 at -47.1 degrees. Two broken lines "
            "mark plus and minus 53.8 degrees, the best sample known then.")
def angles(c):
    page(c, W, 2.45)
    f = physics.Frame(c, (-60, 60), (0, 5), box=(1.6, 1.1, 12.3, 5.35))
    for t in range(-60, 61, 20):
        p, q = f(t, 0), f(t, 5)
        c.segment(tuple(p), tuple(q), color="ink" if t == 0 else "light", width=1.0 if t == 0 else 0.6)
        words(c, p[0], p[1] - 0.3, str(t).replace("-", "−"))
    for s in (-1, 1):
        c.segment(tuple(f(s * BEST, 0)), tuple(f(s * BEST, 5)), color="muted", width=1.2, dash="dashed")
        grey(c, f(s * BEST, 0)[0], 5.65, "+53.8" if s > 0 else "−53.8")
    grey(c, f(0, 0)[0], 5.65, "the best sample known then")
    for k, v in enumerate(FIVE):
        y, h = f(0, 4.5 - k)[1], 0.27
        colour = LIGHT if v > 0 else IN
        x0, x1 = f(0, 0)[0], f(v, 0)[0]
        c.path([(x0, y - h), (x1, y - h), (x1, y + h), (x0, y + h)], closed=True, fill=tint(colour, 0.4), color=colour, width=0.9)
        words(c, 0.95, y, f"{k + 1}")
        words(c, x0 + (0.15 if v < 0 else -0.15), y, f"+{v:.1f}°" if v > 0 else f"−{-v:.1f}°", colour, pos="right" if v < 0 else "left")
    grey(c, 0.95, 5.65, "sample")
    words(c, f(0, 0)[0], 0.3, "angle in degrees")
