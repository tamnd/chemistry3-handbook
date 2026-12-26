"""F6, Chapter 6, fig:atw-thirteen. The thirteen substances of 1819 as points: weight of the atom across, specific heat up."""

from _f6_06 import FULL, GREY, HEAT, INK, SOURCE, dot, figure, page, say, tint


K = 0.375
assert all(0.98 * K <= round(h * a, 4) < 1.022 * K for name, (h, a) in HEAT.items() if name != "platinum")   # its printed numbers give 0.350, see the notes
PLACE = {"bismuth": (0.0, 0.62, "center"), "lead": (-0.1, -0.42, "center"), "gold": (-0.55, 0.42, "center"), "platinum": (-0.1, -0.4, "center"),
         "tin": (0.2, 0.22, "right"), "silver": (-0.2, -0.24, "left"), "sulfur": (0.25, 0.1, "right"), "cobalt": (0.25, 0.1, "right"),
         "iron": (0.9, 0.95, "right"), "nickel": (0.95, 0.75, "right"), "copper": (1.05, 0.6, "right"), "zinc": (-0.75, -0.45, "left"), "tellurium": (-0.75, -0.75, "left")}


@figure("f6-06-thirteen-products", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A graph. Across: the weight of the atom with oxygen as 1, from 0 to 14. Up: the specific heat with water as 1, from 0 "
            "to 0.2. Thirteen dots lie close to one falling curve: sulfur at 2.0 and 0.188, cobalt, iron, nickel, copper, zinc "
            "and tellurium near 4 and 0.09, silver, tin, platinum, gold, lead and bismuth at 13.3 and 0.029.")
def thirteen_products(c):
    page(c, FULL, 3.2)
    X = lambda a: 1.35 + 0.83 * a
    Y = lambda h: 1.2 + 31.5 * h
    for h in range(0, 21, 5):
        c.segment((X(0), Y(h / 100)), (X(14), Y(h / 100)), color=tint(GREY, 0.75), width=0.6)
        say(c, X(0) - 0.15, Y(h / 100), f"{h / 100:.2f}" if h else "0", pos="left", color=GREY)
    for a in range(0, 15, 2):
        c.segment((X(a), Y(0) - 0.08), (X(a), Y(0)), color=GREY, width=0.9)
        say(c, X(a), Y(0) - 0.38, str(a), color=GREY)
    c.path([(X(0), Y(0.208)), (X(0), Y(0)), (X(14) + 0.2, Y(0))], color=GREY, width=1.2)
    c.path([(X(k / 20), Y(K / (k / 20))) for k in range(37, 281)], color=INK, width=1.3)
    for name, (h, a) in HEAT.items():
        x, y = X(a), Y(h)
        dx, dy, pos = PLACE[name]
        if name in ("iron", "nickel", "copper", "zinc", "tellurium", "bismuth"):
            c.segment((x, y), (x + dx * 0.93, y + dy * (0.75 if name == "bismuth" else 0.97)), color=GREY, width=0.6)
        say(c, x + dx * 1.04, y + dy, name, pos=pos)
        dot(c, x, y, r=0.09)
    say(c, X(7), 0.3, "weight of the atom, oxygen = 1", color=GREY)
    say(c, X(0) + 0.15, Y(0.205) + 0.35, "specific heat, water = 1", pos="right", color=GREY)
    say(c, X(8.2), Y(0.125), "on the curve the product is 0.375", pos="right", color=INK)
