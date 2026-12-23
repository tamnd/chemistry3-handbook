"""S14, Chapter 7, fig:rng-flat-or-chair. The ring of benzene and the ring of cyclohexane, a little from above. The moving figure
is interactive/flat-or-chair."""

from _s14 import page
from _s14_06 import built
from _s14_07 import CHAIR, FLAT, UP6

from chb.figlib import FULL, figure

BONDS = [(k, (k + 1) % 6, 1) for k in range(6)]


@figure("s14-07-flat-or-chair", size=(FULL, 1.9), kind="molecule-3d",
        alt="Two rings of six carbon atoms, seen a little from above. Left, the ring of benzene lies flat like a plate, with a height of 0 pm. Right, the "
            "ring of cyclohexane: every second atom stands higher, and the height is 46 pm.")
def rings(c):
    page(c, FULL, 1.9)
    for x, points, name, high in ((3.4, FLAT, "benzene", 0.0), (10.0, CHAIR, "cyclohexane", 200 * UP6)):
        built(c, [("C", q) for q in points], BONDS, turn=12, tilt=26, scale=1.3, at=(x, 3.0), k=0.85)
        c.text((x, 1.05), name)
        c.text((x, 0.45), f"height {high:.0f} pm", size="small")
