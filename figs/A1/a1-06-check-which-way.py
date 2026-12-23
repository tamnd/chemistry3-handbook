"""A1, Chapter 6, fig:act-check-which-way. Two pictures of the last form of citric acid against the pH; one of them is wrong."""

from _a1_06 import CITRIC, STRUT, THREE, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def last(ph_, k):
    """The share of the last form, from its last proton only."""
    return 1 / (1 + 10 ** (k - ph_))


@figure("a1-06-check-which-way", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two graphs of the share of the last form of citric acid against the pH. In the left one the dashed curve with salt lies at lower pH than the solid curve, in the "
            "right one at higher pH.")
def which(c):
    page(c, FULL, 2.3)
    k0, k1 = CITRIC[0.0][2], CITRIC[1.0][2]
    for x0, name, moved in ((1.25, "left", k1), (7.9, "right", 2 * k0 - k1)):
        f = ph.Frame(c, (3, 9), (0, 1), box=(x0, 1.05, x0 + 5.2, 4.75))
        f.axes("", "", xticks=range(3, 10), yticks=(0, 0.5, 1), yticklabels=("0", "0.5", "1"), grid=True)
        c.path(f.fn(lambda p: last(p, k0)), color=THREE, width=1.6)
        c.path(f.fn(lambda p, m=moved: last(p, m)), color="ink", width=1.4, dash="dashed")
        c.text((x0 + 2.6, 0.27), "pH", color="mutedtext")
        c.text((x0, 5.3), STRUT + rf"share of $\mathrm{{Cit^{{3-}}}}$: picture {name}", pos="right", gap=0)
