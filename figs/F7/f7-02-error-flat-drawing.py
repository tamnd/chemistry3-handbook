"""F7, Chapter 2, fig:knd-error-flat. Phosphorus pentafluoride as a flat cross with a fifth arm, and as a model along its main axis."""

import math

from _f7 import WRONG, axis, page
from _f7_01 import cross, hook
from _f7_02 import read

from chb.figlib import WIDE, figure, models


@figure("f7-02-error-flat-drawing", size=(WIDE, 2.4), kind="structure",
        alt="Left, with a red cross: the letters P and F as a flat cross, with a fifth F between two arms. Right, with a green hook: a model of phosphorus pentafluoride with three fluorine atoms around the middle and one at the top and at the bottom. A blue axis of order three stands upright.")
def flat(c):
    page(c, WIDE, 2.4)
    at, r = (2.6, 3.2), 1.35
    c.label(at, r"\mathrm{P}", pos="center", size="large")
    for a, d in ((0, r), (90, r), (180, r), (270, r), (45, 1.5)):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((at[0] + 0.3 * u[0], at[1] + 0.3 * u[1]), (at[0] + (d - 0.28) * u[0], at[1] + (d - 0.28) * u[1]), width=1.5)
        c.label((at[0] + d * u[0], at[1] + d * u[1]), r"\mathrm{F}", pos="center", size="large")
    cross(c, (1.15, 5.45))
    c.text((2.75, 5.45), "on paper: a cross?", color=WRONG, size="footnotesize")
    c.segment((5.4, 0.3), (5.4, 5.8), color="light", width=0.7)
    mol, xyz = read("phosphorus-pentafluoride")
    v = (28, 24, 0.85, (8.0, 2.95))
    models.molecule(c, mol, *v[:2], scale=v[2], at=v[3], xyz=xyz, more=axis(c, (0, 1, 0), 3, *v, half=2.2))
    hook(c, (6.35, 5.45))
    c.text((8.6, 5.45), "the model: order three", size="footnotesize")
    c.label((2.6, 0.5), r"\mathrm{C_{2v}}\;?", pos="center", color=WRONG)
    c.label((8.0, 0.4), r"\mathrm{D_{3h}}", pos="center")
