"""O3, Chapter 11, fig:ipr-solvent-helps. A bond that opens by itself, and one that opens with a push from behind."""

from _o3_11 import GREY, POOR, RICH, STRUT, UNDER, frame, ion, page, tint, water
from chb.figlib import FULL, figure


@figure("o3-11-solvent-helps-from-behind", size=(FULL, 2.15), kind="drawing",
        alt="Two frames. On the left a carbon atom with three groups and a leaving group far away, with a large plus and a large minus. On the right a molecule of the solvent touches the carbon atom from the back. Now the solvent and the carbon atom share a smaller plus, and the leaving group has a smaller minus.")
def views(c):
    page(c, FULL, 2.15)
    frame(c, 0.2, 0.4, 6.5, 4.75, "the bond opens by itself")
    frame(c, 6.95, 0.4, 13.26, 4.75, "the solvent pushes from behind")
    for x, far, push in ((2.7, 2.1, False), (10.1, 1.75, True)):
        y = 2.75
        for dx, dy in ((-0.05, 1.15), (-0.35, -1.0), (0.3, -0.85)):
            c.segment((x, y), (x + dx, y + dy), color="ink", width=1.4, layer=UNDER)
            c.circle((x + dx, y + dy), 0.2, fill=tint(GREY, 0.7), color=GREY, width=0.8)
        c.segment((x, y), (x + far, y), color="ink", width=1.2, dash="dashed", layer=UNDER)
        ion(c, x, y, "C", 1, 0.38)
        ion(c, x + far, y, "X", -1, 0.42)
        big = "normalsize" if push else "large"
        c.text((x + 0.62, y + 0.55), r"$\delta+$", color=POOR, size=big)
        c.text((x + far, y + 0.78), r"$\delta-$", color=RICH, size=big)
        if push:
            c.segment((x - 1.55, y), (x, y), color="ink", width=1.2, dash="dashed", layer=UNDER)
            water(c, x - 1.6, y, 180, 0.32)
            c.text((x - 1.6, y + 0.85), r"$\delta+$", color=POOR)
    c.text((3.35, 0.95), STRUT + "much charge at both ends")
    c.text((10.1, 0.95), STRUT + "the plus is shared")
