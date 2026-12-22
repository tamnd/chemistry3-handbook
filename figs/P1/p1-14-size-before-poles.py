"""P1, Chapter 14, fig:sti-size-before-poles. Hydrogen chloride against chlorine: electrons, dipole moment, boiling point."""

from _p1_14 import HOT, PULL, kelvin

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
TB = (kelvin("hydrogen chloride"), kelvin("chlorine"))
assert [round(t) for t in TB] == [188, 239]
#          what              values      largest  words
COLUMNS = (("electrons", (18, 34), 34, ("18", "34"), "muted"),
           ("dipole moment", (1.08, 0), 1.08, ("1.08 D", "0"), HOT),
           ("boiling point", TB, TB[1], ("188 K", "239 K"), PULL))


@figure("p1-14-size-before-poles", size=(FULL, 1.75), kind="graph",
        alt="Two rows with bars. Hydrogen chloride has 18 electrons, a dipole moment of 1.08 debye, and boils at 188 kelvin. "
            "Chlorine has 34 electrons, no dipole moment, and boils at 239 kelvin.")
def size_before_poles(c):
    for y, name, formula in ((1.9, "HCl", r"\mathrm{HCl}"), (0.0, "Cl2", r"\mathrm{Cl_2}")):
        ch.molecule(c, (0.6, y), name, r=0.55, turn=0, show="none")
        c.label((2.2, y), formula, pos="right")
    for k, (what, values, most, words, colour) in enumerate(COLUMNS):
        x = 4.4 + 5.0 * k
        c.text((x, 3.15), what, pos="right", gap=0)
        for y, v, w in zip((1.9, 0.0), values, words, strict=True):
            if v:
                c.polygon([(x, y - 0.32), (x + 2.9 * v / most, y - 0.32), (x + 2.9 * v / most, y + 0.32), (x, y + 0.32)], fill=colour, color=None)
            c.text((x + 2.9 * v / most, y), w, pos="right", gap=4)
        c.segment((x, -0.7), (x, 2.6), width=0.7)
    c.view(-0.6, 19.2, -0.9, 3.5)
