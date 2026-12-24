"""O2, Chapter 6, fig:alp-problem-judge. Three drawings of the first step of ethanal with hydroxide. Two of them are wrong on purpose."""

import numpy as np
from _o2 import page
from _o2_01 import S3, fewer, frame, ink, say, tag
from _o2_06 import panel

from chb import mechanism
from chb.figlib import FULL, figure, molecules

H, B = 2.75, 0.68
GOOD = molecules.mechanism("mechanisms/hydroxide-and-ethanal-proton.yaml")
WRONG_H = mechanism.mechanism({
    "id": "wrong-hydrogen", "name": "a wrong drawing: the H atom of CHO", "states": [
        {"smiles": "[H:1][O-:2].[H:3][C:5]([CH3:4])=[O:6]", "xy": {1: [2.75, 0.75], 2: [2.0, 0.35], 3: [0.866, -0.5], 5: [0, 0], 4: [-0.866, -0.5], 6: [0, 1]},
         "arrows": [{"from": 2, "to": "2-3"}, {"from": "3-5", "to": 5}], "then": "<=>"},
        {"smiles": "[CH3:4][C-:5]=[O:6].[H:1][O:2][H:3]", "xy": {4: [-0.866, -0.5], 5: [0, 0], 6: [0, 1], 3: [1.7, -0.3], 2: [2.4, 0.1], 1: [3.1, -0.3]}}]})


@figure("o2-06-error-proton-from-the-wrong-carbon", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three fields with ethanal and a hydroxide ion above and the ion that is left below. A: hydroxide takes the H atom of the CHO group, and the ion has a lone pair and a minus on the carbon atom of C=O. "
            "B: hydroxide takes an H atom of the CH3 group, three curved arrows, and the ion has C=C and O minus. C: the same first two arrows, no arrow from C=O to oxygen, and the ion has C=C and C=O at one carbon atom and a minus.")
def judge(c):
    page(c, FULL, H)
    for k, letter in enumerate("ABC"):
        x = 0.05 + 4.49 * k
        panel(c, x, 0.1, x + 4.38, 6.9)
        tag(c, letter, x + 0.35, 6.5)
        c.path([(x + 2.2, 3.3), (x + 2.2, 2.6)], color="mutedtext", width=1.0, arrow="->")
        m = WRONG_H if k == 0 else GOOD if k == 1 else fewer(GOOD, 1, keep=(0, 1))
        frame(c, m, 1, x + 0.5, 4.55, pin=5, bond=0.86)
        if k < 2:
            pair(c, k, x + 2.2, 1.25)
        else:
            five(c, x + 2.2, 1.25)


def pair(c, k, x, y):
    """The ion of the drawing A or B."""
    ion = mechanism.mechanism({"id": "ion", "name": "ion", "states": [
        {"smiles": "[CH3:4][C-:5]=[O:6]" if k == 0 else "[CH2:4]=[CH:5][O-:6]", "xy": {4: [-0.866, -0.5], 5: [0, 0], 6: [0, 1]}}]})
    frame(c, ion, 1, x - 0.6, y, pin=5, bond=0.86)


def five(c, x, y, b=0.86):
    """The drawing that a student made: C=C and C=O at one carbon atom, which has an H atom too."""
    q, p, o = np.array([x, y]), np.array([x - S3 * b, y - b / 2]), np.array([x, y + b])
    n = 0.05 * np.array([-0.5, S3])
    for s in (-1, 1):
        c.segment(p + s * n, q + s * n, color="ink", width=0.9)
        c.segment((x + 0.05 * s, y), (x + 0.05 * s, y + b - 0.2), color="ink", width=0.9)
    c.segment(q, q + 0.76 * b * np.array([S3, -0.5]), color="ink", width=0.9)
    c.label(q + b * np.array([S3, -0.5]), r"\mathrm{H}", pos="center")
    c.label(o, r"\mathrm{O}", pos="center", color=ink("O"))
    say(c, x + 0.27, y + b + 0.2, r"\(-\)", ink("O"))
