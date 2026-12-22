"""F4, Chapter 7, fig:arr-hook-and-full. A full head moves two electrons, half a head moves one."""

from _f4_arrows import INK, bent
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 1.75


@figure("f4-07-hook-and-full", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a large curved arrow with a full head and two dots at its tail. Below it the bond of A and B breaks with one full "
            "arrow into A plus and B minus with a pair of dots. Right: a large curved arrow with half a head and one dot at its "
            "tail. Below it the bond breaks with two half arrows into A and B with one dot each.")
def hook_and_full(c):
    page(c, FULL, H)
    c.segment((6.75, 0.25), (6.75, 4.2), color="light", width=0.8)
    for x, half in ((0.4, False), (7.15, True)):
        bent(c, (x + 0.35, 3.1), (x + 2.35, 3.1), 0.55, INK, half, 1.8)
        for s in ((0,) if half else (0.11, -0.11)):
            c.point((x + 0.35 + s, 2.9), color=INK, r=2.0)
        c.text((x + 2.9, 3.65), "half a head" if half else "a full head", pos="right", gap=0)
        c.text((x + 2.9, 3.13), "moves one electron" if half else "moves two electrons", pos="right", gap=0, color="accent")
        y, a, b = 1.05, x + 0.3, x + 1.6
        molecules._letters(c, (a, y), "A", color="ink")
        molecules._letters(c, (b, y), "B", color="ink")
        c.segment((a + 0.2, y), (b - 0.2, y), width=0.8)
        m = (a + b) / 2
        if half:
            bent(c, (m - 0.08, y + 0.08), (a + 0.05, y + 0.27), -0.3, INK, True)
            bent(c, (m + 0.08, y - 0.08), (b - 0.05, y - 0.27), -0.3, INK, True)
        else:
            bent(c, (m, y + 0.08), (b - 0.05, y + 0.27), 0.3, INK)
        c.path([(x + 2.2, y), (x + 3.05, y)], width=0.8, arrow="->")
        p, q = x + 3.6, x + 5.0
        molecules._letters(c, (p, y), "A", color="ink")
        molecules._letters(c, (q, y), "B", color="ink")
        if half:
            c.point((p + 0.26, y), color=INK, r=1.3)
            c.point((q - 0.26, y), color=INK, r=1.3)
        else:
            c.label((p + 0.25, y + 0.17), "+", pos="center")
            c.label((q + 0.25, y + 0.17), "-", pos="center")
            for s in (0.075, -0.075):
                c.point((q - 0.28, y + s), color=INK, r=1.3)
        c.text(((p + q) / 2, y), "and", pos="center", color="muted")
