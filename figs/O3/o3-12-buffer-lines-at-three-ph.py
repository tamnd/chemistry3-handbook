"""O3, Chapter 12: buffer lines at three ph."""

from _o3_12_draw import FULL, page, ACID, axes, BASE, CENTRE, FREE, model, words, figure


@figure("o3-12-buffer-lines-at-three-ph", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Two graphs of the rate constant against the whole buffer, each with lines at pH 4, 5 and 6. On the left, where "
            "the acid helps, the line at pH 4 is steepest. On the right, where the base helps, the line at pH 6 is steepest.")
def buffer_lines_at_three_ph(c):
    page(c, FULL, 2.85)
    for j, (title, base) in enumerate((("the acid half helps", False), ("the base half helps", True))):
        x0 = 1.3 + 6.6 * j
        at = axes(c, (x0, x0 + 4.3, 1.1, 5.7), (0, 0.2), (0, 3), [0, 0.1, 0.2], [0, 1, 2, 3], "whole buffer, mol/L", "$k_\\mathrm{obs},\\ 10^{-3}\\ \\mathrm{1/s}$")
        for ph, dash, ink in ((4, "solid", FREE), (5, "dashed", CENTRE), (6, "dash dot", BASE)):
            share = 1 / (1 + 10 ** (5 - ph))
            share = share if base else 1 - share
            c.path([at(0, 0.6), at(0.2, 0.6 + 2.2 * share)], color=ink, width=1.7, dash=dash)
            words(c, at(0.2, 0)[0] + 0.12, at(0, 0.6 + 2.2 * share)[1], f"pH {ph}", ink, pos="right")
        words(c, x0 + 2.2, 6.75, title, ACID if not base else BASE)
    model(c, 13.4, 0.25)
