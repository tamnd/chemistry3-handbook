"""S13, Chapter 7, fig:roo-three-views-hydrogen-atom. Hydrogen in three views: the glow, the cloud, the signs."""

from _s13_07 import looks, ruler, speckle, spot

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

DOTS = looks(1500, 77)
GLOW = "#E11D48"


@figure("s13-07-three-views-hydrogen-atom", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Hydrogen in three views. What you see: a narrow glass tube that glows red between two metal ends. What the particles do: "
            "a round cloud of dots around a small red nucleus. What the symbols say: H, 1 plus and 1 minus, and 1 s with a small 1.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    for w, light in ((1.9, 0.9), (1.45, 0.78), (1.0, 0.6)):
        see.rounded_rect(5 - w / 2, 2.6, 5 + w / 2, 7.6, 0.45, color=None, fill=tint(GLOW, light))
    see.rounded_rect(4.55, 1.9, 5.45, 8.3, 0.3, color="ink", width=1.0)
    for y in (1.9, 8.3):
        see.segment((5, y), (5, y + (0.7 if y > 5 else -0.7)), color="ink", width=2.0)
    see.text((6.3, 6.7), "thin", pos="right", size="footnotesize")
    see.text((6.3, 6.0), "hydrogen", pos="right", size="footnotesize")
    s = 17.0
    speckle(do, ((5 + s * y, 5.3 + s * z) for _, y, z in DOTS if y * y + z * z < 0.072), size=0.8)
    spot(do, 5, 5.3, 0.16)
    ruler(do, 5, 0.95, s, 0.2)
    symbols.label((5, 7.2), r"\mathrm{H}", pos="center", size="Large")
    symbols.label((5, 5.6), r"1+\ \mathrm{and}\ 1-", pos="center")
    symbols.label((5, 3.5), r"1\mathrm{s}^1", pos="center", size="Large")
    symbols.text((5, 2.2), "read below", pos="center", size="footnotesize", color="mutedtext")
