"""S14, Chapter 5, fig:une-map-of-six. Six computed colour maps with one scale, from data/S14/polarity-maps."""

from _s14_05 import page
from _s14_05m import molecule, scale, table
from chb.figlib import FULL, figure

COLOURS = "real"
SIX = [("h2", r"\mathrm{H_2}"), ("hcl", r"\mathrm{HCl}"), ("co2", r"\mathrm{CO_2}"),
       ("h2o", r"\mathrm{H_2O}"), ("nh3", r"\mathrm{NH_3}"), ("ccl4", r"\mathrm{CCl_4}")]
TEXT = "one scale of colour in volts"


@figure("s14-05-map-of-six", size=(FULL, 3.6), kind="drawing",
        alt="Six molecules as coloured clouds with one scale from minus 2 volts in blue over white to plus 2 volts in red. HCl is red at hydrogen and pale "
            "blue at the side of chlorine. Water is blue at oxygen and red at its two hydrogen atoms, and ammonia is blue at the top and red below. "
            "Carbon dioxide is pale blue at both ends and red in the middle. Hydrogen has two equal ends. Tetrachloromethane has pale patches of both colours all "
            "around, and no side has more of one colour.")
def maps(c):
    page(c, FULL, 3.6)
    k = 0.0056
    for i, (name, label) in enumerate(SIX):
        x, y = (2.2, 6.6, 11.3)[i % 3], (7.75, 3.95)[i // 3]
        v = table(name).values()
        assert min(v) > -2.2 and max(v) < 2.4
        molecule(c, name, (x, y), k)
        c.label((x, y - (1.4 if i < 3 else 1.9)), label, pos="center")
    scale(c, 3.6, 9.4, 0.8)
