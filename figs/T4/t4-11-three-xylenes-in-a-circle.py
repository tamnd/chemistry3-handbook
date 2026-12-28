"""T4, Chapter 11, fig:btx-three-xylenes-in-a-circle. The loop: sort, take out, turn, sort again."""

from _t4_11 import FULL, META, ORTHO, PARA, ROUND, arrow, figure, page, stream, tint, unit, words

H = 3.2


@figure("t4-11-three-xylenes-in-a-circle", size=(FULL, H), kind="drawing",
        alt="Fresh mixed xylenes enter a box that sorts. Para-xylene leaves on the right. Ortho- and meta-xylene go down to a box that turns them, and come back to the sorter with 24 percent of para among them.")
def draw(c):
    page(c, FULL, H)
    sort = unit(c, 6.8, 5.75, ["sort", "crystal or pore"], w=3.4, h=1.35, colour=PARA, strong=True)
    turn = unit(c, 6.8, 1.55, ["turn", "until equilibrium"], w=3.4, h=1.35, colour=ROUND, strong=True)
    def bar(x, y, parts, w=2.5):
        for part, ink in parts:
            v = w * part
            c.polygon([(x, y - 0.2), (x + v, y - 0.2), (x + v, y + 0.2), (x, y + 0.2)], fill=tint(ink, 0.4), color=ink, width=0.8)
            x += v
    stream(c, (3.0, 5.75), sort)
    words(c, 1.6, 6.5, "fresh feed")
    bar(0.35, 5.75, ((0.23, ORTHO), (0.53, META), (0.24, PARA)))
    stream(c, sort, (10.3, 5.75))
    words(c, 11.9, 6.5, "para-xylene", colour=PARA)
    bar(10.65, 5.75, ((1.0, PARA),))
    arrow(c, [(8.0, 5.07), (8.0, 2.25)], "round")
    words(c, 10.3, 4.3, "the rest: no para")
    bar(9.05, 3.65, ((0.3, ORTHO), (0.7, META)))
    arrow(c, [(5.6, 2.25), (5.6, 5.07)], "round")
    words(c, 3.3, 4.3, "para is back")
    bar(2.05, 3.65, ((0.23, ORTHO), (0.53, META), (0.24, PARA)))
    for x, t, ink in ((9.6, "ortho", ORTHO), (11.0, "meta", META), (12.4, "para", PARA)):
        c.polygon([(x - 0.35, 0.85), (x - 0.05, 0.85), (x - 0.05, 1.15), (x - 0.35, 1.15)], fill=tint(ink, 0.4), color=ink, width=0.8)
        words(c, x + 0.02, 1.0, t, pos="right")
