"""A2, Chapter 11, fig:noe-near. Carvacrol as a model, with the CH of the propan-2-yl group beside the hydrogen atom b."""

from _a2_11 import FULL, NOE, between, figure, models, molecules, np, page, solid, words

CH, B = 14, 18                                                            # the two hydrogen atoms, numbers from 0 in the record
TURN, TILT, SCALE, AT = 12, 14, 1.0, (6.2, 3.75)


@figure("a2-11-near-without-a-bond", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="A model of carvacrol with balls and sticks. At the lower left the hydrogen atom of the CH in the propan-2-yl group and the hydrogen atom "
            "b of the ring stand close to each other. A dotted thread between them has the words 2.3 angstroms, four bonds.")
def near(c):
    page(c, FULL, 2.8)
    mol, xyz = solid("carvacrol")
    xyz = xyz - xyz.mean(axis=0)
    assert [mol.atoms[i].symbol for i in (CH, B)] == ["H", "H"]
    assert abs(np.linalg.norm(xyz[CH] - xyz[B]) - 2.31) < 0.005
    models.molecule(c, molecules.structure("structures/carvacrol.yaml"), TURN, TILT, SCALE, AT, xyz=xyz)
    p, q = (np.array(AT) + SCALE * models.view(xyz[i], TURN, TILT)[:2] for i in (CH, B))
    m = between(c, p, q, colour=NOE, bend=-0.55, short=0.3, width=2.0)
    words(c, m[0] - 0.3, m[1] - 0.4, "2.3 Å in space, 4 bonds", colour=NOE)
    words(c, p[0] - 0.75, p[1] - 0.1, "CH")
    words(c, q[0] + 0.55, q[1] - 0.05, "b")
