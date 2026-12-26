"""O2, Chapter 4, fig:gri-carbon-adds. Methylmagnesium bromide and ethanal: move A, and then a proton from water."""

from _o2 import move, page, state
from _o2_04 import go, say, sk

from chb.figlib import FULL, figure, molecules

H = 2.45


@figure("o2-04-carbon-adds", size=(FULL, H), kind="mechanism",
        alt="Three drawings. First methylmagnesium bromide and ethanal: one arrow goes from the bond between carbon and magnesium to the carbon atom of C=O, and one from the second bond of C=O to "
            "oxygen. Then the new molecule with a negative oxygen atom, beside MgBr with a plus, and water: an arrow goes from oxygen to a hydrogen atom of water. Last the alcohol propan-2-ol.")
def carbon_adds(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/methylmagnesium-bromide-and-ethanal.yaml")
    d, _ = state(c, m, 1, 0.3, 4.7, bond=0.82, letters=(1,))
    x = d.box[2] + 0.35
    go(c, x, 4.7, 1.3)
    move(c, "A", x + 0.6, 5.1)
    state(c, m, 2, x + 1.75, 4.7, bond=0.82, letters=(1,))
    go(c, 0.4, 1.55, 1.6, "then water")
    d, _ = state(c, m, 3, 2.5, 1.55, bond=0.82, letters=(1,))
    say(c, 11.6, 0.45, "propan-2-ol", "mutedtext")
    sk(c, "propan-2-ol", 11.6, 1.75, 0.8)
    say(c, 9.75, 1.55, "$=$")
