"""F3, Chapter 12, fig:awt-interval-elements. The elements whose standard atomic weight is an interval, from elements.yaml."""

from _f3_12 import LIGHT, MEAN, WEIGHT

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import style
from chb.figlib.ptable import ptable

SPAN = [s for s, w in WEIGHT.items() if "interval" in w]
ONE = [s for s, w in WEIGHT.items() if "interval" not in w]
assert SPAN == ["H", "Li", "B", "C", "N", "O", "Mg", "Si", "S", "Cl", "Ar", "Br", "Tl", "Pb"] and len(ONE) == 70


@figure("f3-12-interval-elements", size=(FULL, 2.6), kind="periodic-table",
        alt="The periodic table. Fourteen elements are violet, and their atomic weight is an interval: hydrogen, lithium, boron, "
            "carbon, nitrogen, oxygen, magnesium, silicon, sulfur, chlorine, argon, bromine, thallium and lead. Seventy "
            "elements are pale blue, with one number. The others are white.")
def interval_elements(c):
    ptable(c, colours={s: MEAN if s in SPAN else "#" + style.tint(LIGHT[1:], 0.78) for s in el.SYMBOLS if s in WEIGHT})
    for y, words, colour in ((-0.6, "an interval (14 elements)", MEAN), (-1.4, "one number (70 elements)", LIGHT)):
        c.text((3.2, y), words, pos="right", gap=0, color=colour)
    c.text((3.2, -2.2), "white: no standard atomic weight", pos="right", gap=0)
