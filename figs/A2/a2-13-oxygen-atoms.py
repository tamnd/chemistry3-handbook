"""A2, Chapter 13, fig:wrg-oxygen. The molecule in the crystal of hexacyclinol with its seven oxygen atoms, and a peroxide bridge on the same scale."""

from _a2_13 import FULL, GREY, STRUT, WRONG, atoms, bonds, elements, figure, math, np, page, plate, rotation, wire


@figure("a2-13-oxygen-atoms", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left, a wire drawing of a molecule with seven oxygen atoms with their numbers 16, 21, 22, 26, 28, 29 and 30. A dashed line joins "
            "28 and 29, with 3.26 angstroms. Right, a chain of a carbon atom, two oxygen atoms and a carbon atom on the same scale, with "
            "1.45 angstroms between the two oxygen atoms.")
def oxygen_atoms(c):
    page(c, FULL, 2.6)
    here = {k: p for k, (p, _) in atoms().items()}
    mean = np.mean(list(here.values()), axis=0)
    turn, s = rotation(160, 60, -50), 0.94
    flat = {k: turn @ (p - mean) for k, p in here.items()}
    lo, hi = np.min([p[:2] for p in flat.values()], axis=0), np.max([p[:2] for p in flat.values()], axis=0)
    put = {k: np.array([4.95, 3.2]) + s * (p[:2] - (lo + hi) / 2) for k, p in flat.items()}
    wire(c, put, sorted(bonds(atoms()), key=lambda e: flat[e[0]][2] + flat[e[1]][2]))
    a, b = put["O28"], put["O29"]
    c.segment(a, b, color=WRONG, width=1.5, dash="dashed")
    ink = elements.word_colour("O")
    for k, p in put.items():
        if k[0] == "O":
            c.circle(p, 0.27, color=ink, width=0.9, fill="white")
            c.text(p, STRUT + k[1:], size="footnotesize", color=ink)
    m, d = (a + b) / 2, (b - a) / np.linalg.norm(b - a)
    n = np.array([-d[1], d[0]]) if m @ np.array([-d[1], d[0]]) > np.array([4.95, 3.2]) @ np.array([-d[1], d[0]]) else np.array([d[1], -d[0]])
    c.text(m + 0.15 * n, STRUT + r"3.26\,\AA", pos=math.degrees(math.atan2(n[1], n[0])), gap=2, color=WRONG)
    c.segment((10.15, 0.3), (10.15, 6.2), color=GREY, width=0.6, dash="dotted")
    p, q = np.array([11.75 - 0.726 * s, 3.4]), np.array([11.75 + 0.726 * s, 3.4])
    up = 1.44 * s
    ends = (p + up * np.array([-0.31, 0.95]), q + up * np.array([0.31, -0.95]))
    for u, v in ((ends[0], p), (p, q), (q, ends[1])):
        c.segment(u, v, color="ink", width=1.4)
    for v in (p, q):
        plate(c, v, STRUT + "O", colour=ink, r=0.2)
    for v in ends:
        plate(c, v, STRUT + "C", r=0.2)
    c.text((11.75, 3.75), STRUT + r"1.45\,\AA", size="footnotesize")
    c.text((11.75, 0.55), STRUT + "a peroxide bridge")
