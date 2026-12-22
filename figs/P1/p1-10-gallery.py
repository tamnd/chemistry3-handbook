"""P1, Chapter 10, fig:lew-gallery. Twelve molecules and ions, all drawn with the five steps."""

from _p1_10 import AMMONIA, CH2O, CO2, N2, WATER, Dots, S, V, draw

from chb.figlib import FULL, figure

X = 1.0
ITEMS = [
    (r"\mathrm{H_2}", Dots([("H", -.5, 0), ("H", .5, 0)], {(0, 1): 1}), 2),
    (r"\mathrm{F_2}", Dots([("F", -.5, 0), ("F", .5, 0)], {(0, 1): 1}, [6, 6]), 14),
    (r"\mathrm{N_2}", N2, 10),
    (r"\mathrm{H_2O}", WATER, 8),
    (r"\mathrm{NH_3}", AMMONIA, 8),
    (r"\mathrm{CH_4}", Dots([("C", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0), ("H", 0, 1)], {(0, k): 1 for k in (1, 2, 3, 4)}), 8),
    (r"\mathrm{CO_2}", CO2, 16),
    (r"\mathrm{HCN}", Dots([("H", 0, 0), ("C", 1, 0), ("N", 2, 0)], {(0, 1): 1, (1, 2): 3}, [0, 0, 2]), 10),
    (r"\mathrm{H_2CO}", CH2O, 12),
    (r"\mathrm{H_2O_2}", Dots([("O", -.5, 0), ("O", .5, 0), ("H", -1.1, -.75), ("H", 1.1, .75)], {(0, 1): 1, (0, 2): 1, (1, 3): 1}, [4, 4, 0, 0]), 14),
    (r"\mathrm{C_2H_4}", Dots([("C", -.5, 0), ("C", .5, 0), ("H", -1, V), ("H", -1, -V), ("H", 1, V), ("H", 1, -V)],
                              {(0, 1): 2, (0, 2): 1, (0, 3): 1, (1, 4): 1, (1, 5): 1}), 12),
    (r"\mathrm{OH^-}", Dots([("O", 0, 0), ("H", 1, 0)], {(0, 1): 1}, [6, 0]), 8),
]


@figure("p1-10-gallery", size=(FULL, 3.4), kind="structure",
        alt="Twelve Lewis structures in three rows of four: hydrogen, fluorine, nitrogen, water; ammonia, methane, carbon "
            "dioxide, hydrogen cyanide; formaldehyde, hydrogen peroxide, ethene and the hydroxide ion. Under each stands "
            "its formula and the number of its outer electrons.")
def gallery(c):
    c.fixed = 1.0
    for k, (name, d, n) in enumerate(ITEMS):
        assert d.electrons == n and d.full, name
        x, y = 1.6 + 3.4 * (k % 4), -2.85 * (k // 4)
        xs, ys = [a[1] for a in d.atoms], [a[2] for a in d.atoms]
        mid = ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2)
        first = d.atoms[0]
        draw(c, d, (x + 0.8 * (first[1] - mid[0]), y + 0.8 * (first[2] - mid[1])), bond=0.8)
        c.label((x, y - 1.22), f"{name}:\\; {n}", pos="center")
