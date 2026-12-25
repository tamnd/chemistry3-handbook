"""B1, Chapter 9, fig:inh-acetyl. The acetyl group goes from the ring of aspirin to the oxygen of a serine, with the arrows of the electrons."""

import math

from _b1 import page
from _b1_08 import say
from _b1_09 import BRAKE, molecule, protein_floor
from _b1_10 import arrow, bent
from chb.figlib import FULL, figure

ELECTRONS = "#1D4ED8"


def ring(c, x, y, r=0.5):
    """The ring of aspirin with its acid group; gives the corner that carries the oxygen."""
    p = [(x + r * math.cos(math.radians(30 + 60 * k)), y + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    at = {str(k): (*q, "") for k, q in enumerate(p)}
    at["acid"] = (p[1][0], p[1][1] + 0.55, "COOH")
    molecule(c, at, [(str(k), str((k + 1) % 6), 2 if k % 2 == 0 else 1, None, (x, y)) for k in range(6)] + [("1", "acid")])
    return p[0]


@figure("b1-09-acetyl-moves", size=(FULL, 2.75), kind="mechanism",
        alt="Three drawings. Left, a curved arrow goes from the oxygen of a serine to the carbon of the C=O group of aspirin, and a second one from the double bond to its oxygen. Middle, this carbon has four partners: O minus, CH3, "
            "the oxygen of the ring and the oxygen of the serine. Two arrows show how the double bond comes back and the bond to the ring opens. Right, the acetyl group sits on the serine, and the ring has an OH group.")
def draw(c):
    page(c, FULL, 2.75)
    for k in range(3):
        x = 4.55 * k
        protein_floor(c, x + 0.25, x + 4.1, 0.75)
        cx, cy = x + 2.75, (4.15, 3.95, 2.95)[k]
        foot = (cx, 1.4, "")
        o = (cx, (2.3, 2.75, 2.1)[k])
        if k < 2:
            corner = ring(c, x + 0.95, 4.6)
            oxygen = (x + 1.97, 4.6 if k == 0 else 4.35)
            at = {"r": (*corner, ""), "o": (*oxygen, "O"), "c": (cx, cy, "C"), "me": (cx + 0.75, cy - (0.33 if k == 0 else 0), "CH3"), "up": (cx, cy + 0.8, "O" if k == 0 else "O-"), "s": (*o, "O"), "f": foot}
            colours = {"c": BRAKE, "me": BRAKE, "up": BRAKE}
            bonds = [("r", "o"), ("o", "c"), ("c", "me", 1, BRAKE), ("c", "up", 2 if k == 0 else 1, BRAKE), ("s", "f")] + ([("c", "s")] if k else [])
            molecule(c, at, bonds, colours)
            c.text((o[0] + 0.42, o[1]), "H", color="ink")
            c.segment((o[0] + 0.16, o[1]), (o[0] + 0.3, o[1]), color="ink", width=1.3)
        if k == 0:
            for q in (-0.06, 0.06):
                c.circle((o[0] - 0.1 + q, o[1] + 0.2), 0.035, n=12, fill=ELECTRONS, color=None)
            bent(c, (o[0] - 0.14, o[1] + 0.3), (cx - 0.1, cy - 0.22), 0.28, ELECTRONS, 1.3)
            bent(c, (cx + 0.1, cy + 0.42), (cx + 0.24, cy + 0.82), -0.22, ELECTRONS, 1.3)
        if k == 1:
            c.text((o[0] + 0.17, o[1] + 0.24), r"\footnotesize $+$", color="ink")
            bent(c, (cx + 0.46, cy + 0.72), (cx + 0.1, cy + 0.36), -0.16, ELECTRONS, 1.3)
            bent(c, (cx - 0.38, cy + 0.12), (x + 2.0, 4.62), -0.18, ELECTRONS, 1.3)
        if k == 2:
            molecule(c, {"c": (cx, cy, "C"), "me": (cx + 0.75, cy - 0.33, "CH3"), "up": (cx, cy + 0.8, "O"), "s": (*o, "O"), "f": foot}, [("c", "me", 1, BRAKE), ("c", "up", 2, BRAKE), ("c", "s"), ("s", "f")], {"c": BRAKE, "me": BRAKE, "up": BRAKE})
            corner = ring(c, x + 0.95, 4.6)
            molecule(c, {"r": (*corner, ""), "o": (x + 1.97, 4.6, "OH")}, [("r", "o")])
        if k:
            arrow(c, (x - 0.32, 3.6), (x + 0.22, 3.6), "muted", 1.4)
        say(c, (x + 2.2, 0.35), ("serine 530 attacks", "four partners", "the ring has left")[k], "center", "mutedtext")
