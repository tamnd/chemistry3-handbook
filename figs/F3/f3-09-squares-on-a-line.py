"""F3, Chapter 9, fig:fit-squares-on-a-line. The squares of the distances for the best line and for a steeper one."""

from _f3_09 import HAND, HAND_X, HAND_Y, LINE, REST, dots, frame, near, square_sum, straight, tint

from chb.figlib import FULL, figure

K = 4.6 / 260                      # cm for one second; the squares are drawn with it in both directions
STEEP = 1.65
BEST = [1.45, STEEP]
SUMS = [square_sum(HAND_X, HAND_Y, 125 - b * 91.8, b) for b in BEST]
assert near(SUMS[0], 224, 0) and near(SUMS[1], 644, 0)


@figure("f3-09-squares-on-a-line", size=(FULL, 2.6), panels=2, cols=2, kind="graph",
        alt="Five points and a line, two times. Each point has a square whose side is its vertical distance from the line. "
            "Left, with the slope 1.45, all five squares are small and their areas add to 224. Right, with the slope "
            "1.65, the square of the last point is very large and the sum is 644.")
def squares_on_a_line(*cs):
    for c, b, s in zip(cs, BEST, SUMS, strict=True):
        f = frame(c, (0, 185), (0, 260), (0, 0, 6.0, 4.6), x="x", y="y", xticks=(0, 40, 80, 120, 160),
                  yticks=(0, 50, 100, 150, 200, 250))
        a = 125 - b * 91.8
        straight(f, a, b, max(0, -a / b), 260 / b - a / b if (260 - a) / b < 183 else 183)
        for x, y in zip(HAND_X, HAND_Y, strict=True):
            p, q = f(x, y), f(x, a + b * x)
            side = abs(p[1] - q[1])
            left = -side if y > a + b * x else side
            c.polygon([p, q, (q[0] + left, q[1]), (p[0] + left, p[1])], fill=tint(REST, 0.55), color=REST, width=0.7)
        dots(f, HAND_X, HAND_Y, r=2.0)
        c.label(f(8, 236), f"B = {b:.2f}", pos="right", color=LINE, gap=0)
        c.text(f(8, 206), f"sum of squares {s:.0f}", pos="right", color=REST, gap=0)


assert HAND.n == 5 and K > 0
