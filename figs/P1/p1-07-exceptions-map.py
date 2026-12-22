"""P1, Chapter 7, fig:per-exceptions-map. The elements whose measured configuration is not the one of the rule. The configurations in
elements.yaml agree with the ground states of the NIST Atomic Spectra Database for the elements 1 to 108. NIST gives the energies of
104 to 108 in brackets: calculated or estimated, and not measured."""

from _p1_07 import WARM, block, fill, measured

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

SEEN, LAST = 103, 108                                               # the last element with a ground state in the list of NIST


@figure("p1-07-exceptions-map", size=(FULL, 3.2), kind="periodic-table",
        alt="The periodic table with 20 marked elements: chromium, copper, niobium, molybdenum, ruthenium, rhodium, palladium, silver, "
            "platinum, gold, lanthanum, cerium, gadolinium, actinium, thorium, protactinium, uranium, neptunium, curium and lawrencium. "
            "All stand in the d block and the f block. The elements 104 to 108 are pale blue, because their ground states are calculated. The elements from 109 on are grey.")
def exceptions(c):
    number = {s: el.element(s).number for s in el.SYMBOLS}
    off = [s for s, z in number.items() if z <= LAST and measured(s) != fill(z)]
    assert len(off) == 20 and {block(number[s]) for s in off} == {"d", "f"}
    ch.ptable(c, colours={s: "#E9C9A8" if s in off else "#C9CDD3" if z > LAST else "#E3ECF7" if z > SEEN else "#FFFFFF" for s, z in number.items()})
    for i, (colour, text) in enumerate((("#E9C9A8", "not as the rule says"), ("#E3ECF7", "calculated, and as the rule says"), ("#C9CDD3", "not in the list"))):
        y = -1.1 - 0.8 * i
        c.polygon([(3.2, y - 0.25), (3.7, y - 0.25), (3.7, y + 0.25), (3.2, y + 0.25)], fill=colour, color=WARM if i == 0 else "ink", width=0.9)
        c.text((3.85, y), text, pos="right")
