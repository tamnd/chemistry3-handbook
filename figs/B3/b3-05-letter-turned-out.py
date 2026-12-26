"""B3, Chapter 5, fig:dmg-turned-out. The distances are measured in the entry 1EMH with a program of our own. The places on the page are drawn and not to scale."""

import numpy as np
from _b3 import page, tint
from _b3_05 import HOT, frame, hold, letter, sugar_ring, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-05-letter-turned-out", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="The ring of the letter U in the middle of a pocket. An asparagine holds its oxygen at carbon 4 and its hydrogen at nitrogen 3, at 2.9 angstroms each. A histidine and a glutamine hold its oxygen at carbon 2, at 2.7 and 3.0 angstroms. The ring of a tyrosine stands at carbon 5, 3.3 angstroms away.")
def letter_turned_out(c):
    page(c, FULL, 3.2)
    c.path([(3.0, 7.6), (1.6, 6.6), (1.1, 4.2), (1.9, 1.7), (4.0, 0.45), (7.6, 0.3), (10.6, 0.9), (12.0, 3.0), (11.9, 5.6), (10.4, 7.6)], color="#0F6868", width=2.4, smooth=True)
    m = letter("U", frame((9.4, 3.2), 0.78))
    m.draw(c, fill=tint(FILL["U"], 0.75), hot={"O4"}, hide=("C1'",))
    at = m.at
    p = at["N1"]
    # what holds the letter: the group, its place, and the distance of the entry 1EMH
    def side(a, x, y, group, far, shift=(0.0, 0.27)):
        q = np.array([x, y])
        hold(c, at[a], q)
        words(c, x, y, group, colour="#0F6868")
        v = (at[a] + q) / 2
        words(c, v[0] + shift[0], v[1] + shift[1], far, colour="mutedtext")
    side("O4", 9.0, 5.75, "NH", "2.9", (-0.25, 0.2))
    side("N3", 9.9, 4.25, "O", "2.9")
    side("O2", 9.3, 2.45, "NH", "2.7", (-0.1, 0.3))
    side("O2", 9.1, 1.4, "NH", "3.0", (0.0, -0.27))
    c.path([(9.25, 5.55), (10.15, 5.15), (10.0, 4.5)], color="#0F6868", width=1.4)
    c.segment((10.15, 5.15), (10.75, 5.55), color="#0F6868", width=1.4)
    words(c, 10.35, 6.05, "asparagine", colour="#0F6868")
    words(c, 10.4, 2.45, "histidine", colour="#0F6868")
    words(c, 10.2, 1.4, "glutamine", colour="#0F6868")
    # the ring of the tyrosine beside carbon 5
    o = at["C5"] + np.array([-1.3, 0.95])
    ring = [o + 0.62 * np.array([np.cos(np.radians(60 * k + 30)), np.sin(np.radians(60 * k + 30))]) for k in range(6)]
    c.polygon([tuple(q) for q in ring], fill=tint("#0F6868", 0.8), color="#0F6868", width=1.5)
    words(c, *o, "Y")
    words(c, o[0] - 0.2, o[1] + 0.95, "ring of a tyrosine", colour="#0F6868")
    e = o + 0.62 * np.array([np.cos(np.radians(-30)), np.sin(np.radians(-30))])
    c.segment(tuple(e), tuple(at["C5"]), color=HOT, width=1.4, dash="dotted")
    words(c, *((e + at["C5"]) / 2 + (0.32, 0.2)), "3.3", colour=HOT)
    words(c, 3.25, 3.75, "a methyl group", "center", HOT)
    words(c, 3.25, 3.3, "has no room", "center", HOT)
    # the sugar and the strand outside
    c.segment((p[0], p[1] - 0.18), (p[0] - 0.35, 1.75), color="ink", width=1.4)
    sugar_ring(c, p[0] - 0.35, 1.75, (p[0], p[1]), r=0.24)
    words(c, 3.4, 1.55, "sugar", "center", "mutedtext")
