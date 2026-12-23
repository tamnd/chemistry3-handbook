"""P3, Chapter 10, fig:mix-raoult-and-real. Three mixtures of 1900: less pressure than Raoult's law, as much, and more."""

from _p3 import page
from _p3_10 import BROMIDES, CS2_ACETONE, FIRST, SECOND, pl, rows_39

from chb.figlib import FULL, figure

H = 2.65
ROWS = rows_39()
T39 = [[0, *(r[0] for r in ROWS), 1], [0, *(r[1] for r in ROWS), 293.1], [344.5, *(r[2] for r in ROWS), 0], [344.5, *(r[3] for r in ROWS), 293.1]]


def columns(t):
    return [t["x_percent"] / 100, t["p1_mmHg"], t["p2_mmHg"], t["total_mmHg"]]


CASES = ((T39, 293.1, 344.5, 400, ("chloroform", "acetone"), "low"),
         (columns(BROMIDES), 127.2, 172.6, 200, ("1,2-dibromopropane", "1,2-dibromoethane"), "as expected"),
         (columns(CS2_ACETONE), 512.3, 343.8, 800, ("carbon disulfide", "acetone"), "high"))


@figure("p3-10-raoult-and-real", size=(FULL, H), kind="graph",
        alt="Three graphs of pressure against composition, each with the straight lines of Raoult's law. For chloroform and acetone "
            "the measured dots lie below the lines, and the total has a lowest point near 248 millimetres of mercury. For the two bromides "
            "the dots lie on the lines. For carbon disulfide and acetone they lie above, and the total has a highest point near 655.")
def raoult_and_real(c):
    page(c, FULL, H)
    for k, (cols, pa, pb, top, words, verdict) in enumerate(CASES):
        x0 = 0.95 + 4.4 * k
        f = pl.Frame(c, (0, 1), (0, top), box=(x0, 1.35, x0 + 3.35, 5.5))
        f.axes("", "", "", "", xticks=(0, 0.5, 1), yticks=[top * j / 4 for j in range(5)], over=0.12)
        for a, b, colour in ((0, pa, FIRST), (pb, 0, SECOND), (pb, pa, "ink")):
            c.segment(f(0, a), f(1, b), color="muted", width=0.7, dash="dashed")
        for col, colour, r in ((1, FIRST, 1.4), (2, SECOND, 1.4), (3, "ink", 1.4)):
            c.points(f.pts(cols[0], cols[col]), r=r, color=colour)
        for y, t, colour in ((0.64, words[0], FIRST), (0.24, words[1], SECOND)):
            c.text((x0 + 1.67, y), t, color=colour, size="footnotesize")
        c.text((x0 + 1.67, 6.4), verdict)
    c.text((0.1, 5.95), "$p$, mmHg", pos="right", size="footnotesize")
