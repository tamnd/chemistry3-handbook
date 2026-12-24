"""O2, Preface, fig:o2-doors. The four moves at the atoms of one skeleton, and reactions with names as words of them."""

from _o2 import MOVES, SAY, STRUT, move, page, word
from _o2_numbers import DOZENS

from chb.figlib import FULL, figure

H = 3.1
WORDS = {t: w for t, _, w in DOZENS}
NAMES = [("water on an aldehyde", "aldehyde and water give a hydrate"), ("an imine", "aldehyde and primary amine give an imine"),
         ("an ester and hydroxide", "ester and hydroxide give a carboxylate"), ("a Grignard reagent and an ester", "a carbon-metal reagent and an ester give a tertiary alcohol"),
         ("the aldol", "two aldehydes give an aldol"), ("the Claisen reaction", "two esters and a base give a 3-oxo ester")]


@figure("o2-00-four-doors", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a skeleton with C=O in the middle, a carbon atom with a hydrogen atom on its left and a group Z on its right. Four coloured squares stand at it. "
            "A, add, at the carbon atom of C=O. L, leave, at Z. H, take the proton, at the hydrogen atom. E, the enolate attacks, at the carbon atom beside C=O. "
            "Right: six reactions with their words. " + ". ".join(f"{n}: {', '.join(WORDS[k].split())}" for n, k in NAMES) + ".")
def four_doors(c):
    page(c, FULL, H)
    a, b, o, z, h = (2.35, 3.6), (3.75, 4.4), (3.75, 5.95), (5.15, 3.6), (1.15, 4.4)
    for p, q in ((h, a), (a, b), (b, z)):
        c.segment(p, q, color="ink", width=1.4)
    for s in (-0.08, 0.08):
        c.segment((b[0] + s, b[1]), (o[0] + s, o[1]), color="ink", width=1.4)
    for p, t in ((a, "C"), (b, "C"), (o, "O"), (z, "Z"), (h, "H")):
        c.circle(p, 0.3, fill="white", color=None)
        c.label(p, r"\mathrm{" + t + "}", pos="center")
    for letter, at, side, spot in (("A", (5.0, 5.35), "right", b), ("L", (5.15, 2.3), "below", z), ("H", (0.75, 5.75), "above", h), ("E", (2.35, 2.3), "below", a)):
        dx, dy = spot[0] - at[0], spot[1] - at[1]
        d = (dx * dx + dy * dy) ** 0.5
        c.path([(at[0] + dx * 0.33 / d, at[1] + dy * 0.33 / d), (spot[0] - dx * 0.36 / d, spot[1] - dy * 0.36 / d)], color=MOVES[letter], width=1.2, arrow="->")
        move(c, letter, *at)
        x, y = {"right": (at[0] + 0.35, at[1]), "below": (at[0], at[1] - 0.5), "above": (at[0] + 0.35, at[1])}[side]
        c.text((x, y), STRUT + SAY[letter], color=MOVES[letter], pos="center" if side == "below" else "right", gap=0)
    c.segment((7.15, 0.5), (7.15, 7.3), color="light", width=0.8)
    c.text((7.5, 7.0), STRUT + "a reaction", pos="right", color="mutedtext", gap=0)
    c.text((13.35, 7.0), STRUT + "its word", pos="left", color="mutedtext", gap=0)
    for k, (name, key) in enumerate(NAMES):
        y = 6.2 - 1.05 * k
        c.text((7.5, y), STRUT + name.replace("a Grignard reagent and", "a Grignard and"), pos="right", gap=0)
        n = len(WORDS[key].split())
        word(c, WORDS[key], 13.1 - 0.56 * (n - 1), y, r=0.22, step=0.56)
