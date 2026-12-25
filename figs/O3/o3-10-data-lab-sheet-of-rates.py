"""O3, Chapter 10, fig:may-lab-sheet. The empty sheet with five points and two open places."""

from _o3_10 import GREY, dots, page, plot, points, spot, words

from chb.figlib import FULL, figure

H = 3.3
ROW = sorted(points("DMAP"), reverse=True)


@figure("o3-10-data-lab-sheet-of-rates", size=(FULL, H), kind="graph",
        alt="A frame of squares, E from -11 to -3 and lg k from 3 to 8, with the five points of cations 2 to 6. A question mark stands over E = -3.85 for cation 1 and over "
            "E = -10.04 for cation 7.")
def sheet(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 12.4, 7.35), (-11, -3), (3, 8), range(-11, -2), range(3, 9))
    dots(c, f, ROW[1:-1], r=0.09)
    for k, (e, y) in enumerate(ROW, 1):
        if k in (1, 7):
            c.segment(spot(f, e, 3), spot(f, e, 8), color=GREY, width=0.9, dash="dashed")
            p = spot(f, e, 4 if k == 1 else 7)
            words(c, p[0] + (-0.15 if k == 1 else 0.15), p[1], f"cation {k}: ?", GREY, "left" if k == 1 else "right")
        else:
            p = spot(f, e, y)
            words(c, p[0] - 0.2, p[1] + 0.25, str(k), "mutedtext", "left")
