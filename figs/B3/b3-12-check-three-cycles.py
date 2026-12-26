"""B3, Chapter 12, fig:pcr-check-three. Three model curves with the yield 0.9 whose starts differ by three cycles, (1.9)^3 = 6.9. Drawn for this page."""

from _b3 import GREY, WRONG, note
from _b3_01 import plot, words
from _b3_12 import page
from chb.figlib import FULL, figure

INKS = ("#0F6868", "#B45309", "#6D28D9")


def light(first, n=40, y=0.9):
    """Copies as a share of the flat end; the yield falls with it."""
    v, out = 0.1 / 1.9**first, []
    for _ in range(n + 1):
        out.append(v)
        v += v * y * max(0, 1 - v)
    return out


@figure("b3-12-check-three-cycles", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Light against the cycle for three glasses A, B and C. They have the same form and the same flat end, and each is three cycles later than the one before. A dashed line crosses them at the cycles 20, 23 and 26.")
def check_three(c):
    page(c, FULL, 2.5)
    at = plot(c, 1.2, 1.15, 11.9, 4.4, (10, 36), (0, 1.05), [10, 14, 17, 20, 23, 26, 29, 32, 36], [0, 0.5, 1], "cycle", "light above the ground")
    for name, ink, first in zip("ABC", INKS, (20.13, 23.13, 26.13), strict=True):
        v = light(first)
        c.path([at(n, v[n]) for n in range(10, 37)], color=ink, width=1.8, smooth=False)
        k = next(n for n in range(41) if v[n] > 0.72)
        p = at(k, v[k])
        words(c, p[0] - 0.42, p[1] + 0.05, name, colour=ink)
    c.segment(at(10, 0.1), at(36, 0.1), color=WRONG, width=1.2, dash="dashed")
    words(c, at(10.4, 0)[0], at(0, 0.18)[1], "the line", "right", WRONG)
    note(c, 13.3, 6.0, "drawn for this page")
