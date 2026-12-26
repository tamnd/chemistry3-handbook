"""O3, Chapter 4, fig:sup-shell. Methoxide with three water molecules round its oxygen atom. Still picture of interactive/solvent-shell-turn."""

from _o3_04 import SHELL, charge, cluster, methoxide, np, page, water_to_minus, words

from chb.figlib import FULL, figure

H = 3.0


@figure("o3-04-solvent-shell-turn", size=(FULL, H), kind="molecule-3d",
        alt="Methoxide in the middle, its carbon atom low and its oxygen atom high. Three water molecules stand round the oxygen atom, and a dashed line leads to it from one "
            "hydrogen atom of each.")
def shell(c):
    page(c, FULL, H)
    bodies = [methoxide()] + [water_to_minus((0, 0, 0), u, 1.7, spin=60 + 70 * k) for k, u in enumerate(SHELL)]
    spot = cluster(c, bodies, (6.73, 3.7), 1.12, 95, 45, bonds=[(0.36 * np.array(u), 1.45 * np.array(u)) for u in SHELL])
    p = spot((0, 0, 0))
    charge(c, p[0] + 0.42, p[1] + 0.45)
    words(c, 6.73, 0.3, "a model built by hand")
