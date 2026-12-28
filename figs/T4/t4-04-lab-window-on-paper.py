"""T4, Chapter 4, paper lab. One sheet with the lines of "far", one with the lines of "fast", one over the other."""

from _t4_04 import FAR, FAST, FULL, RIGHT, figure, needs, page, panel, rests, tint, words

H = 2.7


@figure("t4-04-lab-window-on-paper", size=(FULL, H), kind="drawing",
        alt="Three sheets of paper. The first has rising curved lines of equal ammonia for 15, 20 and 30 percent, the second has upright lines of equal speed. In the third picture the two sheets lie one over the other against the light of a window, and the field between the lines is shaded.")
def way(c):
    page(c, FULL, H)

    def far(at):
        for y in (15, 20, 30):
            pts = [(t, needs(y, t)) for t in range(300, 601, 5) if needs(y, t) <= 370]
            c.path([at(*p) for p in pts], color=FAR, width=1.6)

    def fast(at):
        for t in (400, 450, 500):
            c.segment(at(t, 0), at(t, 400), color=FAST, width=1.6)

    for k, title in enumerate(("sheet 1: how far", "sheet 2: how fast", "one over the other")):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.9, x + 4.25, 6.7, title)
        x0, y0, x1, y1 = x + 0.45, 1.35, x + 3.95, 5.9

        def at(t, p, x0=x0, y0=y0, x1=x1, y1=y1):
            return x0 + (x1 - x0) * (t - 300) / 300, y0 + (y1 - y0) * p / 400

        if k == 2:
            c.path([at(*p) for p in (*((t, needs(15, t)) for t in range(400, 501, 5)), (500, 300), (400, 300))], closed=True, color=RIGHT, width=0.6, fill=tint(RIGHT, 0.7))
        c.arrow((x0, y0), (x1 + 0.1, y0), width=1.0)
        c.arrow((x0, y0), (x0, y1 + 0.1), width=1.0)
        if k != 1:
            far(at)
        if k != 0:
            fast(at)
        if k == 1:
            for t, n in ((400, "1"), (450, "3"), (500, "10")):
                words(c, at(t, 0)[0] + 0.05, 5.6, n, pos="right", colour=FAST)
        if k == 0:
            for y in (30, 20, 15):
                words(c, at(rests(y, 370), 0)[0], 5.85, str(y), colour=FAR)
    words(c, 6.7, 0.45, "Up: pressure. To the right: temperature.", colour="mutedtext")
