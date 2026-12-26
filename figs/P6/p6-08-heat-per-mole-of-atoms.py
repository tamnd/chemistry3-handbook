"""P6, Chapter 8, fig:qui-ten-solids. The heat of one mole of atoms of twelve solids at 25 °C."""

from _p6_08 import DIAMOND, FULL, GREY, HEAT, MANY, ROOM, SMALL, THREE_R, WAY, dots, graph, page, words

from chb.figlib import figure

SOLIDS = [
    ("Pb", "Pb"),
    ("KCl", "KCl"),
    ("NaCl", "NaCl"),
    ("Fe", "Fe"),
    ("Mg", "Mg"),
    ("Cu", "Cu"),
    ("W", "W"),
    ("Al", "Al"),
    ("Si", "Si"),
    ("Be", "Be"),
    ("B", "B"),
    ("C", "C"),
]


@figure("p6-08-heat-per-mole-of-atoms", size=(FULL, 2.95), kind="graph",
        alt="Twelve solids side by side with a dot for each heat. A broken line lies at 24.9. Lead, the two salts, iron, magnesium, copper, "
        "tungsten and aluminium lie between 24.2 and 26.8. Silicon has 20.0, beryllium 16.4, boron 11.3 and diamond 6.1.")
def f(c):
    page(c, FULL, 2.95)
    heat = {s: h[ROOM] for s, h in HEAT.items()} | {"C": DIAMOND}
    near = [s for s, _ in SOLIDS if abs(heat[s] - THREE_R) < 2]
    assert len(near) == 8 and sorted(heat, key=heat.get)[:4] == ["C", "B", "Be", "Si"]
    g = graph(c, (1.2, 1.15, 13.0, 6.5), (0, 12), (0, 30), [], [0, 5, 10, 15, 20, 25, 30], "", "heat of one mole of atoms in J/(K mol)")
    c.segment(g(0, THREE_R), g(12, THREE_R), color=GREY, width=1.2, dash="dashed")
    words(c, *g(11.9, THREE_R + 1.6), "$3R = 24.9$", pos="left", color=GREY)
    for i, (s, name) in enumerate(SOLIDS):
        color = WAY if s in near else MANY
        c.segment(g(i + 0.5, 0), g(i + 0.5, heat[s]), color=color, width=3.0)
        dots(c, g, [(i + 0.5, heat[s])], r=0.1)
        words(c, *g(i + 0.5, -2.2), name)
        if s not in near:
            words(c, g(i + 0.5, 0)[0], g(0, heat[s])[1] + 0.35, f"{heat[s]:.1f}", size=SMALL, color=color)
    words(c, *g(4, 28.8), "metals and salts", color=WAY)
    words(c, *g(10.0, 21.8), "light and hard", color=MANY)
