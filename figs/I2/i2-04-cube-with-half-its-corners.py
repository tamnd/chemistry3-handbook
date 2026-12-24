"""I2, Chapter 4, fig:cfs-cube. Eight charges on the corners of a cube, and every second one of them: a tetrahedron."""

from _i2_04 import CUBE, FOUR, charge, energies, page, seen

from chb.figlib import FULL, figure


@figure("i2-04-cube-with-half-its-corners", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Left a cube with a metal in the middle and a negative charge on each of its eight corners. Right the same cube with charges on only four corners, "
            "no two of them on one edge, and four thin lines from the metal to them.")
def cube_with_half_its_corners(c):
    page(c, FULL, 2.4)
    s = 2.55
    for x, spots, one, two in ((3.4, CUBE, "eight corners: a cube", "cube"), (10.0, FOUR, "every second corner: a tetrahedron", "four")):
        o = (x, 3.45)
        put = lambda p, o=o: (o[0] + s * seen(p, 24, 18)[0], o[1] + s * seen(p, 24, 18)[1])        # noqa: E731
        order = sorted(CUBE, key=lambda p: seen(p, 24, 18)[2])
        far = order[0]
        for i, p in enumerate(CUBE):
            for q in CUBE[i + 1:]:
                if sum(abs(u - v) > 1e-9 for u, v in zip(p, q, strict=True)) == 1:
                    back = far in (p, q)
                    c.segment(put(p), put(q), color="light", width=0.9, dash="dashed" if back else "solid")
    
        for p in order:
            if two == "four" and p in spots:
                c.segment(o, put(p), color="muted", width=0.9)
        c.circle(o, 0.12, fill="ink", color="ink", width=0.5)
        for p in order:
            if p in spots:
                charge(c, put(p), 0.21 + 0.03 * seen(p, 24, 18)[2])
            else:
                c.circle(put(p), 0.1, fill="white", color="muted", width=0.9)
        gap = energies(spots)["xy"] - energies(spots)["z2"]
        assert abs(gap - (8 / 9 if two == "cube" else 4 / 9)) < 1e-9
        c.text((x, 0.75), r"\strut " + one, gap=0)
        c.text((x, 0.3), r"\strut gap: " + ("8/9" if two == "cube" else "4/9") + " of the octahedron", gap=0, color="muted")
