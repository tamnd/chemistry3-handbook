"""P1, Chapter 12, fig:mag-h2-diagram. The levels of two hydrogen atoms and of the molecule H2."""

from _p1_12 import DOWN, UP, level

from chb.figlib import FULL, figure

ATOM, MOLECULE = -13.598, -15.426          # eV: what frees one electron from H and from H2, with the sign of a level


@figure("p1-12-h2-diagram", size=(FULL, 2.6), kind="energy-profile",
        alt="A level diagram. Left and right stands the 1s level of a hydrogen atom at minus 13.60 eV with one electron. In "
            "the middle the level sigma at minus 15.43 eV holds two electrons with opposite arrows. The level sigma star "
            "is empty and lies above the atoms, farther up than sigma lies down.")
def h2_diagram(c):
    c.fixed = 1.0
    k = 1.0                                   # cm for one eV
    lo = k * (MOLECULE - ATOM)
    hi = 2.4
    c.arrow((-4.6, -2.3), (-4.6, 2.9), color="ink", width=0.9)
    c.text((-4.6, 2.9), "energy", pos="above", gap=2)
    for s in (-1, 1):
        for q in (lo, hi):
            c.segment((s * 1.75, 0), (s * 0.6, q), color="muted", width=0.7, dash="dashed")
        level(c, s * 2.35, 0, 0.6, arrows="u" if s < 0 else "d", size=0.62)
        c.label((s * 2.35, -0.35), r"1\mathrm{s}\ \text{of}\ \mathrm{H}", pos="below", gap=1)
    level(c, 0, lo, 0.6, DOWN, "ud", 0.62)
    level(c, 0, hi, 0.6, UP)
    c.label((0.6, hi), r"\sigma^*\ \text{antibonding, empty}", pos="right", gap=4, color=UP)
    c.label((0.6, lo), r"\sigma\ \text{bonding}", pos="right", gap=4, color=DOWN)
    c.label((-4.6, 0), "-13.60\\ \\mathrm{eV}", pos="left", gap=3, size="footnotesize")
    c.label((-4.6, lo), "-15.43\\ \\mathrm{eV}", pos="left", gap=3, size="footnotesize")
    for y in (0, lo):
        c.tick((-4.6, y), direction=(1, 0))
        c.segment((-4.5, y), (-2.95 if y == 0 else -0.6, y), color="muted", width=0.4, dash="dotted")
    for s, n in ((-2.35, "atom"), (0, "molecule"), (2.35, "atom")):
        c.text((s, 2.95), n, pos="above", gap=2)
