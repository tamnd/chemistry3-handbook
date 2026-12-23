"""E1, Chapter 5, fig:tea-caffeine. The formulas of caffeine and theobromine; the difference is one methyl group."""

import dataclasses

from _e1_05 import page, say

from chb.figlib import FULL, figure, molecules

CAFFEINE, THEO = (molecules.structure(f) for f in ("structures/caffeine.yaml", "structures/theobromine.yaml"))
TWIN = (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14)             # the atom of caffeine in the place of each atom of theobromine
THEO = dataclasses.replace(THEO, xy=[CAFFEINE.xy[k - 1] for k in TWIN])
assert CAFFEINE.formula == "C8H10N4O2" and THEO.formula == "C7H8N4O2"


@figure("e1-05-caffeine-and-theobromine", size=(FULL, 2.35), kind="structure",
        alt="The skeletal formulas of caffeine, C8H10N4O2, and of theobromine, C7H8N4O2. Both have the same double ring with two oxygen atoms. Caffeine has a third methyl group, "
            "which is marked, and theobromine has a hydrogen atom in its place.")
def pair(c):
    page(c, FULL, 2.35)
    for mol, x, name, formula, lit in ((CAFFEINE, 3.4, "caffeine", r"\mathrm{C_8H_{10}N_4O_2}", (10,)), (THEO, 10.0, "theobromine", r"\mathrm{C_7H_8N_4O_2}", (9,))):
        xs, ys = zip(*mol.xy, strict=True)
        b = 0.8
        molecules.skeletal(c, mol, at=(x + b * (mol.xy[0][0] - 0.5 * (min(xs) + max(xs))), 3.7 + b * (mol.xy[0][1] - 0.5 * (min(ys) + max(ys)))), bond=b, highlight=lit, letters=(10,) if mol is CAFFEINE else ())
        say(c, x, 1.2, name)
        c.label((x, 0.7), formula, pos="center")
