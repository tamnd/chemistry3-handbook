"""P5, Chapter 8, fig:fcp-data-bands. The eight mean steps of the data lab, their straight line, and the 32 single steps."""

from _p5 import measured
from _p5_08 import FULL, GREY, JUMP, Frame, W, axes, figure, np, page, say, says
from _p5_iodine import bands

H = 3.1
STEPS = (91.3, 82.3, 74.8, 66.5, 57.3, 48.5, 41.5, 34.8)


@figure("p5-08-data-bands-of-iodine", size=(FULL, H), kind="graph",
        alt="Eight large dots, the mean steps of iodine at the numbers 20, 24, 28 and so on to 48, fall from 91 to 35 per centimetre. A straight line goes through them and meets the axis at 64.4. Small grey dots, the 32 single steps, scatter around the line by a few units.")
def draw(c):
    page(c, FULL, H)
    b = bands(0)
    v = np.arange(20, 49, 4)
    slope, top = np.polyfit(v, STEPS, 1)
    assert (round(top, 1), round(-slope, 3), round(-top / slope, 1)) == (131.7, 2.046, 64.4)
    f = Frame(c, (0, 80), (0, 140), (1.4, 1.2, 12.9, 6.95))
    axes(c, f, (0, 20, 40, 60, 80), (0, 20, 40, 60, 80, 100, 120, 140), y="step in cm⁻¹")
    for k in range(19, 51):
        c.circle(f(k - 0.5, b[k] - b[k - 1]), 0.04, color=GREY, width=0.3, fill=GREY)
    c.path([f(0, top), f(-top / slope, 0)], color=JUMP, width=1.4)
    measured(c, [f(a, s) for a, s in zip(v, STEPS, strict=True)], r=0.1)
    say(c, *(f(64.4, 0) + (0.05, 0.35)), "64.4", color=JUMP)
    say(c, *f(33, 112), "large: the eight mean steps")
    say(c, *f(33, 100), "small: the 32 single steps", color=GREY)
    say(c, 1.4, 0.3, "number $v'$", color="mutedtext")
    says(c, W - 0.56, 0.3, "measured at 295 K")
