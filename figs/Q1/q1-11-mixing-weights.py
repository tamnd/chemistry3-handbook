"""Q1, Chapter 11, fig:pic-weights. The weight of the ionic terms, and the share of looks with both electrons in one half."""

import functools

from _q1_11 import FIRST, FULL, GREY, H2, MIXED, SECOND, figure, frame, level_axis, line, page, row, text, upright

H = 2.9


@functools.lru_cache(maxsize=None)
def at(R):
    """(ionic number, same half in the second picture, same half in the mixture), in percent, each with its best size."""
    zm, za = H2.lowest(lambda z: H2.mix(R, z), 0.7, 2.0, 32), H2.lowest(lambda z: H2.atoms(R, z), 0.7, 2.0, 32)
    ionic = H2.mixed(R, zm)[1]
    return ionic, 100 * H2.same_half(R, za, 1, 0), 100 * H2.same_half(R, zm, 1, ionic)


assert abs(at(1.4)[0] - float(row("curves", "R_bohr", "1.4")["ionic_over_covalent_size"])) < 1e-4
assert (round(at(1.4)[1]), round(at(1.4)[2])) == (36, 41)


@figure("q1-11-mixing-weights", size=(FULL, H), kind="graph",
        alt="Left, the number in front of the ionic terms against the distance: 0.24 at 1 bohr, a flat top of 0.26 near 1.4 bohr, then a fall to 0.01 at 6 bohr. Right, how often both electrons are in the same half, in percent: a flat dashed line at 50 for the first picture, a full line that falls from 41 to 1 for the second, and the mixture between them, near 41 at the bond length.")
def weights(c):
    page(c, FULL, H)
    f = frame(c, (1, 6), (0, 0.3), (1.2, 1.1, 6.1, 6.2))
    g = frame(c, (1, 6), (0, 60), (8.0, 1.1, 12.9, 6.2))
    upright(c, f, (0, 0.1, 0.2, 0.3), name=r"\lambda", unit="", digits=1)
    upright(c, g, (0, 10, 20, 30, 40, 50, 60), name=r"\text{same half}", unit=r"\%")
    for q in (f, g):
        level_axis(c, q, range(1, 5))
        c.segment(q(1.4, 0), q(1.4, q.yr[1]), color=GREY, width=0.7, dash="dotted")
    line(c, f, lambda x: at(x)[0], 1, 6, MIXED, 2.0, "dash dot", 51)
    c.point(f(1.4, at(1.4)[0]), color=MIXED, r=2.8)
    text(c, *f(1.45, 0.265), "0.26 at 1.4 bohr", MIXED, "above right", gap=4, size="small")
    c.segment(g(1, 50), g(6, 50), color=FIRST, width=1.9, dash="dashed")
    line(c, g, lambda x: at(x)[1], 1, 6, SECOND, 1.9, n=51)
    line(c, g, lambda x: at(x)[2], 1, 6, MIXED, 1.9, "dash dot", 51)
    text(c, *g(4.2, 50), "one orbital", FIRST, "above", gap=4, size="small")
    text(c, *g(2.9, 25), "mixture", MIXED, "above right", gap=2, size="small")
    text(c, *g(1.5, 15), "one at", SECOND, "right", gap=0, size="small")
    text(c, *g(1.5, 9.5), "each atom", SECOND, "right", gap=0, size="small")
