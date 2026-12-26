"""A3, Chapter 9, fig:clm-three-views. The tube, the grains with their guests, and the trace."""

from _a3_09 import FIRST, GRAIN, GREY, SECOND, STEEL, STREAM, box, field, guest, hills, math, page, plot, tint, words
from chb.figlib import FULL, figure

H = 3.0


@figure("a3-09-three-views-column", size=(FULL, H), kind="three-views",
        alt="Three frames. What you see: a tube of steel with a nut at each end. What the particles do: grains in a stream; some guests float with "
            "arrows of equal length, others sit on a grain. What the symbols say: a trace with a hump and two hills, and the sentence that all float "
            "equally long.")
def draw(c):
    page(c, FULL, H)
    for (x0, x1), t in zip(((0.1, 3.3), (3.45, 9.0), (9.15, 13.36)), ("what you see", "what the particles do", "what the symbols say"), strict=True):
        box(c, x0, 0.2, x1, 6.85)
        words(c, (x0 + x1) / 2, 7.25, t)
    field(c, 1.35, 1.6, 2.05, 5.7, tint(STEEL, 0.6))
    c.polygon([(1.35, 1.6), (2.05, 1.6), (2.05, 5.7), (1.35, 5.7)], color="ink", width=1.1)
    for y in (1.6, 5.7):
        c.polygon([(1.15, y - 0.25), (2.25, y - 0.25), (2.25, y + 0.25), (1.15, y + 0.25)], fill=tint(STEEL, 0.3), color="ink", width=1.1)
    c.segment((1.7, 5.95), (1.7, 6.6), color=STEEL, width=2.4)
    c.segment((1.7, 1.35), (1.7, 0.75), color=STEEL, width=2.4)
    words(c, 2.4, 3.65, "steel", "mutedtext", "right")
    field(c, 3.6, 1.5, 8.85, 5.6, tint(STREAM, 0.9))
    for x, y in ((4.7, 4.55), (6.35, 4.75), (8.0, 4.45), (5.5, 3.1), (7.2, 3.0), (4.35, 2.35), (8.2, 2.2)):
        c.circle((x, y), 0.6, fill=tint(GRAIN, 0.45), color=GRAIN, width=1.0)
    for x, y, kind in ((3.95, 3.45, 0), (6.2, 3.85, 1), (7.45, 3.85, 1), (5.35, 5.35, 1), (6.25, 2.15, 0), (5.35, 1.8, 1)):
        guest(c, x, y, kind)
        c.arrow((x + 0.15, y), (x + 0.72, y), color=STREAM, width=1.1)
    for x, y, a, kind in ((4.7, 4.55, 200, 0), (6.35, 4.75, 300, 0), (5.5, 3.1, 60, 0), (7.2, 3.0, 150, 0), (8.2, 2.2, 100, 1),
                          (8.0, 4.45, 20, 0), (4.35, 2.35, 330, 1)):
        guest(c, x + 0.7 * math.cos(math.radians(a)), y + 0.7 * math.sin(math.radians(a)), kind)
    words(c, 6.22, 6.3, "some float, and some sit on a grain")
    words(c, 6.22, 0.8, "all arrows are equally long", STREAM)
    f = plot(c, (9.6, 3.0, 13.1, 6.2), (0, 8), (0, 1.2), (1.5, 3.0, 6.0), xlabels=("$t_0$", "$t_1$", "$t_2$"))
    hills(c, f, (0, 8), [(1.5, 0.1, 0.25, 0, GREY), (3.0, 0.16, 1.0, 0, SECOND), (6.0, 0.32, 0.5, 0, FIRST)])
    words(c, 11.35, 1.85, "all float for $t_0$,")
    words(c, 11.35, 1.35, "the rest is sitting")
