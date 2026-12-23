"""A2, Chapter 1, fig:clu-seven. The seven molecules with the formula C4H10O, with a dot and a letter for each kind of carbon atom."""

from _a2 import page
from _a2_01 import KINDS, SEVEN, carbon_kinds, draw, words
from _a2_evidence import card

from chb.figlib import FULL, figure, molecules

H = 3.0


@figure("a2-01-seven-suspects", size=(FULL, H), aspect="auto", kind="structure",
        alt="Seven cards with skeletal formulas and coloured dots with letters on the carbon atoms. Butan-1-ol and butan-2-ol: four kinds each. 2-Methylpropan-1-ol: three. "
            "2-Methylpropan-2-ol: two. 1-Methoxypropane: four. 2-Methoxypropane: three. Ethoxyethane: two.")
def seven(c):
    page(c, FULL, H)
    at = [(1.74 + 3.32 * k, 5.75) for k in range(4)] + [(2.38 + 4.34 * k, 1.9) for k in range(3)]
    for (r, name), (x, y) in zip(SEVEN, at, strict=True):
        w = 3.2 if y > 3 else 4.2
        kinds = carbon_kinds(molecules.structure(f"structures/{r}.yaml"))
        card(c, x, y, w, 3.6, name)
        words(c, x, y - 1.1, f"{len(kinds)} kinds", "mutedtext")
        d = draw(c, r, x - (0.12 if r == "butan-1-ol" else 0), y + 0.6, bond=0.62 if r == "butan-1-ol" else 0.7)
        mid = sum(p[0] for p in d.at) / len(d.at), sum(p[1] for p in d.at) / len(d.at)
        near = {i: [] for i in range(len(d.at))}
        for b in d.mol.bonds:
            near[b.a].append(b.b)
            near[b.b].append(b.a)
        for k, group in enumerate(kinds):
            for i in group:
                px, py = d.at[i]
                u, v = px - sum(d.at[j][0] for j in near[i]) / len(near[i]), py - sum(d.at[j][1] for j in near[i]) / len(near[i])
                s = (u * u + v * v) ** 0.5
                if s < 0.05:
                    u, v, s = px - mid[0], py - mid[1], ((px - mid[0]) ** 2 + (py - mid[1]) ** 2) ** 0.5 or 1.0
                c.circle((px, py), 0.09, color=KINDS[k], fill=KINDS[k])
                words(c, px + 0.3 * u / s, py + 0.32 * v / s, "abcd"[k], KINDS[k])
