"""P1, Chapter 9, fig:bon-shared-pair. The clouds of H2, HCl and NaCl, cut through both nuclei, with the same lines."""

import math

import numpy as np
from _p1_09 import APART, GAS_PAIR, LENGTH, PULL, table, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LEVELS = (10, 40, 160, 640, 2560)                 # electrons in a cubic nanometre, each four times the one before
CLOUDS = (("h2-cloud", "h2-cloud", "molecule_e_per_nm3", LENGTH["H2"], "H", "H", "H_2"),
          ("bond-clouds", "hcl-cloud", "cloud_e_per_nm3", APART["HCl"], "H", "Cl", "HCl"),
          ("bond-clouds", "nacl-cloud", "cloud_e_per_nm3", GAS_PAIR, "Na", "Cl", "NaCl"))


def cloud(folder, name, column):
    """The logarithm of the density at a point of the cut, between the points of the grid on straight lines."""
    rows = table(folder, name)
    zs, xs = sorted({r["z_pm"] for r in rows}), sorted({r["x_pm"] for r in rows})
    grid = np.log(np.maximum([r[column] for r in rows], 1e-3)).reshape(len(xs), len(zs))
    step = zs[1] - zs[0]

    def at(z, x):
        i, p = divmod(min(abs(x), xs[-1] - 1e-6) / step, 1)
        j, q = divmod((min(max(z, zs[0]), zs[-1] - 1e-6) - zs[0]) / step, 1)
        i, j = int(i), int(j)
        return float((1 - p) * ((1 - q) * grid[i, j] + q * grid[i, j + 1])
                     + p * ((1 - q) * grid[i + 1, j] + q * grid[i + 1, j + 1]))

    return at


@figure("p1-09-shared-pair", size=(FULL, 2.2), panels=3, kind="orbital",
        alt="Three cuts through molecules with lines of equal density. H2 has the same rings around both nuclei, and "
            "the outer lines go round both. HCl has a large round cloud at chlorine with a small bulge at hydrogen. "
            "NaCl has two round parts with a waist between them: a small dense one at sodium and a large one at "
            "chlorine.")
def shared_pair(*panels):
    for c, (folder, name, column, d, a, b, words) in zip(panels, CLOUDS, strict=True):
        c.view(-350, 350, -270, 250)
        c.caption = f"$\\mathrm{{{words}}}$"
        f = cloud(folder, name, column)
        shift = 0.0 if a == b else 40.0
        for k, level in enumerate(LEVELS):
            for line in ph.contour(lambda z, x: f(z, x), (-390, 390, -290, 290), math.log(level), 150):
                line = [(z - shift, x) for z, x in line]
                c.polygon(line, fill=tint(PULL, 0.92 - 0.15 * k), color=PULL, width=0.7)
        for s, atom in ((-1, a), (1, b)):
            c.point((s * d / 2 - shift, 0), r=1.6)
            c.label((s * d / 2 - shift, -245), f"\\mathrm{{{atom}}}", pos="center")
