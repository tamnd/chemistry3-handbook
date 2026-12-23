"""O1, Chapter 2, fig:drw-oil-models. Stearic and oleic acid in space. The moving figure is interactive/oil-models-3d."""

import numpy as np
from _o1_02 import STRUT, page, record
from chb.figlib import FULL, figure, models

H = 2.9
TWO = (("stearic-acid", (0, 0), 5.4, "stearic acid"), ("oleic-acid", (0, 0), 2.3, "oleic acid"))


def bend(name):
    """The angle between the two halves of the chain, C1 to C9 and C10 to C18, in degrees."""
    mol = record(name)
    _full, xyz = models.mo.solid(mol)
    xyz = np.asarray(xyz, float)
    near = {i: [] for i in range(len(mol.atoms))}
    for b in mol.bonds:
        near[b.a].append(b.b)
        near[b.b].append(b.a)
    carbon = {i for i, a in enumerate(mol.atoms) if a.symbol == "C"}
    way = [next(i for i in carbon if any(mol.atoms[j].symbol == "O" for j in near[i]))]
    while len(way) < 18:
        way.append(next(j for j in near[way[-1]] if j in carbon and j not in way))
    half = [xyz[way[k + 6]] - xyz[way[k]] for k in (1, 11)]
    return np.degrees(np.arccos(half[0] @ half[1] / np.linalg.norm(half[0]) / np.linalg.norm(half[1])))


@figure("o1-02-oil-models-3d", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Models of balls and sticks. Stearic acid is one straight zigzag chain with the acid group at one end. Oleic acid has a double bond "
            "in the middle, and its second half goes off at an angle of about 70 degrees.")
def oil_models(c):
    page(c, FULL, H)
    for file, (turn, tilt), y, name in TWO:
        mol = record(file)
        xyz = np.asarray(models.mo.solid(mol)[1], float)
        q = models.view(xyz, turn, tilt)[:, :2]
        s = 0.4
        models.molecule(c, mol, turn=turn, tilt=tilt, scale=s, at=np.array([5.2, y]) - s * (q.min(axis=0) + q.max(axis=0)) / 2)
        c.text((10.4, y + 0.25), STRUT + name, pos="right", gap=0)
        c.text((10.4, y - 0.25), STRUT + f"bend: {bend(file):.0f}°", pos="right", gap=0, color="mutedtext")
