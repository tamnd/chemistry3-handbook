"""Q2, Chapter 5, fig:sad-both-sides. The steepest way down from the high pass to both sides."""
from _q2_05 import FULL, HIGH, LEFT, MIDDLE, STRUT, VALLEYS, down, figure, land, lines, page


@figure("q2-05-way-down-both-sides", size=(FULL, 3.3), kind="graph",
        alt="The map around the high pass. From the pass a blue line bends up into the left valley, with ten dots at equal distances, and an orange line goes to the right into the middle valley, with seven dots.")
def chart(c):
    page(c, FULL, 3.3)
    f = land(c, (-1.35, 0.35), (0.25, 1.65), (1.9, 0.95, 10.75, 8.24), xticks=(-1, -0.5, 0), yticks=(0.5, 1, 1.5), aside=0.75)
    for side, color, long in ((1, LEFT, 1.03), (-1, MIDDLE, 0.80)):
        way = down(HIGH, side)
        assert abs(0.01 * (len(way) - 1) - long) < 0.011
        p = [f(*q) for q in way]
        c.path(p, color=color, width=2.4)
        for q in p[10:-1:10]:
            c.point(q, color=color, r=2.4)
    c.point(f(*HIGH), color="ink", r=3.4)
    c.text(f(*HIGH) + (-0.95, -0.35), STRUT + "high pass", gap=0, halo=True)
    for name, d, color, words in (("left", (0.25, 0.15), LEFT, "left valley"), ("middle", (0.0, -0.45), MIDDLE, "middle valley")):
        c.point(f(*VALLEYS[name]), color=color, r=3.4)
        c.text(f(*VALLEYS[name]) + d, STRUT + words, pos="right" if d[0] else "center", gap=0, color=color, halo=True)
    lines(c, 11.0, 7.4, "length of the", "way down", pos="right", color="muted")
    lines(c, 11.0, 6.2, "1.03", pos="right", color=LEFT)
    lines(c, 11.0, 5.7, "0.80", pos="right", color=MIDDLE)
