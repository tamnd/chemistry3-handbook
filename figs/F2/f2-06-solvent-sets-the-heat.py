"""F2, Chapter 6, fig:bat-solvent-sets-the-heat. Six solvents on a scale of temperature: the flash point and the boiling point, from the table of the section (PubChem)."""

from _f2_06 import COLD, HOT, tint

from chb.figlib import FULL, figure

DATA = [("acetone", -18, 56), ("hexane", -22, 69), ("ethyl acetate", -4, 77), ("ethanol", 12, 78), ("water", None, 100), ("acetic acid", 39, 118)]


@figure("f2-06-solvent-sets-the-heat", size=(FULL, 2.7), kind="graph",
        alt="Six rows on a scale from \u221240 to 140 °C. Filled marks are boiling points: acetone 56, hexane 69, ethyl acetate 77, ethanol 78, water 100, acetic acid 118 °C. Open rings are flash "
            "points, and each of them is far to the left of the boiling point in its row. Water has no ring.")
def solvents(c):
    c.view(0, 18, 0, 9.0)

    def x(t):
        return 3.6 + (t + 40) / 180 * 13.8
    c.path([(x(15), 1.3), (x(25), 1.3), (x(25), 8.2), (x(15), 8.2)], closed=True, color=None, fill=tint(COLD, 0.85))
    c.text((x(20), 8.5), "room", gap=0, size="small", color=COLD)
    c.segment((x(-40), 1.3), (x(140), 1.3), width=1.0)
    for t in range(-40, 141, 20):
        c.segment((x(t), 1.3), (x(t), 1.15), width=0.8)
        c.text((x(t), 0.75), str(t).replace("-", "\u2212"), gap=0, size="small")
    c.text((x(50), 0.12), "°C", gap=0, size="small")
    for i, (name, fp, bp) in enumerate(DATA):
        y = 7.5 - 1.1 * i
        c.text((3.3, y), name, pos="left", gap=0, size="small")
        if fp is not None:
            c.segment((x(fp), y), (x(bp), y), width=0.6, color="muted", dash="dashed")
            c.circle((x(fp), y), 0.2, fill="white", width=1.2)
        c.circle((x(bp), y), 0.22, fill=HOT, color=None)
        c.text((x(bp) + 0.45, y), str(bp), pos="right", gap=0, size="small", color=HOT)
