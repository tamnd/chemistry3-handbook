"""Q2, Chapter 4, fig:min-check-crawl. The place across the valley against the number of the step, for three walks whose factors the reader finds."""
from _q2_04 import FULL, MB, STRUT, figure, frame, height, lines, page


@figure("q2-04-check-crawl-or-jump", size=(FULL, 2.4), kind="graph",
        alt="Three small graphs of a walk seen across the valley against the number of the step. In A the walk is at the dashed bottom line after four steps and stays there. In B it comes near to it slowly, in about twenty steps. In C it reaches the line, then swings from side to side, and the swings grow until they stay the same.")
def chart(c):
    page(c, FULL, 2.4)
    # the distance across the left valley: the direction of its steep side
    vx, vy = 0.7071, -0.7071
    for i, (name, t) in enumerate((("A", 0.0004), ("B", 0.0001), ("C", 0.0006))):
        x0 = 0.45 + 4.42 * i
        path = MB.fixed(-0.75, 0.80, t, most=60)[0][:41]
        off = [(p[0] + 0.5582) * vx + (p[1] - 1.4417) * vy for p in path]
        f = frame(c, (0, 41), (-0.42, 0.42), (x0, 1.2, x0 + 3.9, 5.2))
        f.axes("", "", xticks=(0, 20, 40), yticks=(), over=0)
        c.segment(f(0, 0), f(40, 0), color="muted", width=0.8, dash="dashed")
        assert max(map(abs, off)) < 0.42
        c.path([f(k, v) for k, v in enumerate(off)], color="#1D4ED8", width=0.9)
        for k, v in enumerate(off):
            c.point(f(k, v), color="#1D4ED8", r=1.4)
        c.text((x0 + 0.35, 5.45), STRUT + name, gap=0)
        lines(c, x0 + 1.95, 0.42, "number of the step", color="muted")
    lines(c, 2.7, 5.45, "place across the valley", color="muted", size="footnotesize")
