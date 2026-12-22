"""P1, Chapter 2, fig:mol-electrons-to-hydrogen. What two electrons do at the negative pencil."""

from _p1_02 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BEFORE, AFTER = {"H2O": 2}, {"H2": 1, "OH-": 2}
(ATOMS, CHARGE), (ATOMS2, CHARGE2) = ch.total(BEFORE), ch.total(AFTER)
assert ATOMS == ATOMS2 and CHARGE - 2 == CHARGE2          # the two electrons bring the charge


@figure("p1-02-electrons-to-hydrogen", size=(FULL, 1.75), kind="particles",
        alt="Two panels with the grey face of the pencil on the left of each. Before: two electrons in the graphite and "
            "two molecules of water in front of it. After: the electrons are gone, and there are one molecule of "
            "hydrogen and two hydroxide ions, each with one negative charge.")
def electrons_to_hydrogen(c):
    for k, (x, words) in enumerate(((0.0, "before"), (13.0, "after"))):
        c.polygon([(x, 0), (x + 1.9, 0), (x + 1.9, 5), (x, 5)], fill=tint("ink", 0.55), width=0.8)
        c.polygon([(x + 1.9, 0), (x + 10, 0), (x + 10, 5), (x + 1.9, 5)], fill=tint("accent", 0.9), width=0.8)
        c.text((x + 5, 5.0), words, pos="above")
        c.text((x + 0.95, 0.0), "graphite", pos="below")
    for y in (1.2, 3.8):
        c.circle((0.95, y), 0.42, width=0.9, fill="white", color=MARK)
        c.label((0.95, y), "\\mathrm{e}^-", pos="center", color=MARK, gap=0)
        c.arrow((1.5, y), (2.9, y), color=MARK, width=1.3)
        ch.molecule(c, (4.6, y), "H2O", r=0.55, turn=-90)
        c.label((6.1, y), "\\mathrm{H_2O}", pos="right")
    c.arrow((10.5, 2.5), (12.5, 2.5), width=1.4)
    ch.molecule(c, (15.9, 2.5), "H2", r=0.55, turn=90)
    c.label((16.5, 2.5), "\\mathrm{H_2}", pos="right")
    for y in (1.2, 3.8):
        ch.molecule(c, (19.6, y), "OH-", r=0.55)
        c.label((20.7, y), "\\mathrm{OH^-}", pos="right")
