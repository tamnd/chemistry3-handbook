"""O1, Chapter 4, fig:psh-pair-in-space. Ammonia and chloromethane in space, with the full place at nitrogen and the empty place
behind carbon. The moving figure pair-to-place-turn turns the same picture."""

import numpy as np

from _o1 import POOR, RICH
from _o1_04 import page, tint, words

from chb.figlib import FULL, domains, figure, models, molecules

H = 1.75
VIEW = {"turn": 20, "tilt": 12, "scale": 1.12, "at": (6.73, 2.6)}
APART = 2.9                              # from N to C in angstroms, chosen for the drawing: the two have not joined yet


def along(name, x):
    """The places of a record whose axis is y, turned so that the axis is x, with the first atom at x."""
    q = np.asarray(molecules.structure(f"structures/{name}.yaml").record["space"]["xyz"], float)
    q = np.column_stack([q[:, 1], -q[:, 0], q[:, 2]])
    return q - q[0] + [x, 0, 0]


def empty(c, p, d):
    """The empty place: a drop with a broken edge and no dots."""
    p, d = np.asarray(p, float), np.asarray(d, float)
    tip = models._place(p + 0.1 * d, **VIEW)[0]
    mid, z, f = models._place(p + 0.79 * d, **VIEW)
    edge = domains.outline(tip, mid, VIEW["scale"] * f * 0.36)
    return z, lambda: c.path(edge, closed=True, fill=tint(POOR, 0.9), color=POOR, width=0.9, dash="dashed")


@figure("o1-04-pair-to-place-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two models in space. On the left ammonia: a blue nitrogen atom with three hydrogen atoms on the left, and on the right "
            "a drop with two electrons. On the right chloromethane: a carbon atom with its three hydrogen atoms bent toward "
            "ammonia, a green chlorine atom on the right, and an empty drop with a broken edge on the left of carbon. "
            "Nitrogen, the two drops, carbon and chlorine lie on one line.")
def pair_to_place(c):
    page(c, FULL, H)
    n, k = along("ammonia", -APART / 2 - 0.5), along("chloromethane", APART / 2 - 0.5)
    parts = [domains.lobe(c, n[0], (1, 0, 0), VIEW, fill=RICH), empty(c, k[0], (-1, 0, 0))]
    c.fixed = 1.0
    for name, xyz in (("ammonia", n), ("chloromethane", k)):
        parts += models.pieces(c, molecules.structure(f"structures/{name}.yaml"), VIEW["turn"], VIEW["tilt"], VIEW["scale"], VIEW["at"], xyz=xyz)
    models._paint(parts)
    words(c, 4.9, 0.45, "full: 2 electrons", RICH)
    words(c, 8.0, 0.45, "empty", POOR)
