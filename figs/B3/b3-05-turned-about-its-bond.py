"""B3, Chapter 5, fig:dmg-turned. The turned letter is laid so that its two groups stand at the places where T would hold A. The program checks the lengths of the hydrogen bonds and the width of both pairs."""

import numpy as np
from _b3 import page, tint
from _b3_05 import HOT, frame, hold, letter, turned, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-05-turned-about-its-bond", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Two pairs. On the left 8-oxoguanine and C, held by three dotted hydrogen bonds. On the right the same letter has turned about the bond to its sugar and holds A by two hydrogen bonds with its oxygen at carbon 6 and its new hydrogen at nitrogen 7. An arrow bends around the bond to the sugar.")
def turned_about_its_bond(c):
    page(c, FULL, 2.2)
    size, y = 0.5, 2.9
    for x, name in ((3.45, "the usual position, with C"), (10.2, "turned, with A")):
        words(c, x, 0.4, name)
    a, b = letter("O", frame((3.45, y), size)), letter("C", frame((3.45, y), size, right=True))
    place = turned(frame((10.2, y), size))
    d, e = letter("O", place), letter("A", frame((10.2, y), size, right=True))
    for m, ink in ((a, "G"), (d, "G"), (b, "C"), (e, "A")):
        m.draw(c, fill=tint(FILL[ink], 0.75 if ink != "A" else 0.85), sugar=True, hot={"O8", "N7", ("C8", "O8")} if ink == "G" else ())
    for m, n, pairs in ((a, b, (("O6", "N4"), ("N1", "N3"), ("N2", "O2"))), (d, e, (("O6", "N6"), ("N7", "N1")))):
        for u, v in pairs:
            far = np.linalg.norm(m.at[u] - n.at[v]) / size
            if not 2.6 < far < 3.25:
                raise ValueError(f"{u} to {v}: {far:.2f} angstroms")
            hold(c, m.at[u], n.at[v], gaps=({"N1": 0.42, "N7": 0.42, "N2": 0.52}.get(u, 0.22), {"N4": 0.56, "N6": 0.56}.get(v, 0.2)))
    wide = [np.linalg.norm(m.at["C1'"] - n.at["C1'"]) / size for m, n in ((a, b), (d, e))]
    if abs(wide[0] - wide[1]) > 0.7:
        raise ValueError(f"the pairs are {wide} angstroms wide")
    # the turn about the bond to the sugar
    p, q = d.at["C1'"], d.at["N9"]
    m, u = p + 0.5 * (q - p), (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    t = np.radians(np.linspace(-150, 130, 40))
    pts = [tuple(m + 0.32 * np.cos(k) * n + 0.12 * np.sin(k) * u) for k in t]
    c.path(pts, color=HOT, width=1.3, arrow="->")
