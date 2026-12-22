"""F4, Chapter 10, fig:rin-summary. A name in four steps, on 5-bromopyridine-3-carboxylic acid."""

from _f4_hetero import inside, tip
from _f4_ring import COUNT, MARK, MINUS, PLUS, bonded, carried, molecule, page
from _f4_tags import word
from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/5-bromopyridine-3-carboxylic-acid.yaml")
RING = [n + 1 for n in MOL.rings()[0]]
N = next(n for n in RING if MOL.atoms[n - 1].symbol == "N")
ACID = [n + 1 for n, a in enumerate(MOL.atoms) if a.symbol == "O" or (n + 1 not in RING and a.symbol == "C")]
BR = next(n + 1 for n, a in enumerate(MOL.atoms) if a.symbol == "Br")
k0 = RING.index(N)
WAYS = [bonded(MOL, w) for w in (RING[k0:] + RING[:k0], [N, *(RING[k0:] + RING[:k0])[:0:-1]])]
WAYS.sort(key=lambda w: next(k for k, n in enumerate(w) if any(m + 1 in ACID for m in MOL._near(n - 1))))
GOOD, OTHER = WAYS
assert [carried(MOL, w) for w in WAYS] == [[3, 5], [3, 5]]           # the same set both ways, so the ending decides
assert BR - 1 in MOL._near(GOOD[4] - 1) and set(ACID) & {m + 1 for m in MOL._near(GOOD[2] - 1)}
STEPS = (("1", "The ring", "pyridine: N has the 1"), ("2", "The two ways round", "3 and 5 either way"),
         ("3", "The ending", "gets the 3"), ("4", "The other group", "bromo at 5"))
PARTS = (("5-bromo", 1.65, COUNT, ""), ("pyridine", 1.75, PLUS, ""), ("-3-carboxylic acid", 3.35, MINUS, ""))
assert "".join(p[0] for p in PARTS) == "5-bromopyridine-3-carboxylic acid"


@figure("f4-10-summary-ring-road", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="A ring of six with N, Br and COOH, four times. First the N has the number 1. Then one way round gives 3 "
            "and 5 at the two groups, and the other way 5 and 3. Then the corner with COOH gets the 3. Last the corner with Br has the 5. Under them the name in three tags: 5-bromo, pyridine, 3-carboxylic acid.")
def summary_ring_road(c):
    page(c, FULL, 2.35)
    for k, (number, title, words) in enumerate(STEPS):
        x = 1.75 + 3.33 * k
        m = next(v for v in (tip(MOL, N, GOOD, -90, f) for f in (False, True)) if v.xy[GOOD[2] - 1][0] > v.xy[GOOD[4] - 1][0])
        lit = {0: [N], 1: [], 2: ACID, 3: [BR]}[k]
        d = molecule(c, m, (x, 3.75), bond=0.62, around=GOOD, highlight=lit)
        if k == 0:
            inside(c, d, {N: "1"}, GOOD, PLUS, 0.33)
        elif k == 1:
            inside(c, d, {N: "1"}, GOOD, PLUS, 0.33)
            for w, ink, low in ((GOOD, MARK, 0.18), (OTHER, COUNT, 0.47)):       # one way, and the other way under it
                for j in (3, 5):
                    q = d.atom(w[j - 1])
                    left = q[0] < x
                    c.label((q[0] + (0.29 if left else -0.29), q[1] - low), rf"\mathbf{{{j}}}", pos="center", color=ink, size="scriptsize")
        else:
            inside(c, d, {n: str(j) for j, n in enumerate(GOOD, 1) if j < 4 or k == 3},
                   GOOD, {n: {1: PLUS, 3: MINUS}.get(j, COUNT if j == 5 else "mutedtext") for j, n in enumerate(GOOD, 1)}, 0.3)
        c.text((x, 5.65), rf"\strut \textbf{{{number}. {title}}}", color=MARK)
        c.text((x, 2.15), rf"\strut {words}", color="mutedtext")
    word(c, 3.35, 0.45, PARTS)
