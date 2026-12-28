"""B3, Chapter 5, fig:dmg-off-falls. The arrows are checked: each state follows from the one before."""

import numpy as np
from _b3 import GREY, page
from _b3_01 import panel
from _b3_05 import Mol, frame, letter, number, words
from chb.figlib import FULL, figure


@figure("b3-05-off-falls-a-purine", size=(FULL, 2.9), aspect="auto", kind="mechanism",
        alt="Three panels. In the first a proton sits on nitrogen 7 of the letter G, and three curved arrows run from the oxygen of the sugar ring to the ring of G; the bond between sugar and G is dashed. In the second the sugar has a plus at its oxygen and G stands apart, and water adds to the sugar. In the third the sugar has an OH group.")
def off_falls_a_purine(c):
    page(c, FULL, 2.9)
    size = 0.52
    ring = {"C1'": (0, 0), "O4'": (-0.62, 0.5), "C4'": (-1.25, 0.05), "C3'": (-1.0, -0.72), "C2'": (-0.25, -0.72), "C5'": (-1.95, 0.4), "O3'": (-1.35, -1.42)}
    tied = "C1'-O4' O4'-C4' C4'-C3' C3'-C2' C2'-C1' C4'-C5' C3'-O3'"
    said = {"O4'": "O", "C5'": "", "O3'": "O"}
    g = letter("G", frame((5.05, 5.0), size))
    first = g.at["C1'"]
    at = {k: (first[0] + x, first[1] + y) for k, (x, y) in ring.items()}
    whole = Mol({**g.at, **at}, [("=" if n == 2 else "-").join(sorted(b)) for b, n in g.bonds.items()] + tied.split(), {**g.said, **said, "N7": "NH"}, g.rings, {"N7": 1})
    for x0, x1, n in ((0.1, 6.15, 1), (6.35, 10.35, 2), (10.55, 13.4, 3)):
        panel(c, x0, 0.15, x1, 7.2, GREY, 0.97)
        number(c, x0 + 0.4, 6.8, n)
    one = [(("lone", "O4'"), ("bond", "O4'", "C1'")), (("bond", "C1'", "N9"), ("bond", "N9", "C8")), (("bond", "C8", "N7"), ("atom", "N7"))]
    whole.draw(c, dashed=[("C1'", "N9")], sign={"N7": (-0.05, 0.3)}, side={"N7": "right"}, hot={("C1'", "N9")})
    whole.arrows(c, one, (0.3, 0.35, 0.3), ends={(2, 1): (-0.1, 0.1), (0, 0): (0.05, 0.03)})
    after = whole.push(one)
    if after.charge != {"O4'": 1} or after.order("C1'", "N9"):
        raise ValueError(after.charge)
    base_atoms = [a for a in g.at if a != "C1'"]
    here = np.array([8.55, 2.55])
    cation = after.copy(drop=base_atoms, move={k: here + v for k, v in ring.items()})
    cation = cation.copy(move={"OW": here + (0.95, 0.85)}, said={"OW": "OH2"})
    free = after.copy(drop=[*ring], move={k: v + (4.15, 0.6) for k, v in g.at.items() if k != "C1'"})
    free.draw(c, ink="#9CA3AF", width=0.9, side={"N7": "right"})
    two = [(("lone", "OW"), ("bond", "OW", "C1'")), (("bond", "C1'", "O4'"), ("atom", "O4'"))]
    cation.draw(c, sign={"O4'": (-0.22, 0.24)})
    cation.arrows(c, two, (0.2, -0.35), ends={(0, 1): (-0.39, -0.33), (1, 1): (0.05, 0.08)})
    last = cation.push(two)
    if last.charge != {"OW": 1}:
        raise ValueError(last.charge)
    here = np.array([12.6, 2.9])
    last = last.copy(move={**{k: here + v for k, v in ring.items()}, "OW": here + (0.35, 0.8)}, said={"OW": "OH"})
    last.charge = {}
    last.draw(c, hot={"OW", ("C1'", "OW")})
    words(c, 11.98, 0.95, "the letter is gone")
    words(c, 11.98, 0.5, r"$\mathrm{+\ H^+}$")
    words(c, 8.35, 0.7, "water adds")
    words(c, 3.1, 0.7, "a proton sits on N7")
