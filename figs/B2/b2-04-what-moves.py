"""B2, Chapter 4, fig:nad-what-moves. A hydride goes from lactate to the ring of NAD+, and the H of the OH to a nitrogen atom of the enzyme."""

from _b2_04 import ELECTRON, molecules, np, page, rest, say, state
from chb.figlib import FULL, figure

H = 3.6


@figure("b2-04-what-moves", size=(FULL, H), kind="mechanism",
        alt="Above, the ring of NAD plus with R on its nitrogen atom, lactate, and a ring with nitrogen that belongs to the enzyme. The nitrogen of "
            "the enzyme takes the hydrogen of the OH, the pair of this bond becomes the second bond of C=O, the blue pair of the C-H bond goes with "
            "its hydrogen to the ring, and two pairs move in the ring. Below, NADH with two hydrogen atoms at its carbon atom, and pyruvate.")
def draw(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/nad-model-and-lactate.yaml")
    for k, y, (a, b) in ((1, 6.45, (14, 11)), (2, 2.95, (4, 11))):
        d, at = state(c, m, k, 1.6, y, bond=0.8)
        p, q = np.asarray(at(a)), np.asarray(at(b))
        c.segment(tuple(p), tuple(p + 0.75 * (q - p)), color=ELECTRON, width=2.8)
        rest(c, d, m.states[k - 1].index[7] + 1)
        e = np.asarray(at(24))
        say(c, e[0] + 0.1, e[1] + 0.05, "enzyme", "right", "mutedtext")
        for n, words, dy in ((1, r"$\mathrm{NAD^+}$" if k == 1 else "NADH", -1.35), (13, "lactate" if k == 1 else "pyruvate", -0.42)):
            w = np.asarray(at(n))
            say(c, w[0], w[1] + dy, words, color="mutedtext")
    c.arrow((0.3, 3.1), (1.3, 3.1), width=1.0)
