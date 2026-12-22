"""P1, Chapter 11, fig:sha-angle-ladder. The measured angles of 20 molecules beside the two ideal values."""

import re

from chb.figlib import FULL, domains, figure, molecules

# (formula, record, the three atoms of the angle, the angle in degrees)
THREE = [("BF_3", "structures/boron-trifluoride.yaml", 120.0), ("SO_3", "structures/sulfur-trioxide.yaml", 120.0),
         ("C_2H_4", "structures/ethene.yaml", 117.6), ("H_2CO", "structures/formaldehyde.yaml", 116.1),
         ("SO_2", "structures/sulfur-dioxide.yaml", 119.5), ("O_3", "structures/ozone.yaml", 116.8),
         ("NO_2", "structures/nitrogen-dioxide.yaml", 134.1)]
FOUR = [("CH_4", "structures/methane.yaml", 109.5), ("SiH_4", "structures/silane.yaml", 109.5),
        ("CCl_4", "structures/tetrachloromethane.yaml", 109.5), ("CH_2Cl_2", "structures/dichloromethane.yaml", 112.2),
        ("CHCl_3", "structures/trichloromethane.yaml", 110.9), ("NH_3", "structures/ammonia.yaml", 106.7),
        ("NF_3", "structures/nitrogen-trifluoride.yaml", 102.4), ("PF_3", "structures/phosphorus-trifluoride.yaml", 97.7),
        ("PH_3", "structures/phosphane.yaml", 93.3), ("AsH_3", "structures/arsane.yaml", 92.1),
        ("H_2O", "structures/water.yaml", 104.5), ("H_2S", "structures/hydrogen-sulfide.yaml", 92.1),
        ("H_2Se", "structures/hydrogen-selenide.yaml", 90.9)]
PAIRS = {"SO_2": 1, "O_3": 1, "NO_2": 0.5, "NH_3": 1, "NF_3": 1, "PF_3": 1, "PH_3": 1, "AsH_3": 1, "H_2O": 2, "H_2S": 2, "H_2Se": 2}


def ends(record, value):
    """Some two neighbours of the central atom have this angle in the record, to a tenth of a degree."""
    mol = molecules.structure(record)
    n = len(domains.models.mo.solid(mol)[0].atoms)
    found = []
    for j in range(1, n + 1):
        near = domains.models.mo.solid(mol)[0].neighbours(j)
        found += [domains.angle(mol, a, j, b) for a in near for b in near if a < b]
    return any(abs(round(x, 1) - value) < 0.051 for x in found)


for _formula, _record, _value in THREE + FOUR:
    assert ends(_record, _value), (_formula, _value)
assert len(THREE + FOUR) == 20


@figure("p1-11-angle-ladder", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A dot plot of the measured angles of 20 molecules, from 90 to 135 degrees, with lines at 109.5 and 120 "
            "degrees. Molecules without a lone pair lie on or close to their line. Those with lone pairs lie on the left "
            "of it, phosphane, arsane, hydrogen sulfide and hydrogen selenide far on the left, near 90. Nitrogen dioxide "
            "lies on the right of 120.")
def angle_ladder(c):
    rows = THREE + FOUR
    c.path([(86, 0), (138, 0)], color="ink", width=0.8, arrow="->")
    c.label((138, 0), r"\theta\ (^\circ)", pos="right", gap=3)
    for x in range(90, 131, 10):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", tick=True)
    for x, lo, hi, words in ((120, 13.4, 21.2, "120°"), (109.47, 0, 13.2, "109.5°")):
        c.segment((x, lo), (x, hi), color="muted", width=0.9, dash="dashed")
        c.text((x, hi), words, pos="above" if x == 120 else "above left", color="mutedtext", gap=1)
    for k, (formula, _, value) in enumerate(rows):
        y = len(rows) - k + (0.4 if k < len(THREE) else 0)
        ideal = 120 if k < len(THREE) else 109.47
        if abs(value - ideal) > 0.3:
            c.segment((ideal, y), (value, y), color="accent", width=0.8)
        pairs = PAIRS.get(formula, 0)
        c.point((value, y), r=2.4, hollow=pairs == 0, color="accent" if pairs else "ink")
        words = r"\mathrm{" + re.sub(r"_(\d)", r"_\1", formula) + "}"
        c.label((value, y), words, pos="left" if value < ideal - 0.3 else "right", gap=4)
