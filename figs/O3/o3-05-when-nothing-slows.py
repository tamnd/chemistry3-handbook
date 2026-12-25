"""O3, Chapter 5, fig:hid-when-nothing-slows. Two readings of a salt that does nothing: no cation, or one that takes the solvent at its side."""

from _o3 import GREY, IN, OUT, STRUT, tint
from _o3_05 import cation, closed, leaver, page, spread

from chb.figlib import FULL, figure


@figure("o3-05-when-nothing-slows", size=(FULL, 2.25), kind="particles",
        alt="Two pictures of one flask with added chloride. On the left the bond opens and closes in one step with a solvent molecule, and no cation is there. On the right a cation has a solvent molecule at its side, and the chlorides are far away.")
def views(c):
    page(c, FULL, 2.25)
    for k, title in enumerate(("no free cation", "a cation that does not wait")):
        x0 = 0.2 + 6.65 * k
        c.rounded_rect(x0, 1.25, x0 + 6.4, 4.75, 0.12, color=GREY, width=0.8, fill=tint(IN, 0.95))
        c.text((x0 + 3.2, 5.1), STRUT + title)
        far = [(x0 + 0.75, 4.2), (x0 + 5.65, 4.15), (x0 + 5.6, 1.85), (x0 + 0.8, 1.8)]
        for x, y in far:
            leaver(c, x, y, r=0.34)
        mid = (x0 + 3.2, 3.0)
        block = [*[(x + d, y) for x, y in far for d in (-0.2, 0.2)], mid, (mid[0] - 0.7, 3.0), (mid[0] + 0.7, 3.0), (mid[0] - 1.35, 3.0), (mid[0] + 1.3, 3.0), (mid[0], 3.55), (mid[0], 2.45)]
        for x, y in spread(20, (x0 + 0.35, 1.5, x0 + 6.05, 4.5), 0.56, seed=21 + k, avoid=block):
            c.circle((x, y), 0.13, fill=tint(GREY, 0.75), color=GREY, width=0.7)
        if k == 0:
            closed(c, mid[0] + 0.45, 3.0, r=0.36)
            c.circle((mid[0] - 1.35, 3.0), 0.15, fill=tint(GREY, 0.4), color="ink", width=1.0)
            c.arrow((mid[0] - 1.15, 3.0), (mid[0] - 0.44, 3.0), color="ink", width=1.3)
            c.text((x0 + 3.2, 0.85), STRUT + "the solvent pushes the chloride out")
            c.text((x0 + 3.2, 0.42), STRUT + "in one step", color="mutedtext")
        else:
            cation(c, *mid, 0.42)
            c.circle((mid[0] - 0.62, 3.0), 0.15, fill=tint(GREY, 0.4), color="ink", width=1.0)
            c.path([(mid[0] + 1.95, 3.85), (mid[0] + 1.45, 3.65), (mid[0] + 0.75, 3.3)], color=OUT, width=1.0, dash="dashed", arrow="->")
            c.text((x0 + 3.2, 0.85), STRUT + "the solvent is there first,")
            c.text((x0 + 3.2, 0.42), STRUT + "and the chloride comes too late", color="mutedtext")
