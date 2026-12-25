"""P5, Chapter 8, fig:fcp-gas-liquid. The measured vapour of iodine and the computed smooth curve for wide bands."""

from _p5_08 import FULL, GREY, JUMP, Frame, W, above, axes, colours, figure, np, page, say, says
from _p5_iodine import seen, vapour

H = 3.2


@figure("p5-08-iodine-in-gas-and-liquid", size=(FULL, H), kind="spectrum",
        alt="The measured absorption of iodine vapour from 640 to 440 nanometres, a hill with many teeth, and over it a computed smooth hill without teeth, dashed. Both have their top near 530 nanometres. The smooth curve goes through the middle of the teeth, and to the right of 490 nanometres the measured curve lies higher.")
def draw(c):
    page(c, FULL, H)
    first, last = 1e7 / 640, 1e7 / 440
    f = Frame(c, (first, last), (0, 4.6), (1.0, 1.45, 13.1, 7.0))
    nm, s = seen(440, 640)
    c.path([f(1e7 / a, 1e18 * b) for a, b in zip(nm[::-1], s[::-1], strict=True)], color=GREY, width=0.6)
    k, y = vapour(295, 13000, 26000, 10, 400 / 2.35482)
    a, b = seen(510, 600)
    y = y * b.sum() / np.interp(1e7 / a, k, y).sum() * 1e18
    keep = (k >= first) & (k <= last)
    c.path([f(p, q) for p, q in zip(k[keep], y[keep], strict=True)], color=JUMP, width=2.0, dash="dashed")
    axes(c, f, (16000, 18000, 20000, 22000), (0, 1, 2, 3, 4))
    colours(c, f, 1.25, 1.42)
    above(c, f, (640, 600, 560, 520, 480, 440))
    say(c, 1.35, 5.9, "vapour, measured", color=GREY)
    say(c, 9.3, 5.9, "bands 400 cm⁻¹ wide,", color=JUMP)
    say(c, 9.3, 5.48, "computed", color=JUMP)
    say(c, 1.0, 0.35, "absorption cross-section in 10⁻¹⁸ cm²", color="mutedtext")
    says(c, W - 0.36, 0.35, "measured, and computed with one factor")
