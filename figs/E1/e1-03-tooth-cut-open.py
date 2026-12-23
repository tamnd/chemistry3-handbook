"""E1, Chapter 3, fig:tee-cut. A tooth cut open, with its three layers."""

from _e1 import page
from _e1_03 import STRUT, tooth

from chb.figlib import FULL, figure


@figure("e1-03-tooth-cut-open", size=(FULL, 2.6), kind="drawing",
        alt="A molar cut from top to root. A grey cap of enamel lies over the brown dentine, which goes down into two roots. In the middle is the red pulp with two "
            "channels to the tips of the roots. The gum meets the tooth at its neck.")
def cut(c):
    page(c, FULL, 2.6)
    tooth(c, 6.2, 3.25, 1.1, gum=True)
    for at, end, head, below in (((7.42, 4.5), (9.0, 5.4), "enamel", "96 \\% mineral, no cells"), ((7.05, 3.6), (9.0, 3.95), "dentine", "70 \\% mineral, with collagen"),
                                 ((6.35, 3.6), (9.0, 2.5), "pulp", "blood vessels and nerves")):
        c.segment(at, end, color="muted", width=0.7)
        c.text((end[0] + 0.1, end[1] + 0.18), STRUT + head, pos="right", gap=0)
        c.text((end[0] + 0.1, end[1] - 0.24), STRUT + below, pos="right", gap=0, color="mutedtext")
    c.segment((4.6, 3.2), (3.4, 3.95), color="muted", width=0.7)
    c.text((3.3, 3.95), STRUT + "gum", pos="left", gap=0)
    c.segment((5.4, 1.0), (3.4, 1.35), color="muted", width=0.7)
    c.text((3.3, 1.35), STRUT + "root, in the bone", pos="left", gap=0)
