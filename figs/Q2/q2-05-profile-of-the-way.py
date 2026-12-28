"""Q2, Chapter 5, fig:sad-profile. The height along the way over both passes; the still twin of interactive/profile-of-the-way."""
from _q2_05 import FULL, HIGH, LEFT, LOW, MIDDLE, PASS, RIGHT, STRUT, down, figure, frame, height, lines, np, num, page


@figure("q2-05-profile-of-the-way", size=(FULL, 2.7), kind="energy-profile",
        alt="The height against the length of the way. From the left valley at −146.7 the line climbs to the high pass at −40.7, falls to the middle valley at −80.8, climbs a little to the low pass at −72.2 and falls to the right valley at −108.2.")
def chart(c):
    page(c, FULL, 2.7)
    way = down(HIGH, 1)[::-1] + down(HIGH, -1)[1:]
    n = len(down(HIGH, 1)) - 1
    h = [height(*p) for p in way]
    a, b = down(LOW, 1)[::-1], down(LOW, -1)[1:]
    s = [0.01 * (i - n) for i in range(len(way))]
    s2 = [s[-1] + 0.01 * i for i in range(1, len(a) + len(b))]
    h2 = [height(*p) for p in (a + b)[1:]]
    x, y = np.array(s + s2), np.array(h + h2)
    f = frame(c, (-1.1, 1.8), (-172, -15), (1.6, 1.1, 13.1, 6.1))
    f.axes("", "", xticks=(-1, -0.5, 0, 0.5, 1, 1.5), yticks=(-150, -100, -50), grid=True, over=0)
    c.path(f.pts(x, y), color="ink", width=2.4)
    low = s[-1] + 0.01 * (len(a) - 1)
    marks = ((s[0], h[0], "left valley", LEFT, (-0.1, -0.42), "right"), (0.0, height(*HIGH), "high pass", PASS, (0, 0.76), "center"), (s[-1], h[-1], "middle valley", MIDDLE, (0, -0.4), "center"),
             (low, height(*LOW), "low pass", PASS, (0, 0.76), "center"), (x[-1], y[-1], "right valley", RIGHT, (0, -0.4), "center"))
    assert [num(m[1], 1) for m in marks] == ["−146.7", "−40.7", "−80.8", "−72.2", "−108.2"]
    for u, v, words, color, d, pos in marks:
        c.point(f(u, v), color=color, r=3.0)
        step = -0.4 if d[1] <= 0 else -0.38
        if pos == "right":
            c.text(f(u, v) + d, STRUT + words + ", " + num(v, 1), pos=pos, gap=0, color=color, halo=True)
        else:
            c.text(f(u, v) + d, STRUT + words, pos=pos, gap=0, color=color, halo=True)
            c.text(f(u, v) + d + (0, step), STRUT + num(v, 1), pos=pos, gap=0, color=color, halo=True)
    lines(c, 7.35, 0.35, "length of the way, counted from the high pass")
    lines(c, 1.6, 6.45, "height", pos="right")
