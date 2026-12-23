"""S15, Chapter 11, fig:bur-from-flask-to-bottle. Vinegar made thinner, and the way back in the sum."""

import math

from _s15 import MARK, WATER, page
from _s15_11 import burette, flask, words

from chb.figlib import FILL, FULL, figure, tint

THIN = 20.87 * 0.1000 / 25.00
assert f"{THIN:.4f} {10 * THIN:.3f}" == "0.0835 0.835"


def bottle(c, x, y):
    c.path([(x - 0.7, y), (x + 0.7, y), (x + 0.7, y + 1.9), (x - 0.7, y + 1.9)], closed=True, color=None, fill=tint(WATER, 0.8), layer=FILL)
    c.path([(x - 0.7, y), (x + 0.7, y), (x + 0.7, y + 1.9), (x + 0.28, y + 2.35), (x + 0.28, y + 2.9), (x - 0.28, y + 2.9), (x - 0.28, y + 2.35), (x - 0.7, y + 1.9)], closed=True, width=1.2)
    c.path([(x - 0.7, y + 0.45), (x + 0.7, y + 0.45), (x + 0.7, y + 1.45), (x - 0.7, y + 1.45)], closed=True, width=0.7, fill="white")
    c.text((x, y + 0.95), "5 \\%")


def measuring(c, x, y, h=3.0):
    """A measuring flask filled to its ring."""
    def side(top):
        r, mid = 0.3 * h, 0.27 * h
        v = [top * h * i / 60 for i in range(61)]
        w = [math.sqrt(max(0.0, r * r - (t - mid) ** 2)) for t in v]
        w = [b if t < mid else max(0.07 * h, b) for b, t in zip(w, v, strict=True)]
        return [(x + b, y + t) for b, t in zip(w, v, strict=True)] + [(x - b, y + t) for b, t in reversed(list(zip(w, v, strict=True)))]

    c.path(side(0.8), closed=True, color=None, fill=tint(WATER, 0.9), layer=FILL)
    pts = side(1.0)
    c.path([*pts[61:], *pts[:61]], width=1.2)
    c.segment((x - 0.07 * h - 0.1, y + 0.8 * h), (x + 0.07 * h + 0.1, y + 0.8 * h), color=MARK, width=1.4)


@figure("s15-11-from-flask-to-bottle", size=(FULL, 3.1), kind="drawing",
        alt="From left to right: a bottle marked 5 percent, a measuring flask, a flask under a burette. Arrows at the top: 10.00 mL of vinegar go into the measuring flask, water fills it to 100.0 mL, and 25.00 mL of this go into the last flask, which needs 20.87 mL of NaOH. "
            "Arrows at the bottom go back: 0.0835 mol/L in the thin solution, times ten, 0.835 mol/L in the bottle.")
def f(c):
    page(c, FULL, 3.1)
    y = 2.3
    bottle(c, 1.6, y)
    measuring(c, 6.3, y)
    flask(c, 11.0, y, 0.85, 0.8)
    burette(c, 11.0, 4.1, 2.0, 20.87, w=0.4, s=0.8, numbers=(0, 50), left=False)
    for x0, x1, lines in ((2.6, 5.4, ["10.00 mL, and water", "up to 100.0 mL"]), (7.3, 9.9, ["25.00 mL", "of this"])):
        c.arrow((x0, y + 1.6), (x1, y + 1.6), width=1.4)
        words(c, (x0 + x1) / 2, y + 2.4, lines)
    words(c, 11.0, 1.85, "20.87 mL of NaOH")
    words(c, 6.3, 1.85, "ten times as thin")
    words(c, 1.6, 1.85, "vinegar")
    for x0, x1, t in ((9.6, 7.6, "divided by 25.00 mL"), (5.0, 2.9, r"times ten")):
        c.arrow((x0, 0.95), (x1, 0.95), color=MARK, width=1.6)
        words(c, (x0 + x1) / 2, 0.45, t, color=MARK)
    words(c, 11.4, 0.95, "2.087 mmol", color=MARK)
    words(c, 6.3, 0.95, "0.0835 mol/L", color=MARK)
    words(c, 1.6, 0.95, "0.835 mol/L", color=MARK)
