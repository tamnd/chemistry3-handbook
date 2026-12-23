"""A2, Chapter 14, fig:cld-three-views. Bottle B of Chapter 1 in three views (HMDB spectrum 4086)."""

import numpy as np
from _a2 import CARBON, GREY, page
from _a2_01 import LINES_B
from _a2_14 import small, words
from _a2_spectra import carbon

from chb.figlib import FULL, figure

H = 2.3


@figure("a2-14-three-views-file", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three views of one file. Left: a carbon spectrum with three lines, A at 203.2, B at 37.3 and C at 6.0 ppm. Middle: the skeletal formula of "
            "propanal with the letters A, B and C on its three carbon atoms. Right: a table that joins each letter to its line and its atom.")
def three_views_file(c):
    page(c, FULL, H)
    for x, say in ((2.6, "the lines"), (7.2, "the structure"), (11.3, "the table")):
        words(c, x, 5.45, say, "mutedtext")
    s = carbon(c, (0.3, 4.9, 1.1, 4.4), LINES_B, ticks=(200, 150, 100, 50, 0), axis="", width=2.0, mark=False)
    for letter, (at, h) in zip("ABC", LINES_B, strict=True):
        s.name(at, h, letter, CARBON, dy=0.27)
    words(c, 2.6, 0.38, "shift of the carbon in ppm")
    d = small(c, "propanal", 7.2, 2.9, 2.8, most=0.95)
    chain = [np.asarray(d.atom(n)) for n in range(1, len(d.mol.atoms) + 1) if d.mol.atoms[n - 1].symbol == "C"]
    ends = {k: sum(b.order for b in d.mol.bonds if d.mol.atoms[b.a].symbol + d.mol.atoms[b.b].symbol in ("CO", "OC") and k in (b.a, b.b)) for k in range(len(d.mol.atoms))}
    if ends[0]:
        chain = chain[::-1]
    middle = sum(chain) / 3
    for letter, p in zip("CBA", chain, strict=True):
        up = 1 if p[1] >= middle[1] else -1
        words(c, p[0], p[1] + 0.42 * up, letter, CARBON)
    for x, say in ((9.85, "line"), (11.1, "ppm"), (12.55, "atom")):
        words(c, x, 4.35, say, "mutedtext")
    c.segment((9.4, 4.05), (13.3, 4.05), color=GREY, width=0.8)
    for k, (letter, (at, _), atom) in enumerate(zip("ABC", LINES_B, ("CHO", "CH$_2$", "CH$_3$"), strict=True)):
        y = 3.6 - 0.8 * k
        words(c, 9.85, y, letter, CARBON)
        words(c, 11.1, y, f"{at:.1f}")
        words(c, 12.55, y, atom)
    c.segment((9.4, 1.6), (13.3, 1.6), color=GREY, width=0.8)
    words(c, 11.3, 1.2, "3 lines, 3 atoms: full")
