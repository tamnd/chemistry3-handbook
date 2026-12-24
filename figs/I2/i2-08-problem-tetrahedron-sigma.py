"""I2, Chapter 8, fig:mlo-problem-tetrahedron. One ligand on a corner of the cube and its fit with the five clouds."""

from _i2_04 import TEX
from _i2_08 import FOUR, INSIDE, centre, page, seen, shift, tint
from chb.figlib import FULL, figure
from chb.figlib.table import Table


@figure("i2-08-problem-tetrahedron-sigma", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left a cube with the metal in the middle and four ligands on every second corner. Right a table for one ligand on a corner: along the bond, zero for d z squared and d x squared minus y squared and one third for each of xy, xz, yz; beside the "
            "bond, two thirds for each of the first two and two ninths for each of the last three.")
def problem_tetrahedron_sigma(c):
    page(c, FULL, 2.4)
    o, r = (2.5, 3.1), 1.6
    put = lambda p: (o[0] + r * seen(p, 25, 16)[0], o[1] + r * seen(p, 25, 16)[1])
    corners = [(a, b, d) for a in (1, -1) for b in (1, -1) for d in (1, -1)]
    for p in corners:
        for q in corners:
            if p < q and sum(u != v for u, v in zip(p, q, strict=True)) == 1:
                c.segment(put(p), put(q), color="light", width=0.9)
    for p in corners:
        if p[0] * p[1] * p[2] > 0:
            c.segment(o, put(p), color="ink", width=1.4)
    for p in corners:
        if p[0] * p[1] * p[2] > 0:
            c.circle(put(p), 0.25, fill=tint(INSIDE, 0.7), color=INSIDE, width=1.0)
            c.label(put(p), r"\mathrm{L}", pos="center", gap=0, size="footnotesize", tick=True)
    centre(c, o, "M", 0.32)
    third = {0.0: "0", 1 / 3: r"$\frac{1}{3}$", 2 / 3: r"$\frac{2}{3}$", 2 / 9: r"$\frac{2}{9}$"}
    word = lambda v: next(w for u, w in third.items() if abs(u - v) < 1e-6)
    rows = [["one ligand on a corner", "along", "beside"]]
    for names in (("z2", "x2-y2"), ("xy", "xz", "yz")):
        s, p = shift(names[0], [FOUR[0]])
        assert all(abs(shift(n, [FOUR[0]])[0] - s) < 1e-6 and abs(shift(n, [FOUR[0]])[1] - p) < 1e-6 for n in names)
        rows.append(["each of " + ", ".join(rf"$\mathrm{{d}}_{{{TEX[n]}}}$" for n in names), word(s), word(p)])
    Table(c, [[r"\strut " + w for w in r] for r in rows], height=1.05, widths=[4.6, 1.5, 1.5], at=(5.6, 4.9), align=["left", "center", "center"])
