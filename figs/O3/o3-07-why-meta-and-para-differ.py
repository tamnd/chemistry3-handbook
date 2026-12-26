"""O3, Chapter 7, fig:ham-meta-para. The two roads of the methoxy group: the pull from both places, and the pair that spreads over the ring."""

import math

import numpy as np
from _o3_07 import FILL, FULL, PULL, PUSH, figure, general, page, ring, say, tint

R3 = math.sqrt(3) / 2
UP = {1: (0, 1), 2: (-R3, 0.5), 3: (-R3, -0.5), 4: (0, -1), 5: (R3, -0.5), 6: (R3, 0.5), 7: (0, 2), 8: (R3, 2.5)}


@figure("o3-07-why-meta-and-para-differ", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="Upper row: methoxybenzoic acid with the methoxy group in meta and in para. A blue band along the bonds and a dashed arrow straight "
            "through the space lead from the acid group to the oxygen atom of the guest, in both. Lower row: four drawings of methoxybenzene. "
            "In the first one a pair stands on the oxygen atom. In the others the oxygen atom has a plus and the minus stands on an ortho "
            "carbon atom, on the para one and on the other ortho one.")
def why_meta_para(c):
    page(c, FULL, 3.4)
    say(c, 0.2, 8.2, "the pull", PULL, "right")
    for x, place, way, words in ((3.0, "meta", (7, 1, 2, 3, 23), "from meta"), (8.4, "para", (7, 1, 2, 3, 4, 24), "from para")):
        d, at = ring(c, "acid", x, 6.55, **{place: "OCH3"}, bond=0.7, colours={way[-1]: PULL})
        c.path([tuple(at(n)) for n in way], color=tint(PULL, 0.75), width=6, layer=FILL)
        p, q = np.asarray(at(7)), np.asarray(at(way[-1]))
        u = (q - p) / np.linalg.norm(q - p)
        c.arrow(tuple(p + 0.25 * u), tuple(q - 0.3 * u), color=PULL, width=1.0, dash="dashed")
        say(c, x + 2.0, 4.75, words.split()[0] + r" \textit{" + words.split()[1] + "}", "mutedtext")
    say(c, 0.2, 4.25, "the spread", PUSH, "right")
    forms = (("[CH3:8][O:7][C:1]1=[CH:2][CH:3]=[CH:4][CH:5]=[CH:6]1", None), ("[CH3:8][OH0+:7]=[C:1]1[CH:2][CH:3]=[CH:4][CH:5]=[CH:6]1", 2),
             ("[CH3:8][OH0+:7]=[C:1]1[CH:2]=[CH:3][CH:4][CH:5]=[CH:6]1", 4), ("[CH3:8][OH0+:7]=[C:1]1[CH:2]=[CH:3][CH:4]=[CH:5][CH:6]1", 6))
    for k, (smiles, spot) in enumerate(forms):
        x = 1.9 + 3.35 * k
        d, at = general(c, smiles, x, 1.75, UP, bond=0.62, anchor=4, pairs=(7,) if spot is None else (), names=None, colours={7: PUSH})
        if spot:
            m = np.mean([at(n) for n in range(1, 7)], axis=0)
            p = np.asarray(at(spot))
            u = (p - m) / np.linalg.norm(p - m)
            c.circle(tuple(p), 0.17, fill=tint(PUSH, 0.6), color=None, layer=FILL)
            say(c, *(p + 0.36 * u), "$-$", PUSH)
        if k:
            c.arrow((x - 1.95, 2.35), (x - 1.35, 2.35), color="ink", width=0.8, both=True)
    say(c, 1.9 + 3.35, 0.85, r"\textit{ortho}", "mutedtext")
    say(c, 1.9 + 6.7, 0.85, r"\textit{para}", "mutedtext")
    say(c, 1.9 + 10.05, 0.85, r"\textit{ortho}", "mutedtext")
