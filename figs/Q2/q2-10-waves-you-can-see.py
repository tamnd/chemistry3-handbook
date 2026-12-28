"""Q2, Chapter 10, fig:irn-acetone-motion. Three motions of acetone with their arrows."""

from _q2_10 import FULL, HYBRID, acetone_up, arrows, lines, page, strongest, words

from chb.figlib import figure


@figure("q2-10-waves-you-can-see", size=(FULL, 2.6), kind="molecule-3d",
        alt="Acetone three times with arrows on its atoms. Left, the carbon and the oxygen atom of the C=O bond move toward each other. Middle, the hydrogen "
            "atoms of both CH3 groups close like umbrellas. Right, the two CH3 groups swing against the middle carbon atom.")
def fig(c):
    page(c, FULL, 2.6)
    turn = acetone_up()
    for x, low, high, name in ((2.3, 1700, 1900, "C=O stretch"), (6.85, 1370, 1440, "umbrella of CH$_3$"), (11.4, 1220, 1300, "C-C-C stretch")):
        n = strongest("acetone", low, high)
        w, _ = lines("acetone")[n - 1]
        arrows(c, "acetone", n, (x, 3.75), 0.95, 0, 0, long=1.3, rotate=turn)
        words(c, x, 1.35, name)
        words(c, x, 0.7, f"{w:.0f} cm$^{{-1}}$", color=HYBRID)
