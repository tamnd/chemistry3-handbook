"""P5, Chapter 11, fig:pes-deep-elements. What the innermost electrons of six elements cost."""

from _p5 import LOST, STRUT, page, says
from _p5_11 import Axis, bars

from chb.figlib import FULL, figure

DEEP = (("B", 188.0, True), ("C", 284.2, True), ("N", 409.9, False), ("O", 543.1, False), ("F", 696.7, False), ("Ne", 870.2, False))     # Williams, 2000


@figure("p5-11-deep-electrons-of-elements", size=(FULL, 2.0), kind="spectrum",
        alt="Six lines on an axis from 0 to 1000 electronvolts: boron 188.0, carbon 284.2, nitrogen 409.9, oxygen 543.1, fluorine 696.7 and neon 870.2. "
            "The lines of boron and carbon are dashed, because they belong to solids.")
def deep(c):
    page(c, FULL, 2.0)
    ax = Axis(c, 0.6, 12.7, 1.25, 0, 1000, range(0, 1001, 200), 0, "price of the innermost electrons in eV")
    for name, e, solid in DEEP:
        if solid:
            c.segment((ax(e), 1.25), (ax(e), 3.0), color=LOST, width=2.0, dash="dashed")
        else:
            bars(c, ax, [(e, 1)], 1.75, width=2.4)
        c.text((ax(e), 3.0), f"{e:.1f}", pos="above", size="small", color=LOST)
        c.text((ax(e), 3.75), STRUT + name)
    c.text((ax(236), 4.45), STRUT + "solids", color="mutedtext")
    c.text((ax(640), 4.45), STRUT + "gases", color="mutedtext")
    says(c, 13.35, 4.8, "measured")
