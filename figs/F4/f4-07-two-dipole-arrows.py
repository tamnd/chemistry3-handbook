"""F4, Chapter 7, fig:arr-two-dipoles. Hydrogen chloride with the dipole arrow of this series and with the one that has a cross."""

from _f4_arrows import INK, crossed
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, molecules, tint

H = 1.75
PM = 1.45 / 127.5                         # cm for 1 pm: the distance of the nuclei is 127.5 pm (nelson1967)


@figure("f4-07-two-dipole-arrows", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Hydrogen chloride twice, H on the left and Cl on the right, with a cloud that is large at chlorine. Left, today: the "
            "arrow points from chlorine, delta minus, to hydrogen, delta plus. Right, the other habit: the arrow has a cross at "
            "hydrogen and its tip at chlorine. Both are marked 1.08 debye.")
def two_dipole_arrows(c):
    page(c, FULL, H)
    c.segment((6.73, 0.2), (6.73, 4.25), color="light", width=0.8)
    for x0, old in ((2.0, False), (8.75, True)):
        y = 2.3
        h, cl = (x0, y), (x0 + 127.5 * PM, y)
        c.circle(h, 0.52, color=None, fill=tint(INK, 0.86))
        c.circle(cl, 0.92, color=None, fill=tint(INK, 0.86))
        c.segment((h[0] + 0.2, y), (cl[0] - 0.27, y), width=0.8)
        molecules._letters(c, h, "H")
        molecules._letters(c, cl, "Cl")
        c.label((h[0] - 0.75, y + 0.5), r"\delta^+", pos="center")
        c.label((cl[0] + 1.15, y + 0.5), r"\delta^-", pos="center")
        a, b = (h[0] - 0.1, 1.0), (cl[0] + 0.1, 1.0)
        if old:
            crossed(c, a, b, INK, 1.6)
        else:
            c.path([b, a], color=INK, width=1.6, arrow="->")
        c.text((cl[0] + 0.45, 1.0), "1.08 D", pos="right", gap=0, color=INK)
        c.text((x0 + 0.72, 3.85), STRUT + ("with a cross: to the minus end" if old else "this series: to the plus end"), pos="center")
        c.text((x0 + 0.72, 0.4), STRUT + ("the cross stands at the plus end" if old else "no cross"), pos="center", color="muted")
