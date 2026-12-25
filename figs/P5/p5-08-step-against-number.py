"""P5, Chapter 8, fig:fcp-step-line. The 32 measured steps of iodine, the best straight line, and the area that is left."""

from _p5 import measured
from _p5_08 import BACK, FULL, JUMP, SHAKE, Frame, W, axes, figure, np, page, say, says, tint
from _p5_iodine import bands

H = 3.2


@figure("p5-08-step-against-number", size=(FULL, H), kind="graph",
        alt="The step between two bands against the number of the upper one. 32 measured points fall from 95 per centimetre at number 19 to 31 at number 50. A straight line goes through them and on to the axis, which it meets at 64.9. The triangle between 50.5 and 64.9 is shaded, and its area is 212 per centimetre.")
def draw(c):
    page(c, FULL, H)
    b = bands(0)
    v = np.arange(19, 51)
    s = np.array([b[k] - b[k - 1] for k in v])
    slope, top = np.polyfit(v, s, 1)
    assert (round(top, 1), round(-slope, 3)) == (132.5, 2.041)
    end = -top / slope
    area = (end - 50.5) ** 2 * -slope / 2
    assert (round(end, 1), round(area)) == (64.9, 212)
    f = Frame(c, (15, 70), (0, 110), (1.4, 1.25, 12.9, 7.2))
    axes(c, f, (20, 30, 40, 50, 60, 70), (0, 20, 40, 60, 80, 100), y="step in cm⁻¹")
    c.polygon([f(50.5, 0), f(end, 0), f(50.5, top + slope * 50.5)], color=None, width=0, fill=tint(SHAKE, 0.6), layer=BACK)
    c.path([f(15.5, top + slope * 15.5), f(50.5, top + slope * 50.5)], color=JUMP, width=1.4)
    c.path([f(50.5, top + slope * 50.5), f(end, 0)], color=JUMP, width=1.4, dash="dashed")
    measured(c, [f(a, q) for a, q in zip(v, s, strict=True)])
    say(c, *(f(end, 0) + (0.05, 0.35)), "64.9", color=JUMP)
    c.segment(f(57, 32), f(54, 13), color=SHAKE, width=0.8)
    say(c, *(f(57.3, 34)), "what is left: 212 cm⁻¹", color=SHAKE)
    say(c, *(f(29, 88)), "the straight line through the 32 steps", color=JUMP)
    say(c, 1.4, 0.35, "number $v'$ of the upper one of the two levels", color="mutedtext")
    says(c, W - 0.56, 0.35, "measured at 295 K")
