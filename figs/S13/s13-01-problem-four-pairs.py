"""S13, Chapter 1, fig:ray-problem-four-pairs. Four pairs of balls: minus and minus, plus and minus, minus and neutral, neutral and neutral."""

from _s13_01 import IRON, WIDE, electron, figure, page, proton, tint

PAIRS = (("A", "-", "-"), ("B", "+", "-"), ("C", "-", "0"), ("D", "0", "0"))


@figure("s13-01-problem-four-pairs", size=(WIDE, 0.95), kind="drawing",
        alt="Four pairs of balls. A: minus and minus. B: plus and minus. C: minus and zero. D: zero and zero.")
def pairs(c):
    page(c, WIDE, 0.95)
    for k, (name, *signs) in enumerate(PAIRS):
        x = 1.4 + 2.68 * k
        for s, sign in zip((-0.55, 0.55), signs, strict=True):
            if sign == "0":
                c.circle((x + s, 1.45), 0.36, color="ink", width=0.8, fill=tint(IRON, 0.8))
                c.text((x + s, 1.45), "0", pos="center")
            else:
                (proton if sign == "+" else electron)(c, x + s, 1.45, 0.36)
        c.text((x, 0.8), name, pos="below", gap=2)
