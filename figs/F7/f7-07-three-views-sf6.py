"""F7, Chapter 7, fig:apt-three-views. Sulfur hexafluoride as a gas in a bottle, as a molecule and as a list of numbers."""

import numpy as np
from _f7_07 import DARK, SHADE, SLIP, M, fall, page, row, square

from chb.figlib import FULL, figure, models, molecules


@figure("f7-07-three-views-sf6", size=(FULL, 2.5), kind="molecule-3d",
        alt="Three views. A grey steel bottle with a valve and the formula SF6. The molecule, a yellow sulfur atom with six fluorine atoms on three axes. A sheet with the ten numbers and with the parts A1g, Eg, T2g, twice T1u, and T2u.")
def views(c):
    page(c, FULL, 2.5)
    t = np.linspace(0, np.pi, 20)
    body = [(1.1, 0.95), (3.1, 0.95), *[(2.1 + np.cos(a), 3.9 + 0.75 * np.sin(a)) for a in t]]
    c.path(body, closed=True, color=DARK, fill="#CBD5E1", width=1.3)
    c.path([(2.75, 1.1), (2.95, 1.1), (2.95, 3.9), (2.75, 4.1)], closed=True, color=None, fill="#E8EDF3")
    square(c, (1.0, 0.8), (3.2, 1.0), color=DARK, fill=SHADE, width=1.0)
    square(c, (1.9, 4.6), (2.3, 5.05), color=DARK, fill="#D9B44A", width=1.0)
    square(c, (2.3, 4.72), (2.75, 4.93), color=DARK, fill="#D9B44A", width=1.0)
    square(c, (1.65, 5.05), (2.55, 5.3), color=DARK, fill="#94A3B8", width=1.0)
    square(c, (1.4, 2.3), (2.6, 3.0), color=DARK, fill="white", width=0.8)
    c.label((2.0, 2.65), r"\mathrm{SF_6}", pos="center")
    models.molecule(c, molecules.structure("structures/sulfur-hexafluoride.yaml"), 28, 18, scale=1.1, at=(6.1, 3.0))
    square(c, (8.75, 1.05), (13.1, 5.0), color=DARK, fill="white", width=1.0)
    for k, n in enumerate(SLIP):
        c.text((9.25 + 0.83 * (k % 5), 4.5 - 0.62 * (k // 5)), str(n).replace("-", M))
    c.segment((8.95, 3.45), (12.9, 3.45), color="muted", width=0.7)
    parts = [(str(v) if v > 1 else "") + row(k) for k, v in fall("Oh", SLIP).items()]
    c.label((10.92, 2.85), "+".join(parts[:3]), pos="center")
    c.label((10.92, 2.1), "+" + "+".join(parts[3:]), pos="center")
    assert len(parts) == 5
    for x, word in ((2.1, "a gas"), (6.1, "a molecule"), (10.92, "a list")):
        c.text((x, 0.35), word)
