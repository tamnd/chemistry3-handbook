"""F4, Chapter 10, fig:rin-answer-same. The five molecules of fig:rin-problem-same with the OH on top, and their letters."""

from _f4_ring import COUNT, MARK, locants, molecule, page, upright
from chb.figlib import FULL, figure, molecules

ADH = molecules.structure("structures/4-chloro-3-methylphenol.yaml")
BF = molecules.structure("structures/4-chloro-2-methylphenol.yaml")
CI = molecules.structure("structures/2-chloro-5-methylphenol.yaml")
E = molecules.structure("structures/3-chloro-4-methylphenol.yaml")
G = molecules.structure("structures/2-chloro-4-methylphenol.yaml")
FIVE = ((ADH, "A, D, H", {"Cl": 4, "C": 3}), (BF, "B, F", {"Cl": 4, "C": 2}), (CI, "C, I", {"Cl": 2, "C": 5}), (E, "E", {"Cl": 3, "C": 4}),
        (G, "G", {"Cl": 2, "C": 4}))


def around(mol):
    """The six corners from the one with OH on, the way that gives the lower set."""
    r = [n + 1 for n in mol.rings()[0]]
    o = next(k for k, a in enumerate(mol.atoms) if a.symbol == "O")
    first = mol._near(o)[0] + 1
    ways = [w[w.index(first):] + w[:w.index(first)] for w in (r, r[::-1])]
    return o + 1, min(ways, key=lambda w: sorted(groups(mol, w).values()))


def groups(mol, w):
    """The place of each group that is not OH, by the symbol of its first atom."""
    return {mol.atoms[m].symbol: k for k, n in enumerate(w, 1) for m in mol._near(n - 1) if m + 1 not in w and mol.atoms[m].symbol != "O"}


@figure("f4-10-answer-same-ring", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Five benzene rings with OH on top. A, D, H: Cl at 4, methyl at 3. B, F: Cl at 4, methyl at 2. C, I: Cl at 2, methyl at 5. "
            "E: Cl at 3, methyl at 4. G: Cl at 2, methyl at 4.")
def answer_same_ring(c):
    page(c, FULL, 1.85)
    for k, (mol, letters, places) in enumerate(FIVE):
        o, w = around(mol)
        assert groups(mol, w) == places
        x = 1.45 + 2.6 * k
        for flip in (False, True):                                   # the places go round with the clock
            m = upright(mol, o, w[0], 90, flip)
            if m.xy[w[1] - 1][0] > m.xy[w[0] - 1][0]:
                break
        d = molecule(c, m, (x, 2.45), bond=0.66, around=w)
        locants(c, d, {w[j - 1]: str(j) for j in (1, *sorted(places.values()))}, colour=COUNT, inside=0.33)
        c.text((x, 0.4), rf"\strut \textbf{{{letters}}}", color=MARK)
