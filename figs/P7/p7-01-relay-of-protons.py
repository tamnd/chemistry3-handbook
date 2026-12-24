"""P7, Chapter 1, fig:mob-relay-of-protons. One plus charge goes along a row of water molecules, and nobody runs."""

import math

from _p7 import CATION, STRUT, ion, page, tint

from chb.figlib import FULL, MARK, figure
from chb.figlib import elements as el

COLOURS = "real"
N = 4
OXYGEN = tint(el.colour("O"), 0.25)


def hydrogens(k, holder):
    """The hydrogen atoms on the molecule k (0 to N - 1) when the molecule `holder` has the extra one: names of places."""
    right = k >= holder                 # the relay has not come past this molecule yet, or it is here
    left = k <= holder                  # it has taken one from the left, or it is the first
    return ["below"] + (["right"] if right else []) + (["left"] if left else [])


for h in range(N):
    count = [len(hydrogens(k, h)) for k in range(N)]
    assert count == [3 if k == h else 2 for k in range(N)], count


@figure("p7-01-relay-of-protons", size=(FULL, 3.4), kind="mechanism",
        alt="Three rows, one below the other, each with the same four molecules of water in a line, joined by dotted hydrogen "
            "bonds. In the first row the first molecule has three hydrogen atoms, in the second row the second molecule, in the "
            "third row the third. In each row the coloured hydrogen atom sits between the molecule with three and the next one. "
            "A plus sign above the row moves one molecule to the right each time. The oxygen atoms stay in their places.")
def relay(c):
    page(c, FULL, 3.4)
    step, x0 = 2.75, 3.7
    ro, rh, d = 0.4, 0.23, 0.56
    for row in range(3):
        y = 6.75 - 2.75 * row
        c.text((0.1, y), STRUT + f"moment {row + 1}", pos="right", gap=0)
        for k in range(N):
            x = x0 + step * k
            if k < N - 1:
                a, b = x + ro, x + step - ro
                c.segment((a, y), (b, y), color="muted", width=1.0, dash="dotted")
            for place in hydrogens(k, row):
                ang = {"below": -90, "right": 0, "left": 180}[place]
                px, py = x + d * math.cos(math.radians(ang)), y + d * math.sin(math.radians(ang))
                moves = k == row and place == "right"
                c.circle((px, py), rh, color=CATION if moves else "ink", width=1.1 if moves else 0.7,
                         fill=tint(CATION, 0.45) if moves else "white", layer=MARK)
                if moves:
                    c.arrow((px + rh + 0.05, y + 0.33), (x + step - ro - 0.35, y + 0.33), color=CATION, width=1.1)
            c.circle((x, y), ro, width=0.8, fill=OXYGEN, layer=MARK)
            c.text((x, y), "O")
        ion(c, x0 + step * row, y + 0.9, 1, 0.2)
