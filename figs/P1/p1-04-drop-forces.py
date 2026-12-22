"""P1, Chapter 4, fig:nuc-drop-forces. The forces on a drop of oil in three states, each at a steady speed or at rest."""

from _p1_04 import METAL, NEG, plate

from chb.figlib import WIDE, figure, tint

DARK = "#374151"


@figure("p1-04-drop-forces", size=(WIDE, 1.95), kind="drawing",
        alt="Three drops between two plates. With the plates off the drop falls at a steady speed: the weight m g points "
            "down, and an equally long arrow of the air points up. With the plates on and a well chosen voltage the drop "
            "hangs: the weight points down and the equally long push Q E of the plates points up. With a larger push the "
            "drop rises at a steady speed: Q E up is as long as the weight and the arrow of the air together.")
def drop_forces(c):
    for i, name in enumerate(("plates off: it falls", "it hangs", "it rises")):
        x, w, a = 3.1 * i, 0.72, 0.5
        s = 0 if i == 0 else 1
        plate(c, x - 1.15, x + 1.15, 1.45, 0.16, s)
        plate(c, x - 1.15, x + 1.15, -1.61, 0.16, -s)
        c.circle((x, 0), 0.13, color="ink", width=0.7, fill=tint("#B7791F", 0.35))
        c.arrow((x, -0.13), (x, -0.13 - w), color=DARK, width=1.6)
        c.label((x, -0.13 - w / 2), r"m g_\mathrm{n}", pos="left", gap=3, color=DARK)
        if i == 0:
            c.arrow((x, 0.13), (x, 0.13 + w), color=METAL, width=1.6)
            c.text((x, 0.13 + w / 2), "air", pos="right", gap=3, color=METAL)
        else:
            c.arrow((x, 0.13), (x, 0.13 + w + (a if i == 2 else 0)), color=NEG, width=1.6)
            c.label((x, 0.13 + w / 2), r"Q\mathcal{E}", pos="right", gap=3, color=NEG)
        if i == 2:
            c.arrow((x + 0.13, 0), (x + 0.13, -a), color=METAL, width=1.6)
            c.text((x + 0.13, -a / 2 - 0.05), "air", pos="right", gap=3, color=METAL)
        if i != 1:
            d = -1 if i == 0 else 1
            c.arrow((x - 0.85, -0.35 * d), (x - 0.85, 0.35 * d), color="ink", width=0.8)
        c.text((x, 1.92), name, pos="center")
