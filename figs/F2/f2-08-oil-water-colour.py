"""F2, Chapter 8, fig:dis-oil-water-colour. A drop of food colour falls through oil and opens in the water."""

from _f2_08 import DYE, WATER, note, tint
from _f2_08_funnel import OIL, beaker

from chb.figlib import FULL, figure
from chb.figlib import chem as ch  # noqa: F401

COLOURS = "real"


@figure("f2-08-oil-water-colour", size=(FULL, 2.0), panels=4, share=False, kind="apparatus",
        alt="Four glasses with oil on water. In the first a round blue drop hangs in the oil. In the second it lies on the border between the oil and the water. In the third it has opened, and blue threads "
            "sink into the water. In the fourth all of the water is blue, and the oil has its own colour.")
def glasses(*cs):
    names = ("it falls", "it waits", "it opens", "it stays")
    for k, (c, name) in enumerate(zip(cs, names, strict=True)):
        c.view(-3.8, 3.8, -0.4, 7.6)
        c.caption = name
        c.path([(-3, 0), (3, 0), (3, 3.1), (-3, 3.1)], closed=True, color=None, fill=tint(DYE, 0.42) if k == 3 else tint(WATER, 0.84))
        c.path([(-3, 3.1), (3, 3.1), (3, 6.0), (-3, 6.0)], closed=True, color=None, fill=OIL)
        if k == 2:
            for x, d, s in ((-0.5, 0.5, -0.5), (0.0, 0.2, 0.3), (0.4, 1.2, 0.5)):
                c.path([(x, 3.0), (x + s, 2.2), (x + 0.4 * s, 1.4), (x + 1.4 * s, d)], smooth=True, color=DYE, width=2.6)
                c.circle((x + 1.4 * s, d), 0.2, fill=DYE, color=DYE)
        beaker(c, 0, 0, w=6.0, h=7.0)
        c.segment((-3, 3.1), (3, 3.1), color="muted", width=0.8)
        c.segment((-3, 6.0), (3, 6.0), color="muted", width=0.8)
        if k < 2:
            c.circle((0.2, 4.7 if k == 0 else 3.42), 0.32, fill=DYE, color=DYE)
        if k == 0:
            c.arrow((1.1, 5.2), (1.1, 4.1), color="muted")
    note(cs[0], (-1.9, 1.4), "water", (-1.9, 1.4), pos="right")
    note(cs[0], (-2.7, 5.4), "oil", (-2.7, 5.4), pos="right")
