"""O3, Chapter 9, fig:cuh-amine-two-shapes. N-methylpiperidine as balls and sticks, built with the angles of a tetrahedron."""

from _o3_09 import A_INK, B_INK, C_INK, STRUT, chair_amine, nearest, np, page, say

from chb.figlib import FULL, figure, models

TURN, TILT = -32, 16
assert abs(nearest(True) - 2.48) < 0.01


@figure("o3-09-amine-two-shapes", size=(FULL, 2.75), kind="molecule-3d",
        alt="Two molecules as balls and sticks. Both have a ring of five carbon atoms and one nitrogen atom in the shape of a chair. On "
            "the left the methyl group at the nitrogen atom points outward. On the right it points up, and two hydrogen atoms of the ring "
            "stand beside it on the same side.")
def views(c):
    page(c, FULL, 2.75)
    for x, up, words, ink in ((3.2, False, "methyl outward (equatorial)", A_INK), (9.5, True, "methyl upright (axial)", B_INK)):
        mol, xyz, lone = chair_amine(up)
        places = np.array(xyz)[:, [0, 2, 1]] * (1, 1, -1)
        mol.record["space"]["xyz"] = places.tolist()
        at = (x - (0.35 if not up else 0.0), 3.3 if not up else 2.9)
        models.molecule(c, mol, TURN, TILT, 0.8, at)
        p = models._place(np.array(lone)[[0, 2, 1]] * (1, 1, -1), TURN, TILT, at, 0.8)[0]
        n = models._place(places[0], TURN, TILT, at, 0.8)[0]
        d = (p - n) / np.linalg.norm(p - n)
        for s in (-0.08, 0.08):
            c.circle(p + 0.1 * d + s * np.array([-d[1], d[0]]), 0.045, n=24, fill=C_INK, color=None)
        c.text(tuple(p + 0.15 * d), STRUT + "lone pair", pos="right" if not up else "right", color=C_INK, gap=4)
        say(c, x, 0.4, words, color=ink)
    say(c, 13.3, 6.6, "angles of a tetrahedron, round lengths", pos="left", color="mutedtext", size="footnotesize")
