"""S13, Chapter 3, fig:zed-hydrogen-family. The three isotopes of hydrogen."""

from _s13 import nucleus, page, shells

from chb.figlib import FULL, figure


@figure("s13-03-hydrogen-family", size=(FULL, 2.0), kind="particles",
        alt=("Three atoms with one electron each. Hydrogen-1 has one proton in the nucleus. Hydrogen-2, deuterium, has one proton "
             "and one neutron. Hydrogen-3, tritium, has one proton and two neutrons. The first two are stable, and the third one "
             "decays."))
def family(c):
    page(c, FULL, 2.0)
    for x, n, name, fate in ((2.3, 0, "hydrogen-1", "stable"), (6.73, 1, "hydrogen-2, deuterium", "stable"), (11.16, 2, "hydrogen-3, tritium", "decays")):
        shells(c, x, 3.2, (1,), first=1.2, r=0.14, start=35)
        nucleus(c, x, 3.2, 1, n, 0.26)
        c.text((x, 1.45), name, pos="center")
        c.label((x, 0.85), rf"{{}}^{{{n + 1}}}\mathrm{{H}}", pos="center")
        c.text((x, 0.3), fate, pos="center", size="footnotesize", color="mutedtext")
