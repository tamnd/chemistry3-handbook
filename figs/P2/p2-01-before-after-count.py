"""P2, Chapter 1, fig:eqp-before-after-count. Four ions of each kind and what becomes of them, with the atoms sorted."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import particles as pt

ALT = ("Two boxes. Before: four hydrogen ions and four hydrogencarbonate ions. After: four molecules of carbon dioxide "
       "and four of water. Under each box the same sorted atoms: 4 carbon, 12 oxygen, 8 hydrogen.")

BEFORE = {"H+": 4, "HCO3-": 4}
AFTER = ch.react(BEFORE, {"H+": 1, "HCO3-": 1}, {"CO2": 1, "H2O": 1})
O = 0.78
SHAPES = {"HCO3-": [("C", 0, 0), ("O", 0, O), ("O", -0.866 * O, -0.5 * O), ("O", 0.866 * O, -0.5 * O),
                    ("H", 0.866 * O + 0.62, -0.5 * O + 0.24)]}


@figure("p2-01-before-after-count", size=(FULL, 3.3), alt=ALT, kind="particles")
def before_after_count(c):
    count = ch.conserved(BEFORE, AFTER)
    assert count == {"C": 4, "O": 12, "H": 8} and sum(count.values()) == 24
    r = 0.27
    for x, words, contents, seed in ((0, "before", BEFORE, 3), (7.2, "after", AFTER, 8)):
        v = ch.box(c, x, 0, x + 5.6, 3.7)
        ch.fill(c, v, contents, r=r, seed=seed, shapes=SHAPES, gap=0.2)
        assert v.atoms == count
        c.text((x + 2.8, 4.0), words)
        for row, e in enumerate(("C", "O", "H")):
            y = -0.6 - 0.62 * row
            for i in range(count[e]):
                el.atom(c, (x + 0.3 + 0.4 * i, y), e, r=0.19 if e != "H" else 0.15, show="mark")
            c.label((x + 5.95, y), f"{count[e]}\\;\\mathrm{{{e}}}", pos="left", gap=0)
    c.arrow((5.85, 1.85), (6.95, 1.85), width=1.2)
    assert pt.RADIUS["H"] < 0.5
