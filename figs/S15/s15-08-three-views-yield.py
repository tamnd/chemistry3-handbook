"""S15, Chapter 8, fig:yld-three-views-yield. Chalk on a filter in the three views."""

from _s15 import MARK
from _s15_08 import dust, funnel, glass

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import particles as pt

assert f"{0.87 / 1.00:.2f}" == "0.87"


def grain(c, x, y, rows, cols, r):
    """A grain of chalk: calcium ions and carbonate ions in turn."""
    for i in range(rows):
        for j in range(cols):
            p = (x + (j - (cols - 1) / 2) * 3.0 * r, y + (i - (rows - 1) / 2) * 2.9 * r)
            pt.molecule(c, p, "Ca^2+" if (i + j) % 2 else "CO3^2-", r=0.9 * r if (i + j) % 2 else 0.62 * r)


@figure("s15-08-three-views-yield", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="A yield in three views. What you see: white powder on a filter paper in a funnel over a glass with clear water. What the particles do: two large grains of calcium ions and carbonate ions lie on the fibres of the paper, "
            "and one tiny grain falls through a gap. What the symbols say: 0.87 g divided by 1.00 g is 87 percent.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    glass(see, 5.0, 0.9, 4.0, 2.9, 0.5)
    funnel(see, 5.0, 4.1, 4.6, powder=0.62)
    see.text((5.0, 8.3), "white powder")
    grain(do, 2.45, 6.65, 3, 3, 0.5)
    grain(do, 7.55, 5.95, 2, 3, 0.5)
    for a, b in ((0.3, 1.9), (2.3, 4.1), (6.1, 7.7), (8.1, 9.7)):
        do.segment((a, 4.1), (b, 4.1), color="#A16207", width=4.0)
    do.arrow((5.1, 4.6), (5.1, 2.8), color=MARK, width=1.3)
    grain(do, 5.1, 1.85, 1, 2, 0.5)
    do.text((2.2, 3.3), "paper", color="mutedtext")
    do.text((5.1, 0.55), "not to scale", color="mutedtext")
    symbols.label((5.0, 6.6), r"\frac{0.87\ \mathrm{g}}{1.00\ \mathrm{g}} = 0.87", pos="center", size="large")
    symbols.text((5.0, 4.2), r"The yield is 87 \%.")
    symbols.text((5.0, 2.8), r"made: CaCO$_3$(s)")
    symbols.text((5.0, 1.8), "on the filter")
