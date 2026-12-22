"""P2, Chapter 3, fig:hea-price-per-pair. The molecules of a methane flame with the price of one electron pair in each.
The moving figure is interactive/methane-3d."""

from _p2_03 import HEAT_IN, HEAT_OUT
from _p2_03_atoms import PAIR

from chb.figlib import FULL, figure, models, molecules, tint

UNIT = 190.0             # kJ/mol for one centimetre of a bar
ROW = [("structures/methane.yaml", "CH4", r"\mathrm{CH_4}", "4 pairs", 25, 12, 1.4), ("structures/oxygen.yaml", "O2", r"\mathrm{O_2}", "2 pairs", 0, 0, 4.9),
       ("structures/carbon-dioxide.yaml", "CO2", r"\mathrm{CO_2}", "4 pairs", 0, 0, 8.7), ("structures/water.yaml", "H2O", r"\mathrm{H_2O}", "2 pairs", 0, 0, 12.1)]


@figure("p2-03-methane-3d", size=(FULL, 3.1), kind="molecule-3d",
        alt="Four molecules as balls and sticks, and under each a bar for the price of one shared electron pair in kilojoules "
            "for each mole. Methane has 4 pairs at 415.8. Oxygen has 2 pairs at 249.2, the lowest bar by far. Carbon dioxide "
            "has 4 pairs at 402.1. Water has 2 pairs at 463.5.")
def methane_3d(c):
    for path, key, words, pairs, turn, tilt, x in ROW:
        old = key in ("CH4", "O2")
        colour, top = HEAT_IN if old else HEAT_OUT, PAIR[key] / UNIT
        models.molecule(c, molecules.structure(path), turn=turn, tilt=tilt, scale=0.95, at=(x, 4.7))
        c.polygon([(x - 0.55, 0), (x + 0.55, 0), (x + 0.55, top), (x - 0.55, top)], fill=tint(colour, 0.6), color=colour, width=0.8)
        c.label((x, top), f"{PAIR[key]:.1f}", pos="above", gap=2)
        c.label((x, -0.1), words, pos="below")
        c.text((x, -0.75), pairs, pos="below", size="footnotesize")
    c.segment((-0.1, 0), (13.2, 0), width=0.8)
    c.helper((6.85, -1.0), (6.85, 5.9))
    c.text((3.1, 6.1), "before the flame", pos="center")
    c.text((10.4, 6.1), "after the flame", pos="center")
