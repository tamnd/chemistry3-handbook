"""P3, Chapter 9, fig:ice-lean. The shift of nine changes for 1 atm more pressure, from the book of Findlay (1904)."""

from _p3_09 import ICE, STOCK, WORK, page, physics, rect, words

from chb.figlib import FULL, figure

CASES = (("camphor melts", 0.13), ("p-azoxyanisole, cloudy to clear", 0.0485), ("sulfur, one solid to the other", 0.045), ("p-azoxyanisole, solid to cloudy", 0.032), ("organic solids melt, mean", 0.03),
         ("white phosphorus melts", 0.029), ("monoclinic sulfur melts", 0.024), ("ice melts", -0.0075), ("ammonium nitrate, solid to solid", -0.0148))


@figure("p3-09-most-lines-lean-right", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Nine bars. Seven go to the right, from monoclinic sulfur with 0.024 to camphor with 0.13 kelvin for one atmosphere. Two go to the left: ice with 0.0075 and ammonium nitrate with 0.0148.")
def lean(c):
    page(c, FULL, 3.1)
    f = physics.Frame(c, (-0.02, 0.14), (0, 9), box=(6.0, 1.15, 12.3, 7.7))
    f.axes("", "", "", "", xticks=(0, 0.05, 0.1), yticks=(), over=0.0)
    words(c, 9.15, 0.3, "shift in K for 1 atm", "mutedtext")
    assert sum(v > 0 for _, v in CASES) == 7
    for k, (name, v) in enumerate(CASES):
        y = 8.5 - k
        col = WORK if v > 0 else ICE
        p, q = f(min(v, 0), y - 0.3), f(max(v, 0), y + 0.3)
        rect(c, p[0], p[1], q[0], q[1], col, None)
        words(c, 5.0, p[1] + 0.22, name, "ink" if v > 0 else ICE, pos="left", size="small")
        words(c, q[0] + 0.12, p[1] + 0.22, (f"{v:g}" if v > 0 else f"${v:g}$"), col, pos="right", size="small")
    c.segment(tuple(f(0, 0)), tuple(f(0, 9)), color=STOCK, width=1.4)
