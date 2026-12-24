"""O2, Chapter 5, fig:acy-activate. Up a step first, then down: the same trick in a flask and in a cell.
Classes and letters only. The figure names no reagent that lifts the acid in a flask. Left out on purpose: names of activating reagents,
conditions, and every amine other than the class H2N-R."""

from _o2_05 import OUT, PLACES, bent, general, lines, page, panel, words

from chb.figlib import FULL, figure

H = 3.3


@figure("o2-05-activate-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two panels, in the flask and in the cell. In each an acid R-COOH stands on a low step. An arrow leads up to a high step with R-CO-Z, and from there an arrow leads down "
            "to an amide on a step below the acid. In the flask Z is a group that leaves well, and a reactive substance pays. In the cell Z is a phosphate group or a sulfur "
            "atom, and ATP pays.")
def lift(c):
    page(c, FULL, H)
    for x0, title, z, pays in ((0.1, "in a flask", "Z", ("a reactive", "substance pays")), (6.85, "in a cell", "Z", ("ATP", "pays"))):
        panel(c, x0, 0.75, x0 + 6.5, 8.25, "muted", 0.96)
        words(c, x0 + 0.3, 7.85, title, "accent", "right")
        acid, top, low = (x0 + 0.35, 3.3), (x0 + 2.35, 6.0), (x0 + 4.25, 1.9)
        for (x, y), w in ((acid, 1.95), (top, 1.95), (low, 1.95)):
            c.segment((x, y - 0.28), (x + w, y - 0.28), color="ink", width=1.6)
        general(c, "[CH3:1][C:2](=[O:3])[OH:4]", PLACES, acid[0] + 0.15, acid[1] + 0.68, {1: "R"}, bond=0.62)
        general(c, "[CH3:1][C:2](=[O:3])[CH3:4]", PLACES, top[0] + 0.25, top[1] + 0.68, {1: "R", 4: z}, {4: OUT}, bond=0.62)
        general(c, "[CH3:1][C:2](=[O:3])[NH:4][CH3:5]", PLACES, low[0] + 0.02, low[1] + 0.75, {1: "R", 5: "R"}, {}, bond=0.58)
        bent(c, (acid[0] + 0.7, 4.95), (top[0] - 0.1, 6.35), 0.35, "#B45309", width=1.4)
        lines(c, x0 + 1.3, 6.85, pays, "#B45309")
        bent(c, (top[0] + 2.1, 6.2), (low[0] + 1.2, 3.65), 0.5, "#0F6868", width=1.4)
        words(c, x0 + 6.3, 6.75, r"$\mathrm{H_2N{-}R}$", "#0F6868", "left")
        words(c, x0 + 6.3, 6.3, "comes in", "#0F6868", "left")
    words(c, 3.35, 0.35, "Z: any group that leaves well", OUT)
    words(c, 10.1, 0.35, "Z: a phosphate group, or a sulfur atom", OUT)
