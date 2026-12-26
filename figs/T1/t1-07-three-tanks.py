"""T1, Chapter 7, Section 5. Three flashes in a row, and the idea of sending each liquid back."""

from _t1 import MASS, arrow, page, words
from _t1_07 import GREY, LIQ, P_BUTANE, P_PROPANE, PROP, VAP, pure, solve, tank

from chb.figlib import FULL, figure

H = 3.1


def cooler(z, p=4.2):
    """The temperature at which half of the feed is vapour, with the shares of propane in the liquid and in the vapour."""
    lo, hi = -20.0, 35.0
    for _ in range(50):
        t = (lo + hi) / 2
        k = (pure(P_PROPANE, t) / p, pure(P_BUTANE, t) / p)
        f = sum(a * (b - 1) / (1 + 0.5 * (b - 1)) for a, b in zip((z, 1 - z), k))
        lo, hi = (t, hi) if f < 0 else (lo, t)
    x = z / (1 + 0.5 * (k[0] - 1))
    return t, x, k[0] * x


ROWS, _z = [], 0.5
for _ in range(3):
    ROWS.append(cooler(_z))
    _z = ROWS[-1][2]
assert [(round(t, 1), round(x, 2), round(y, 2)) for t, x, y in ROWS] == [(20.3, 0.33, 0.67), (11.6, 0.52, 0.82), (4.1, 0.72, 0.92)], ROWS


@figure("t1-07-three-tanks", size=(FULL, H), kind="drawing",
        alt="Three tanks in a row, all at 4.2 bar, with 20.3, 11.6 and 4.1 degrees Celsius. The feed of 100 mol with 50 percent propane goes into the first. Its vapour, 50 mol with 67 percent, goes to the second. The vapour of the second, 25 mol with 82 percent, goes to the third, and 12.5 mol with 92 percent leave at the end. The liquids at the bottom have 33, 52 and 72 percent propane. Dashed arrows lead the liquids of the third and the second tank back to the tank before.")
def way(c):
    page(c, FULL, H)
    xs = [2.0, 5.75, 9.5]
    for k, (x, (t, a, y), n) in enumerate(zip(xs, ROWS, (50, 25, 12.5))):
        tank(c, x, 2.3, x + 1.6, 5.7, 0.4, r=0.35)
        words(c, x + 0.8, 4.65, f"{t:.1f} °C")
        words(c, x + 0.8, 2.95, f"{100 * a:.0f} \\%", colour=LIQ)
        end = (xs[k + 1], 4.0) if k < 2 else (13.3, 6.4)
        m = x + 2.68
        way_ = [(x + 0.8, 5.7), (x + 0.8, 6.4), (m, 6.4), (m, 4.0), end] if k < 2 else [(x + 0.8, 5.7), (x + 0.8, 6.4), end]
        arrow(c, way_, colour=VAP, width=1.5)
        words(c, x + (1.95 if k < 2 else 2.4), 6.85, f"{n:g} mol, {100 * y:.0f} \\%", colour=VAP)
        if k:
            arrow(c, [(x + 0.8, 2.3), (x + 0.8, 1.5), (xs[k - 1] + 2.1, 1.5), (xs[k - 1] + 2.1, 2.9), (xs[k - 1] + 1.65, 2.9)], colour=GREY, dash="dashed")
        else:
            arrow(c, [(x + 0.8, 2.3), (x + 0.8, 1.2)], colour=LIQ, width=1.5)
    arrow(c, [(0.1, 4.0), (1.95, 4.0)], colour=MASS, width=1.5)
    words(c, 0.95, 4.65, ["100 mol", r"50 \%"])
    words(c, 7.4, 0.55, "percent: the share of propane", colour=PROP)
