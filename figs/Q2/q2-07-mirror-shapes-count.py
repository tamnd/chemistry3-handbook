"""Q2, Chapter 7, fig:cnf-mirror. The gauche shape of butane and its mirror image. Places from data/Q2/butane-turn, chains.csv."""
from _q2_07 import FULL, GREY, HYBRID, dashes, figure, molecule, of_collection, page, turned, words


@figure("q2-07-mirror-shapes-count", size=(FULL, 2.4), aspect="auto", kind="molecule-3d",
        alt="Two butane molecules as balls and sticks with a dashed upright line between them. The right one is the mirror image of the left one. Under them stand plus 60 degrees and minus 60 degrees, and over the line stands the same energy.")
def mirror(c):
    page(c, FULL, 2.4)
    atoms = of_collection("B_G")
    carbons = [i for i, a in enumerate(atoms) if a[0] == "C"]
    p = [atoms[i][1] for i in carbons]
    near = lambda i: [j for j in range(4) if j != i and sum((u - v) ** 2 for u, v in zip(p[i], p[j])) < 2.6]  # noqa: E731
    end = next(i for i in range(4) if len(near(i)) == 1)
    way = [end]
    while len(way) < 4:
        way.append(next(j for j in near(way[-1]) if j not in way))
    one = turned(atoms, carbons[way[1]], carbons[way[2]], carbons[way[0]])
    molecule(c, one, (3.2, 3.5), scale=0.95, turn=25, tilt=20)
    molecule(c, [(s, (-x, y, z)) for s, (x, y, z) in one], (10.2, 3.5), scale=0.95, turn=-25, tilt=20)
    dashes(c, (6.7, 0.9), (6.7, 5.3), color=HYBRID, width=1.2)
    words(c, 6.7, 5.65, "mirror", color=HYBRID)
    a, b, d, e = (dict(enumerate(q for _, q in one))[carbons[i]] for i in way)
    # the sign of the turn: toward the reader is plus z
    sign = (e[2] - d[2]) * 1.0
    left, right = ("−60°", "+60°") if sign < 0 else ("+60°", "−60°")
    words(c, 3.2, 0.75, left + ", one copy")
    words(c, 10.2, 0.75, right + ", one copy")
    words(c, 6.7, 0.35, "the same energy", color=GREY)
