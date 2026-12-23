"""A2, Chapter 9, fig:exh-partial. The two drawings of N,N-dimethylmethanamide."""

from _a2_09 import FULL, PROTON, STRUT, figure, molecules, np, page

WAY = molecules.mechanism("mechanisms/n-n-dimethylmethanamide-two-drawings.yaml")


@figure("a2-09-partial-double-bond", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="Two Lewis drawings with a double-headed arrow between them. Left, C=O and a lone pair on nitrogen, with a curved arrow into the C-N bond and one from the "
            "C=O bond to oxygen. Right, C=N with a plus on nitrogen and a minus on oxygen. One CH3 stands on the side of oxygen, the other one on the side of H.")
def partial(c):
    page(c, FULL, 1.9)
    b = 1.1
    for k, x in enumerate((2.6, 9.3)):
        d = molecules.state(c, WAY, k + 1, (x, 2.45 + b), bond=b, letters=(2, 4, 5))
        if k == 0:
            molecules.reaction_arrow(c, (x + 3.2, 2.2), "<->", 1.0)
        for n, w in ((4, "side of O"), (5, "side of H")):
            p = np.asarray(d.atom(WAY.states[k].index[n] + 1), float)
            c.text((p[0] + (0.0 if n == 4 else 0.75), p[1] + (0.5 if n == 4 else 0)), STRUT + w, color=PROTON, pos="center" if n == 4 else "right", gap=0)
