"""T2, Chapter 3, fig:cdc-look-here-first. Two layers of the same material: a gentle fall with a thin arrow, a steep fall with a thick one."""

from _t2_03 import BACK, COLD, FULL, GREY, HEAT, MARK, STILL, falls, figure, flux, graph, page, rect, words


@figure("t2-03-look-here-first", size=(FULL, 2.6), kind="graph",
        alt="Two layers of the same thickness, each with a red hot face on the left and a blue cold face on the right. In the first one "
            "the temperature falls gently and the arrow of the heat is thin. In the second one it falls steeply and there are three arrows.")
def views(c):
    page(c, FULL, 2.6)
    for x, top, name, n in ((1.3, 0.35, "a gentle fall, a little heat", 1), (8.0, 1.05, "a steep fall, much heat", 3)):
        w, y0, y1 = 4.2, 1.0, 5.4
        rect(c, x, y0, x + w, y1, colour=GREY, fill=STILL, k=0.93, width=0.7, layer=BACK)
        a, b = y0 + 2.0 + 2.1 * top, y0 + 2.0
        c.segment((x, y0), (x, y1), color=HEAT, width=3.0)
        c.segment((x + w, y0), (x + w, y1), color=COLD, width=3.0)
        c.path([(x, a), (x + w, b)], color="ink", width=2.0)
        c.circle((x, a), 0.1, fill=HEAT, color=HEAT, width=0.6, layer=MARK)
        c.circle((x + w, b), 0.1, fill=COLD, color=COLD, width=0.6, layer=MARK)
        for i in range(n):
            y = 1.95 - 0.38 * (i + (0.7 if n == 1 else 0))
            flux(c, (x + 0.3, y), (x + w - 0.3, y), "heat", width=1.5)
        words(c, x + w / 2, 6.1, name)
        words(c, x, 0.55, "hot face", colour=HEAT)
        words(c, x + w, 0.55, "cold face", colour=COLD)
    words(c, 3.55, 4.75, "temperature")
