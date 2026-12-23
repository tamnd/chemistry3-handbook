"""A2, Chapter 12, fig:hnd-helper-shield. The esters of (R)-butan-2-ol with both hands of MTPA in the shape of the model, seen along the plane of the
model. The bonds of the records are turned: H, C, O, C=O and CF3 lie in one plane. The side of the ring is computed."""

from _a2_12 import FULL, PROTON, figure, in_space, it, models, mole, np, page, record, torsion, turn_bond, unit, words

COLOURS = "real"
CH3, CH2, END = 3, 1, 0                                    # indices of the arms of the alcohol; the centre has the index 2


def in_plane(name, helper):
    """The record in the shape of the model: x is the way across the plane, with the CH3 arm at the left, y goes from the helper to the alcohol."""
    mol = record(name)
    full, xyz = mole.solid(mol)
    h = next(j for j in full._near(2) if full.atoms[j].symbol == "H")
    for four in ((2, 4, 5, 6), (h, 2, 4, 5), (16, 7, 5, 6)):
        xyz = turn_bond(mol, xyz, four)
    xyz = turn_bond(mol, xyz, (h, 2, 1, 0), 60.0)
    for four in ((2, 4, 5, 6), (h, 2, 4, 5), (16, 7, 5, 6)):
        assert abs(torsion(*(xyz[k] for k in four))) < 0.02
    assert in_space(mol, 3, xyz) == "R" and in_space(mol, 8, xyz) == helper
    up = unit(xyz[2] - xyz[7])
    across = np.cross(xyz[2] - xyz[7], xyz[5] - xyz[7])
    across = unit(across - np.dot(across, up) * up)
    if np.dot(xyz[CH3] - xyz[2], across) > 0:
        across = -across
    toward = np.cross(across, up)
    out = (xyz - (xyz[2] + xyz[7]) / 2) @ np.array([across, up, toward]).T
    ring = out[10:16].mean(axis=0)
    assert (ring[0] < 0) == (helper == "R") and out[CH3][0] < 0 < out[CH2][0]
    return mol, out, ring


@figure("a2-12-helper-as-a-shield", size=(FULL, 3.0), aspect="auto", kind="molecule-3d",
        alt="Two models, seen along a plane that is drawn as a broken upright line. In both, the CH3 arm of the alcohol is at the left of the plane and the CH2CH3 arm at the right. In the "
            "ester of the R acid the benzene ring stands at the left, over the CH3 arm. In the ester of the S acid it stands at the right, over the CH2CH3 arm.")
def shield(c):
    page(c, FULL, 3.0)
    for k, (name, helper) in enumerate((("mosher-ester-butan-2-yl-r-r", "R"), ("mosher-ester-butan-2-yl-r-s", "S"))):
        o = np.array([3.35 + 6.75 * k, 4.75])
        mol, xyz, ring = in_plane(name, helper)
        c.segment((o[0], 1.15), (o[0], 7.2), color="muted", width=0.9, dash="dashed", layer=0)
        models.molecule(c, mol, scale=0.62, at=tuple(o), xyz=xyz, turn=0, tilt=0, hydrogens=False)
        words(c, o[0] - 1.35, 6.95, "CH$_3$ arm", PROTON)
        words(c, o[0] + 1.35, 6.95, "CH$_2$CH$_3$ arm")
        words(c, o[0] + (-1.9 if ring[0] < 0 else 1.9), 1.35, "ring")
        words(c, o[0] + (1.9 if ring[0] < 0 else -1.9), 1.35, "OCH$_3$", "mutedtext")
        words(c, o[0], 0.4, f"ester of the {it(helper)} acid")
