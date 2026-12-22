"""F3, Chapter 9, fig:fit-sum-against-slope. The sum of the squares as a valley over the slope."""

from _f3_09 import ENDS_B, HAND, HAND_X, HAND_Y, LINE, REST, frame, near, square_sum

from chb.figlib import WIDE, figure


def valley(b):
    """The sum of squares of the line with the slope b through the mean point."""
    return square_sum(HAND_X, HAND_Y, HAND.ym - b * HAND.xm, b)


assert near(valley(HAND.b), 223, 0) and near(valley(1.2), 808, 0) and near(valley(1.7), 872, 0)
assert all(abs(valley(b) - HAND.rest - HAND.sxx * (b - HAND.b) ** 2) < 1e-6 for b in (1.1, 1.3, ENDS_B, 1.6))


@figure("f3-09-sum-against-slope", size=(WIDE, 2.4), kind="graph",
        alt="The sum of the squares against the slope, from 1.1 to 1.8. The curve is a valley with its floor at the slope "
            "1.44, where the sum is 223. At the slopes 1.2 and 1.7 it is more than 800.")
def sum_against_slope(c):
    f = frame(c, (1.1, 1.8), (0, 1200), (0, 0, 8.6, 4.4), x="B", y=r"\textrm{sum of squares}", xunit="s/mg", yunit="s^2",
              xticks=(1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8), yticks=(0, 400, 800, 1200))
    f.curve(valley, 1.132, 1.755, color=REST, width=1.3)
    c.segment(f(HAND.b, 0), f(HAND.b, HAND.rest), color=LINE, width=0.8, dash="dashed")
    c.segment(f(1.1, HAND.rest), f(HAND.b, HAND.rest), color="muted", width=0.6, dash="dashed")
    f.point(HAND.b, HAND.rest, color=LINE, r=2.8)
    c.label(f(HAND.b, HAND.rest), f"{HAND.rest:.0f}", pos="above", color=LINE, gap=5)
    c.label(f(HAND.b, 60), f"{HAND.b:.2f}", pos="right", color=LINE, gap=4)
