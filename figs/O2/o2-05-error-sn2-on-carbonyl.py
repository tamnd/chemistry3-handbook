"""O2, Chapter 5, fig:acy-error-sn2. Wrong: out while the other comes in, and the C=O looks on. Right: move A."""

from _o2_05 import CENTRE, IN, OUT, WRONG, bent, cross, hook, lines, mark, move, page, panel, state, step

from chb.figlib import FULL, figure

M = step("hydroxide-and-ethyl-acetate")
H = 2.2


@figure("o2-05-error-sn2-on-carbonyl", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two panels. Left, with a red cross: hydroxide and ethyl acetate with two arrows, one from hydroxide to the carbon atom and one from the bond between carbon and oxygen "
            "to the oxygen atom of the OCH2CH3 group; nothing happens at the C=O. Right, with a green hook: the first arrow is the same, and the second one goes from the C=O bond "
            "up to its oxygen atom.")
def error(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 6.6, 5.5, WRONG, 0.96)
    panel(c, 6.86, 0.1, 13.36, 5.5, "#0F6868", 0.96)
    cross(c, 6.15, 5.05, 0.18)
    hook(c, 12.9, 5.05, 0.22)
    _, at = state(c, M, 1, 0.55, 3.1, bond=0.82, letters=(3,), arrows=False)
    p, q, o = at(2), at(4), at(6)
    bent(c, (p[0] + 0.3, p[1] - 0.05), (q[0] - 0.12, q[1] + 0.12), 0.25, WRONG)
    bent(c, ((q[0] + o[0]) / 2 + 0.05, (q[1] + o[1]) / 2 + 0.06), (o[0] + 0.12, o[1] + 0.27), 0.3, WRONG)
    _, at = state(c, M, 1, 7.3, 3.1, bond=0.82, letters=(3,))
    mark(c, at(2), IN)
    mark(c, at(6), OUT)
    move(c, "A", 7.35, 5.0)
    lines(c, 3.35, 0.85, ("in and out at once,", "and the C=O looks on"), WRONG)
    lines(c, 10.1, 0.85, ("the pair of the C=O goes up,", "and the group is still there"), CENTRE)
