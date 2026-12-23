"""A2, Chapter 13, fig:wrg-ellipses. One molecule in the crystal of hexacyclinol with the ellipses of its atoms at 30 percent."""

from _a2_13 import FULL, GREY, VIEW, atoms, bonds, elements, ellipse, figure, np, page, rotation, tint


@figure("a2-13-ellipses", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="A molecule with thirty atoms as ellipses, joined by lines. The ellipses in the middle, in the rings, are small and nearly round. "
            "The ones of the methyl groups at the ends of the chains and of the single oxygen atoms are larger and drawn out.")
def ellipses(c):
    page(c, FULL, 3.4)
    here = atoms()
    mean = np.mean([p for p, _ in here.values()], axis=0)
    turn = rotation(VIEW[0], VIEW[1], VIEW[2])
    s = 1.02
    flat = {k: turn @ (p - mean) for k, (p, _) in here.items()}
    mid = np.array([(min(p[j] for p in flat.values()) + max(p[j] for p in flat.values())) / 2 for j in (0, 1)])
    put = {k: np.array([6.73, 4.35]) + s * (p[:2] - mid) for k, p in flat.items()}
    for a, b in sorted(bonds(here), key=lambda e: flat[e[0]][2] + flat[e[1]][2]):
        c.segment(put[a], put[b], color="ink", width=1.6)
    for k in sorted(flat, key=lambda n: flat[n][2]):
        u = (turn @ here[k][1] @ turn.T)[:2, :2]
        oxygen = k[0] == "O"
        ellipse(c, put[k], u, 1.1932 * s, color="ink", width=0.8, fill=tint(elements.colour("O"), 0.45) if oxygen else tint(GREY, 0.6))
