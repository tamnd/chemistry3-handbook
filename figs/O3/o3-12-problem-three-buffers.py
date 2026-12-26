"""O3, Chapter 12: problem three buffers."""

from _o3_12_draw import FULL, page, ACID, axes, BASE, computed, GREY, model, words, figure


@figure("o3-12-problem-three-buffers", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The rate constant against the whole buffer from 0 to 0.2 moles per litre, with five points on each of three "
            "rising lines. The line at pH 6 is the steepest and reaches 20 at 0.2, the one at pH 5 reaches 12, and the one at "
            "pH 4 reaches 5, in ten to the minus four per second.")
def problem_three_buffers(c):
    page(c, FULL, 2.9)
    at = axes(c, (1.5, 9.7, 1.1, 6.4), (0, 0.21), (0, 22), [0, 0.05, 0.1, 0.15, 0.2], [0, 5, 10, 15, 20], "whole buffer in mol/L", "$k_\\mathrm{obs}$ in $10^{-4}$ 1/s")
    for u in (0.05, 0.1, 0.15, 0.2):
        c.segment(at(u, 0), at(u, 22), color="light", width=0.5, layer=0)
    for v in (5, 10, 15, 20):
        c.segment(at(0, v), at(0.21, v), color="light", width=0.5, layer=0)
    for ph, ink, dash in ((4, ACID, "solid"), (5, GREY, "dashed"), (6, BASE, "solid")):
        part = 1 / (1 + 10 ** (5.0 - ph))
        k = lambda q: 1e4 * (2.0e-4 + 1.0 * 10.0 ** -ph + 0.010 * part * q)
        c.path([at(0, k(0)), at(0.2, k(0.2))], color=ink, width=1.6, dash=dash)
        for q in (0, 0.05, 0.1, 0.15, 0.2):
            computed(c, *at(q, k(q)), ink, 0.09)
        words(c, at(0.21, 0)[0] + 0.15, at(0, k(0.2))[1], f"pH {ph}.0", ink, pos="right")
    model(c, 13.4, 0.4)
