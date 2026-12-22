"""P1, Chapter 7, fig:per-where-is-zero. The 1s level of lithium in an atom and in the metal, with the two zeros. Not to scale."""

from _p1_07 import ACC, LEVELS, WARM, tint

from chb.figlib import WIDE, figure

assert round(LEVELS["Li"]["1s"][0], 1) == 64.4


@figure("p1-07-where-is-zero", size=(WIDE, 2.6), kind="energy-profile",
        alt="Left, a lithium atom: the arrow of 64.4 eV goes from the 1s level up to the free electron at rest. Right, the metal: the arrow of 54.7 eV goes from the 1s level only up to the Fermi level, the top of the filled "
            "band, and a gap is left from there to the free electron.")
def where_is_zero(c):
    c.segment((0, 4), (10.4, 4), width=0.8, dash="dashed", color="muted")
    c.text((10.5, 4), "free, at rest", pos="right")
    c.segment((0.6, 0), (3.2, 0), width=1.8)
    c.segment((0.6, 3.45), (3.2, 3.45), width=1.3)
    c.label((0.5, 0), r"1\mathrm{s}", pos="left")
    c.label((0.5, 3.45), r"2\mathrm{s}", pos="left")
    c.arrow((2.5, 0), (2.5, 4), color=WARM, width=1.8, both=True)
    c.text((2.65, 1.8), "64.4 eV", pos="right", color=WARM)
    c.text((1.9, -0.45), "single atom", pos="center")
    c.polygon([(6.0, 2.75), (9.2, 2.75), (9.2, 3.3), (6.0, 3.3)], fill=tint(ACC, 0.6), color=ACC, width=1.0)
    c.text((9.3, 3.3), "Fermi level", pos="right")
    c.segment((6.0, 0.35), (9.2, 0.35), width=1.8)
    c.label((5.9, 0.35), r"1\mathrm{s}", pos="left")
    c.arrow((8.2, 0.35), (8.2, 3.3), color=WARM, width=1.8, both=True)
    c.text((8.35, 1.8), "54.7 eV", pos="right", color=WARM)
    c.text((7.6, -0.45), "metal", pos="center")
    c.view(-0.3, 12.6, -0.8, 4.35)
