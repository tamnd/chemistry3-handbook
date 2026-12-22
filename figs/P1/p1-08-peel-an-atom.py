"""P1, Chapter 8, fig:pul-peel-an-atom. Magnesium loses its electrons one by one: the still picture."""

from _p1_08 import CLOUD, LEFT, PUSH, cloud, nucleus
from _p1_08_price import LADDER

from chb.figlib import FULL, figure, tint

MG = LADDER["Mg"]


@figure("p1-08-peel-an-atom", size=(FULL, 2.6), kind="story",
        alt="Magnesium in four steps. The atom has shells of 2, 8 and 2 electrons. The first electron costs 7.6 electronvolts "
            "and the second 15.0. Now the outer shell is empty, and the third electron must come from the shell of eight. It "
            "costs 80.1 electronvolts. Bars below show the three prices.")
def peel(c):
    assert [round(e, 1) for e in MG[:3]] == [7.6, 15.0, 80.1]
    radii = (0.55, 0.95, 1.4)
    for i, (shells, name) in enumerate((((2, 8, 2), r"\mathrm{Mg}"), ((2, 8, 1), r"\mathrm{Mg}^{+}"), ((2, 8), r"\mathrm{Mg}^{2+}"),
                                        ((2, 7), r"\mathrm{Mg}^{3+}"))):
        x = 4.0 * i
        for r, k in reversed(tuple(zip(radii, shells, strict=False))):
            cloud(c, x, 0, r, {0.55: 0.45, 0.95: 0.65, 1.4: 0.82}[r])
        for r, k in zip(radii, shells, strict=False):
            c.label((x, -r + 0.17), str(k), pos="center", size="footnotesize", tick=True)
        nucleus(c, x, 0, 12, 0.3)
        c.label((x, 1.75), name, pos="center")
        if i < 3:
            c.arrow((x + 1.55, 0), (x + 2.45, 0), width=1.2)
            h = MG[i] / 55
            colour = PUSH if i == 2 else LEFT
            c.polygon([(x + 1.75, -3.6), (x + 2.25, -3.6), (x + 2.25, -3.6 + h), (x + 1.75, -3.6 + h)], fill=tint(colour, 0.35),
                      color=colour, width=0.7)
            c.label((x + 2.35, max(-3.6 + h / 2, -3.3)), f"{MG[i]:.1f}\\ \\mathrm{{eV}}", pos="right", color=colour)
    c.segment((0.6, -3.6), (12.6, -3.6), width=0.7)
    c.text((0.5, -3.2), "price", pos="left")
    c.circle((12.0, 0.0), 0.001, color=CLOUD, width=0)
