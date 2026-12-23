"""P4, Chapter 10, fig:whl-steps. The five steps of 1919 in four groups, with the number of carriers before and after."""

from _p4_10 import BACK, FORWARD, FULL, GREY, HIDDEN, ball, card, gas, page, pt, tint, way

from chb.figlib import figure

COLOURS = "real"
ROWS = (("start", HIDDEN, ("Br2", "M"), ("Br", "Br", "M"), "k_1"), ("turn", FORWARD, ("Br", "H2"), ("HBr", "H"), "k_2"),
        ("turn", FORWARD, ("H", "Br2"), ("HBr", "Br"), "k_3"), ("brake", BACK, ("H", "HBr"), ("H2", "Br"), "k_{-2}"),
        ("end", GREY, ("Br", "Br", "M"), ("Br2", "M"), "k_{-1}"))
count = lambda side: sum(s in ("H", "Br") for s in side)
assert [(count(a), count(b)) for _, _, a, b, _ in ROWS] == [(0, 2), (1, 1), (1, 1), (1, 1), (2, 0)]
for _, _, _a, _b, _ in ROWS:
    pt.conserved({s: _a.count(s) for s in _a if s != "M"}, {s: _b.count(s) for s in _b if s != "M"})


def side(c, x, y, what):
    edge = x - 0.3
    for i, s in enumerate(what):
        if i:
            c.label((edge + 0.33, y), "+", pos="center")
            edge += 0.66
        half = {"H2": 0.4, "HBr": 0.48, "Br2": 0.56}.get(s, 0.29)
        q = edge + half
        edge += 2 * half
        if s == "M":
            ball(c, q, y, "M", GREY, 0.27)
        else:
            gas(c, q, y, s, r=0.29)


@figure("p4-10-start-turn-end", size=(FULL, 3.3), aspect="auto", kind="mechanism",
        alt="Five steps as balls. Start: a bromine molecule and a partner M give two bromine atoms and M, carriers from 0 to 2. Turn: a bromine "
            "atom and hydrogen give hydrogen bromide and a hydrogen atom, 1 to 1. Turn: a hydrogen atom and bromine give hydrogen bromide and a "
            "bromine atom, 1 to 1. Brake: a hydrogen atom and hydrogen bromide give hydrogen and a bromine atom, 1 to 1. End: two bromine atoms "
            "and M give a bromine molecule and M, 2 to 0.")
def steps(c):
    page(c, FULL, 3.3)
    c.text((12.45, 8.05), "carriers", pos="center", color="muted")
    for i, (name, colour, a, b, k) in enumerate(ROWS):
        y = 7.15 - 1.5 * i
        card(c, 0.1, y - 0.6, 13.35, y + 0.6, "light", tint(colour, 0.94))
        c.text((0.35, y), name, pos="right", gap=0, color=colour)
        side(c, 2.1, y, a)
        way(c, (5.45, y), (6.75, y), color=colour, width=1.5)
        c.label((6.1, y), k, pos="above", gap=3, color=colour)
        side(c, 7.4, y, b)
        c.label((12.45, y), f"{count(a)} \\to {count(b)}", pos="center", color=colour)
