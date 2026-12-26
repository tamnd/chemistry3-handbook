"""I2, Chapter 6, fig:spn-problem-evans. A spectrum of a tube inside a tube with an unknown ion."""

from _i2_06 import INSIDE, molar, page, peak, say, shift
from chb.figlib import FULL, figure


@figure("i2-06-problem-evans-backwards", size=(FULL, 1.45), aspect="auto", kind="spectrum",
        alt="A spectrum with a small line at 0, marked inside, and a tall line halfway between 0.4 and 0.6 ppm, marked outside.")
def problem_evans_backwards(c):
    page(c, FULL, 1.45)
    move = shift(molar("KCr(SO4)2.12H2O")[0][1], 20)
    x = lambda ppm: 11.0 - 12.0 * ppm
    c.path([(0.6 + 0.01 * k, 0.95 + sum(peak(0.6 + 0.01 * k, x(p), 0.05, tall) for p, tall in ((0, 0.8), (move, 2.1)))) for k in range(1241)], color=INSIDE, width=1.3)
    for k in range(-1, 9):
        c.segment((x(k / 10), 0.95), (x(k / 10), 0.8), width=0.9)
        say(c, x(k / 10), 0.45, f"{k / 10:.1f}".replace("-", "−") if k else "0", small=True)
    say(c, 13.35, 0.45, "ppm", pos="left", small=True, hue="muted")
    say(c, x(0) + 0.2, 1.6, "inside", pos="right")
    say(c, x(move) + 0.25, 2.8, "outside", pos="right")
