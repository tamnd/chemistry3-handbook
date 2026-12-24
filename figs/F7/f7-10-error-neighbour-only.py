"""F7, Chapter 10, fig:cmb-error-neighbours. The idea that clouds combine because they touch, and the signs of the same clouds."""

from _f7_10 import FLAT, atom, cross, hook, p_cloud, page, paint, s_cloud, spot3
from _f7_10 import DARK, SHADE, disc, hull

from chb.figlib import FULL, figure

A, B, C = (0, -0.95, 0), (0, 0, 0), (0, 0.95, 0)


def drop(v, z, wide=0.42):
    """The outline of one half of the p cloud, without its sign."""
    r = wide * abs(z)
    p, q = spot3((0, 0, 0.04 * z), v)[0], spot3((0, 0, z - r if z > 0 else z + r), v)[0]
    return hull(disc(p, 0.03 * abs(z) * v[2]) + disc(q, r * v[2]))


@figure("f7-10-error-neighbour-only", size=(FULL, 2.15), kind="orbital",
        alt="Two pictures of three atoms in a row, an upright p cloud between two round clouds. At the left all clouds are grey, and an arrow with the word bond points to each place where two clouds touch. A cross stands under it. At the right each cloud has its sign: each ball has plus and touches the plus half and the minus half of the p cloud equally. A hook stands under it, with the words zero and zero.")
def error(c):
    page(c, FULL, 2.15)
    for k, x in enumerate((3.2, 10.2)):
        v = (*FLAT, 1.45, (x, 3.1))
        parts = [q for p in (A, B, C) for q in atom(c, v, p, lift=9)]
        if k:
            parts += p_cloud(c, v, B, (0, 0, 1), 1.2, wide=0.42)
            for p in (A, C):
                parts += [(3, d) for _, d in s_cloud(c, v, p, 0.72, 1, opacity=0.6)]
        paint(parts)
        if not k:
            for z in (1.2, -1.2):
                c.path(drop(v, z), closed=True, fill=SHADE, color=DARK, width=0.9)
            for p in (A, C):
                c.circle(spot3(p, v)[0], 0.72 * v[2], fill=SHADE, color=DARK, width=0.9, opacity=0.7)
            paint([q for p in (A, B, C) for q in atom(c, v, p)])
            for s in (-1, 1):
                c.arrow((x + s * 1.75, 4.9), (x + s * 0.62, 3.75), color=DARK, width=1.2)
                c.text((x + s * 1.9, 5.12), "a bond?", size="small")
            cross(c, (x - 1.75, 0.6))
            c.text((x - 1.4, 0.6), "they touch, so they combine", pos="right", gap=0, size="small")
        else:
            for s in (-1, 1):
                c.text((x + s * 1.9, 5.12), "sum: zero", size="small")
            hook(c, (x - 1.95, 0.6))
            c.text((x - 1.6, 0.6), "as much plus as minus", pos="right", gap=0, size="small")
