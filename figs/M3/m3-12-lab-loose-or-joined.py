"""M3, Chapter 12, section 6. The two piles of paper over the edge of a table, with the computed bends."""

# names
from _m3 import CRACK, GREY, PULL, page, rect, says, words
from _m3_12 import CARBON, WOOD, sag

from chb.figlib import BACK, FILL, FULL, MAIN, figure, tint
# end

H = 3.1


@figure("m3-12-lab-loose-or-joined", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Two piles of paper strips on two tables, seen from the side. A book lies on the near end of each pile, and 15 centimetres stick out over the edge. The loose pile hangs down in a deep bend, and its end is 107 millimetres below the table top. The joined pile sticks out nearly level, and its end is 3 millimetres below. An upright ruler stands beside each free end.")
def piles(c):
    page(c, FULL, H)
    scale, top = 3.5 / 150, 5.1
    for x, n, name, value in ((2.6, 1, "eight loose strips", "107 mm"), (9.2, 8, "eight joined strips", "3 mm")):
        c.path([(x - 2.2, top - 0.35), (x, top - 0.35), (x, top), (x - 2.2, top)], closed=True, color=WOOD, width=1.2, fill=tint(WOOD, 0.72), layer=FILL)
        rect(c, x - 1.6, 1.35, x - 1.3, top - 0.35, colour=WOOD, width=1.0, fill=tint(WOOD, 0.72), layer=FILL)
        bend = sag(n)
        rows = 4 if n == 1 else 1
        for i in range(rows):
            up = 0.035 + (0.05 * i if n == 1 else 0.05)
            pts = [(x - 2.0, top + up)] + [(x + scale * u, top + up - scale * v) for u, v in bend[::10]]
            c.path(pts, color=CARBON, width=1.1 if n == 1 else 4.0)
        rect(c, x - 2.0, top + 0.24, x - 0.45, top + 0.75, colour=PULL, width=1.1, fill=tint(PULL, 0.72), layer=MAIN)
        words(c, x - 1.22, top + 0.5, "book")
        u, v = bend[-1]
        ex, ey = x + scale * u, top - scale * v
        rx = ex + 0.35
        rect(c, rx, top - 3.4, rx + 0.3, top + 0.35, colour=GREY, width=0.9, fill=tint("#FACC15", 0.72), layer=FILL)
        for k in range(0, 160, 10):
            y = top - scale * k
            if y > top - 3.4:
                c.segment((rx, y), (rx + (0.2 if k % 50 == 0 else 0.12), y), color="ink", width=0.7, layer=MAIN)
        c.segment((x, top), (rx, top), color="mutedtext", width=0.8, dash="dashed", layer=BACK)
        c.segment((ex + 0.03, ey), (rx, ey), color=CRACK, width=1.4)
        words(c, rx + 0.42, (top + ey) / 2 if n == 1 else top - 0.1, value, pos="right", colour=CRACK)
        words(c, x + 0.7, 6.9, rf"\textbf{{{name}}}")
    says(c, 13.35, 0.3, "computed for 80 g paper with 15 cm free; the thickness is drawn too large")
