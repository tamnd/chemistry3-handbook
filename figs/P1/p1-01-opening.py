"""P1, Chapter 1, fig:ato-opening. A strip of foil that is cut in half eight times, beside a ruler."""

from _p1_01 import MARK

from chb.figlib import FULL, figure, tint

FOIL = tint("ink", 0.78)
assert f"{100 / 2 ** 8:.2f}" == "0.39"


@figure("p1-01-opening", size=(FULL, 3.3), kind="drawing",
        alt="Nine strips of foil over a ruler of 10 cm. Each strip is half as long as the one before: 100, 50, 25, 12.5, "
            "6.25, 3.13, 1.56, 0.78 and 0.39 mm. The half that was put away is dashed. The last piece is a speck.")
def opening(c):
    for k in range(9):
        y, w = 8.4 - 0.82 * k, 10 / 2 ** k
        if k:
            c.path([(w, y), (2 * w, y), (2 * w, y + 0.5), (w, y + 0.5)], closed=True, dash="dashed", color="muted", width=0.5)
        c.path([(0, y), (w, y), (w, y + 0.5), (0, y + 0.5)], closed=True, fill=FOIL, width=0.6)
        words = f"{100 / 2 ** k:.3g}" if k < 5 else f"{100 / 2 ** k + 1e-9:.2f}"
        c.text((10.4, y + 0.25), ("1 cut: " if k == 1 else f"{k} cuts: ") + words + " mm", pos="right")
    c.path([(0, 0), (10, 0), (10, 1.1), (0, 1.1)], closed=True, width=0.8, fill=tint("#B45309", 0.85))
    for i in range(101):
        c.segment((i / 10, 1.1), (i / 10, 1.1 - (0.42 if i % 10 == 0 else 0.3 if i % 5 == 0 else 0.18)), width=0.5)
        if i % 10 == 0 and 0 < i < 100:
            c.text((i / 10, 0.4), str(i // 10), pos="center")
    c.text((10.4, 0.5), "a ruler in cm", pos="right", color=MARK)
