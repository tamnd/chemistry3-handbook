"""P5, Chapter 5, fig:hcl-needle. The bend of carbon dioxide with its needle, and the same band twenty times higher."""

from _p5_05 import FULL, MARKED, Frame, base, dioxide, figure, page, say, says, seen

H = 3.3
UP = 20


@figure("p5-05-needle-of-a-bend", size=(FULL, H), kind="spectrum",
        alt="Two pictures of one band on the same axis from 630 to 706. Above, one tall narrow needle at 668, and beside it hardly anything. Below, the same band twenty times higher: now two hills of close teeth stand on both sides, and the needle is cut off at the top.")
def draw(c):
    page(c, FULL, H)
    lines = dioxide("bend", 298, 668.0)
    a, b = 630, 706
    xs = [a + (b - a) * k / 3800 for k in range(3801)]
    ys = [seen(lines, x, 0.4) for x in xs]
    top = max(ys)
    side_top = max(y for x, y in zip(xs, ys, strict=True) if abs(x - 668) > 2.5) / top
    assert 23 < 1 / side_top < 25
    for y0, high, times in ((4.65, 2.9, 1), (1.25, 2.7, UP)):
        f = Frame(c, (a, b), (0, 1), (0.8, y0, 12.6, y0 + high))
        c.path([f(x, min(1, times * y / top)) for x, y in zip(xs, ys, strict=True)], width=0.9)
        base(c, f, "place, cm⁻¹" if times > 1 else "", range(640, 701, 10), numbers=times > 1)
    say(c, 0.8, 7.1, "the band as it is")
    say(c, 0.8, 3.65, "twenty times higher")
    say(c, 7.05, 7.1, "the needle", color=MARKED)
    say(c, 7.15, 3.65, "cut off here", color=MARKED)
    says(c, 0.8, 0.3, "calculated for 298 K", pos="right")
