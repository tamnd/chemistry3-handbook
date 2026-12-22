"""P2, Chapter 9, fig:buf-phosphate-crowd. Eight mixtures of 1943 on two axes, and the blood standard of 1961."""

from _p2_08 import ACID
from _p2_09_nbs import BENT, POINT_1961, ROWS, STRAIGHT, crowd

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

MISS = POINT_1961[1] - STRAIGHT[0] - STRAIGHT[1] * crowd(POINT_1961[0])
assert round(MISS, 3) == 0.017


@figure("p2-09-phosphate-crowd", size=(FULL, 2.8), panels=2, kind="graph", aspect="auto",
        alt="Two graphs of the working pK of phosphate for eight mixtures. (a) Against the square root of the ionic strength "
            "the points fall from 7.01 to 6.64 and bend away from a straight line, which meets the axis at 7.09. (b) "
            "Against the square root divided by one plus 1.25 times the square root they lie on a straight line that "
            "meets the axis at 7.198. An open circle, the buffer for blood of 1961, lies a little above the line.")
def phosphate_crowd(a, b):
    for f, xmax, xt, name, (cut, slope, _), pts in (
            (a, 0.72, (0, 0.2, 0.4, 0.6), "\\sqrt{I}", BENT, ROWS),
            (b, 0.4, (0, 0.1, 0.2, 0.3, 0.4), "x", STRAIGHT, [(crowd(r), p) for r, p in ROWS])):
        pl.plot_frame(f, 0, xmax, 6.6, 7.25, x=name, y="\\mathrm{p}K'", xticks=xt, yticks=(6.6, 6.8, 7.0, 7.2))
        end = 0.97 * xmax
        f.segment((0, cut), (end, cut + slope * end), color="ink", width=1.0)
        f.points(pts, color=ACID, r=2.4)
        f.label((0, cut), f"{cut:.3f}", pos="above right", gap=5)
    x, y = crowd(POINT_1961[0]), POINT_1961[1]
    b.points([(x, y)], color="ink", r=3.0, hollow=True)
    b.label((x, y), "1961", pos="above right", gap=4, tick=False)
    a.caption = "the first axis: the points bend"
    b.caption = "the better axis: a line"
