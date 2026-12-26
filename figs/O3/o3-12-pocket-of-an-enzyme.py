"""O3, Chapter 12: pocket of an enzyme."""

from _o3_12 import pocket
from _o3_12_draw import FULL, page, ACID, balls, CENTRE, FREE, np, tint, words, figure


@figure("o3-12-pocket-of-an-enzyme", size=(FULL, 3.35), aspect="auto", kind="structure",
        alt="Left, the chain of lysozyme as a line that winds through 129 points, with a cleft at the upper right where two "
            "side chains stand. Right, these side chains larger, glutamic acid 35 and aspartic acid 52, with a dashed line of "
            "5.5 angstroms between their closest oxygen atoms.")
def pocket_of_an_enzyme(c):
    page(c, FULL, 3.35)
    chain, side = pocket()
    p = np.array([[float(r[k]) for k in "xyz"] for r in chain])
    s = np.array([[float(r[k]) for k in "xyz"] for r in side])
    names = [(r["unit"], r["atom"], r["element"]) for r in side]
    near = min(((np.linalg.norm(s[i] - s[j]), i, j) for i in range(len(s)) for j in range(len(s)) if names[i][0] == "Glu" and names[i][1][:2] == "OE" and names[j][0] == "Asp" and names[j][1][:2] == "OD"))
    middle = p.mean(axis=0)
    u = s[near[2]] - s[near[1]]
    u = u / np.linalg.norm(u)
    v = (s[near[1]] + s[near[2]]) / 2 - middle
    v = v - v @ u * u
    v = v / np.linalg.norm(v)
    axis = np.array([u, v, np.cross(u, v)])
    q, w = (p - middle) @ axis.T, (s - middle) @ axis.T
    k = 4.2 / (q[:, 1].max() - q[:, 1].min())
    low = q[:, 1].min()
    place = lambda r: (3.85 + k * r[0], 1.8 + k * (r[1] - low))
    steps = []
    for i in range(len(q) - 1):
        a, b = q[max(i - 1, 0)], q[min(i + 2, len(q) - 1)]
        t = np.linspace(0, 1, 9)[:, None]
        m0, m1 = (q[i + 1] - a) / 2, (b - q[i]) / 2
        steps.append(((2 * t ** 3 - 3 * t ** 2 + 1) * q[i] + (t ** 3 - 2 * t ** 2 + t) * m0 + (-2 * t ** 3 + 3 * t ** 2) * q[i + 1] + (t ** 3 - t ** 2) * m1))
    deep = lambda z: 0.65 * (q[:, 2].max() - z) / (q[:, 2].max() - q[:, 2].min())
    for piece in sorted(steps, key=lambda r: r[:, 2].mean()):
        c.path([place(r) for r in piece], color=tint(CENTRE, deep(piece[:, 2].mean())), width=2.4, layer=3)
    for name, ink in (("Glu", ACID), ("Asp", FREE)):
        for i, n in enumerate(names):
            if n[0] == name and n[1] not in ("N", "C", "O"):
                c.circle(place(w[i]), 0.1, fill=ink, color=ink, width=0.4, layer=5)
    words(c, 3.6, 0.7, "the whole chain", "mutedtext")
    use = [i for i, n in enumerate(names) if n[1] not in ("N", "C", "O")]
    atoms = [(names[i][2], *(w[i] - (w[near[1]] + w[near[2]]) / 2)) for i in use]
    bonds = [(a, b) for a in range(len(use)) for b in range(a) if np.linalg.norm(s[use[a]] - s[use[b]]) < 1.7]
    balls(c, atoms, bonds, 0, 0, 0.46, (10.7, 4.4), dashes=((use.index(near[1]), use.index(near[2])),))
    words(c, 10.7, 5.0, f"{near[0]:.1f} Å", "#BE123C")
    words(c, 9.0, 0.7, "glutamic acid 35", ACID)
    words(c, 11.95, 0.7, "aspartic acid 52", FREE)
