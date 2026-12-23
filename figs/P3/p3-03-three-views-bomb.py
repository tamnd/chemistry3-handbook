"""P3, Chapter 3, fig:tab-three-views. One burning of benzoic acid as you see it, as the particles do it, and in symbols."""

import numpy as np
from _p3_03 import HEAT, STRUT, bucket, tint

from chb.figlib import FULL, figure, molecules, particles

ACID, EACH = 2, 7.5                                             # two molecules of the acid need 15 of oxygen


def skeleton(c, mol, x, y, bond):
    """The skeletal formula in the units of the panel. molecules.skeletal draws in centimetres, and a panel has its own scale."""
    p = np.asarray(mol.xy, float)
    p = (p - (p.min(0) + p.max(0)) / 2) * bond + (x, y)
    assert [a.symbol for a in mol.atoms] == ["O", "C", "O"] + 6 * ["C"]
    mid = p[3:].mean(0)
    for a, b, order in ((0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 2), (4, 5, 1), (5, 6, 2), (6, 7, 1), (7, 8, 2), (8, 3, 1)):
        u, v = p[a], p[b]
        if a == 0:
            u = u + 0.4 * (v - u)
        if b == 2:
            v = v + 0.35 * (u - v)
        n = np.array([-(v - u)[1], (v - u)[0]]) / np.hypot(*(v - u)) * 0.13
        if order == 2 and a > 2:                                # the second line stands inside the ring
            n = n * np.sign(np.dot(n, mid - u)) * 1.2
            c.segment(tuple(u), tuple(v), color="ink", width=1.0)
            c.segment(tuple(u + n + 0.14 * (v - u)), tuple(v + n - 0.14 * (v - u)), color="ink", width=1.0)
        elif order == 2:
            for m in (-0.7, 0.7):
                c.segment(tuple(u + m * n), tuple(v + m * n), color="ink", width=1.0)
        else:
            c.segment(tuple(u), tuple(v), color="ink", width=1.0)
    c.text((p[0][0] + 0.32, p[0][1]), "OH", color="#B91C1C", size="footnotesize", gap=0)
    c.text(tuple(p[2]), "O", color="#B91C1C", size="footnotesize", gap=0)


@figure("p3-03-three-views-bomb", size=(FULL, 2.9), kind="three-views", panels=3,
        alt="Three views. What you see: a steel vessel in a bucket of water, with a thermometer that rises by about 3 kelvin. What the particles do: "
            "two molecules of benzoic acid and fifteen of oxygen become fourteen of carbon dioxide and six of water. What the symbols say: the "
            "equation, with 7.5 mol of gas before and 7 mol after.")
def views(a, b, s):
    particles.three_views(a, b, s, height=12.8)
    bucket(a, 5.0, 1.6, 2.0, burning=True, level=0.6)
    a.text((5.0, 11.4), STRUT + "warmer by 3 K", color=HEAT)
    acid = molecules.structure("structures/benzoic-acid.yaml")
    before, after = {"C": 7 * ACID, "H": 6 * ACID, "O": 2 * ACID + 30}, {"C": 14, "H": 12, "O": 28 + 6}
    assert before == after
    for x in (2.3, 7.1):
        skeleton(b, acid, x, 11.35, 0.88)
    v = particles.box(b, 0.3, 6.9, 9.7, 9.5)
    particles.fill(b, v, {"O2": 15}, r=0.27, seed=5)
    b.arrow((5, 6.6), (5, 5.7), color="ink", width=1.4)
    w = particles.box(b, 0.3, 1.05, 9.7, 5.5)
    particles.fill(b, w, {"CO2": 14, "H2O": 6}, r=0.27, seed=4)
    b.text((5, 0.42), STRUT + "not to scale", color="muted", size="footnotesize")
    s.text((5, 10.6), r"$\mathrm{C_7H_6O_2}$(s)")
    s.text((5, 9.4), r"$+\ 7\frac{1}{2}\,\mathrm{O_2}$(g)")
    s.arrow((5, 8.6), (5, 7.4), color="ink", width=1.4)
    s.text((5, 6.6), r"$7\,\mathrm{CO_2}$(g)")
    s.text((5, 5.4), r"$+\ 3\,\mathrm{H_2O}$(l)")
    s.rounded_rect(0.5, 1.2, 9.5, 4.0, 0.3, color="muted", width=0.8, fill=tint(HEAT, 0.93))
    s.text((5, 3.2), STRUT + "gas: 7.5 mol before")
    s.text((5, 2.0), STRUT + "7 mol after")
