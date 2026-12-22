"""P1, Chapter 11, fig:sha-what-counts-as-a-group. The groups round the central atom in four Lewis structures."""

import numpy as np

from chb.figlib import FULL, figure, molecules, tint

NAMES = {"carbon dioxide": ("structures/carbon-dioxide.yaml", 1.05), "hydrogen cyanide": ("structures/hydrogen-cyanide.yaml", 1.05),
         "formaldehyde": ("structures/formaldehyde.yaml", 1.05), "ammonia": ("structures/ammonia.yaml", 1.05)}
COUNT = {"carbon dioxide": 2, "hydrogen cyanide": 2, "formaldehyde": 3, "ammonia": 4}


def oval(c, p, q, wide):
    """A band with round ends from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    a = np.arctan2(u[1], u[0])
    t = np.linspace(-np.pi / 2, np.pi / 2, 20)
    end = [q + wide * np.array([np.cos(a + s), np.sin(a + s)]) for s in t]
    start = [p - wide * np.array([np.cos(a + s), np.sin(a + s)]) for s in t]
    c.path([*end, *start], closed=True, fill=tint("accent", 0.8), color="accent", width=0.8, layer=0)


@figure("p1-11-what-counts-as-a-group", size=(FULL, 1.75), panels=4, share=False, kind="structure",
        alt="Four Lewis structures with a band round each group of the central atom. Carbon dioxide has two double "
            "bonds and so two groups. Hydrogen cyanide has a single and a triple bond, two groups. Formaldehyde has a "
            "double and two single bonds, three groups. Ammonia has three single bonds and a lone pair, four groups.")
def what_counts(*panels):
    for c, (name, (path, bond)) in zip(panels, NAMES.items(), strict=True):
        mol = molecules.structure(path)
        full = mol.with_hydrogens(None)
        centre = next(i for i in range(len(full.atoms)) if len(full._near(i)) > 1)
        if name == "hydrogen cyanide":                                       # the H across from the N, in one line
            h, n = (next(i for i in full._near(centre) if full.atoms[i].symbol == s) for s in "HN")
            full.xy[h] = tuple(2 * np.array(full.xy[centre]) - np.array(full.xy[n]))
        d = molecules.skeletal(c, full, bond=bond, letters="all", pairs=[i + 1 for i in range(len(full.atoms))])
        n = 0
        for j in d.mol._near(centre):
            u = d.at[j] - d.at[centre]
            oval(c, d.at[centre] + 0.38 * u, d.at[centre] + 0.65 * u, 0.185)
            n += 1
        for m in d.pairs.get(centre, []):
            u = m - d.at[centre]
            across = np.array([-u[1], u[0]]) / np.linalg.norm(u) * 0.06
            oval(c, m - across, m + across, 0.13)
            n += 1
        assert n == COUNT[name]
        c.caption = f"{n} groups"
