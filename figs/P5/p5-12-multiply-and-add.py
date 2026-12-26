"""P5, Chapter 12, fig:ftr-multiply. The signal of the example times three trial waves."""

import math

from _p5_10 import FULL, INK, W, bold, figure, page, say, says, table

H = 3.5
SIGNAL = [6, 1, -3, -2, -3, 1] * 2
TURNS = ((2, "1667", 24), (3, "2500", 0), (4, "3333", 12))
A, B, C = "#1D4ED8", "#57606B", "#C2410C"


def word(v):
    return f"{v:g}".replace("-", "−")


@figure("p5-12-multiply-and-add", size=(FULL, H), kind="drawing",
        alt="A table with twelve rows, one for each micrometre. The columns hold the signal, then for the colours 1667, 2500 and 3333 the value of the trial wave and the product. The last row has the sums: 24, 0 and 12.")
def draw(c):
    page(c, FULL, H)
    waves = {t: [round(math.cos(2 * math.pi * t * k / 12), 6) + 0.0 for k in range(12)] for t, *_ in TURNS}
    products = {t: [a * b + 0.0 for a, b in zip(SIGNAL, waves[t], strict=True)] for t, *_ in TURNS}
    rows = [[r"$\delta$, µm", "signal", "1667", "product", "2500", "product", "3333", "product"]]
    for k in range(12):
        rows.append([str(k), word(SIGNAL[k])] + [w for t, *_ in TURNS for w in (word(waves[t][k]), word(products[t][k]))])
    for t, _, total in TURNS:
        assert abs(sum(products[t]) - total) < 1e-9
    rows.append(["sum", ""] + [w for *_, total in TURNS for w in ("", bold(str(total)))])
    table(c, 0.4, H * 2.54 - 0.15, (1.5, 1.6, 1.5, 1.75, 1.5, 1.75, 1.5, 1.75), rows, h=[0.65] + [0.535] * 12 + [0.62], align="cccccccc", inks=[INK, INK, A, A, B, B, C, C])
    says(c, W - 0.3, 0.42, "calculated")
    say(c, 0.4, 0.42, "divided by 6: 4, 0 and 2", pos="right")
