"""P6, Chapter 14, fig:top-count-crossings. One state of the moving figure: thirty points, a line, and the crossings to the right in five seconds."""

from _p6_14 import COUNTED, FACTOR, FULL, GREY, MARK, SMALL, WAY, crossing_points, line, page, pi, rect, sqrt, tint, words

from chb.figlib import figure


@figure("p6-14-count-the-crossings", size=(FULL, 2.8), kind="particles",
        alt="A wide field with thirty points on their own lanes and a red line in the middle. Points that crossed to the right in "
        "five seconds are filled blue with their track. A counter says how many, and beside it stands the number from crowd and "
        "speed.")
def f(c):
    page(c, FULL, 2.8)
    crowd, warmth, time = 30, 4, 5
    pts = crossing_points(60)[:crowd]
    n = 0
    for i, (x0, lane, v) in enumerate(pts):
        v *= sqrt(warmth)
        end = x0 + v * time
        here = (int((end - 5) // 10) - int((x0 - 5) // 10)) if v > 0 else 0
        n += here
        x, y = 0.6 + 1.22 * (end % 10), 1.5 + 4.6 * lane
        c.arrow((x, y), (x + 0.28 * v, y), color=WAY if here else tint(GREY, 0.3), width=1.0)
        c.circle((x, y), 0.13, color=WAY if here else GREY, width=0.9, fill=WAY if here else "white", layer=MARK)
    rect(c, 0.6, 1.25, 12.8, 6.35, color="ink", width=0.9)
    line(c, (6.7, 1.25), (6.7, 6.35))
    mean = crowd / 10 * sqrt(warmth / (2 * pi)) * time
    assert f"{mean:.1f}" == "12.0" and n == COUNTED
    words(c, 0.6, 6.7, f"in {time} seconds: {n} crossings to the right", pos="right", color=WAY)
    words(c, 12.8, 6.7, f"crowd times speed: {mean:.0f}", pos="left", color=FACTOR)
    words(c, 0.6, 0.75, "filled: has crossed to the right", pos="right", size=SMALL, color=WAY)
    words(c, 12.8, 0.75, "open: has not", pos="left", size=SMALL, color=GREY)
