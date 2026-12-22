"""F3, Chapter 13, fig:con-which-number-pulls. How the result moves when one number is one part in a million too large."""

from _f3_13 import FIRST, FIXED, READ, tint

from chb.figlib import FULL, figure


def constant(volume, cell_edge, mass, molar_mass):
    return 8 * volume * molar_mass / (mass * cell_edge ** 3)


BASE = {k: FIRST[k][0] for k in ("volume", "cell_edge", "mass", "molar_mass")}
PULL = {k: 1e6 * (constant(**(BASE | {k: BASE[k] * (1 + 1e-6)})) / constant(**BASE) - 1) for k in BASE}
PULL["width"] = 1e6 * (constant(**(BASE | {"volume": BASE["volume"] * (1 + 1e-6) ** 3})) / constant(**BASE) - 1)
assert {k: round(v, 3) for k, v in PULL.items()} == {"volume": 1, "cell_edge": -3, "mass": -1, "molar_mass": 1, "width": 3}
ROWS = (("width of the ball", "width"), ("edge of the cell", "cell_edge"), ("mass of the ball", "mass"), ("molar mass", "molar_mass"))


@figure("f3-13-which-number-pulls", size=(FULL, 1.75), kind="graph",
        alt="Four bars on an axis from minus 3 to plus 3 parts in a million. The width of the ball goes to plus 3, the edge of the cell to "
            "minus 3, the mass to minus 1 and the molar mass to plus 1.")
def which_number_pulls(c):
    u, x0 = 1.3, 8.6
    for t in range(-3, 4):
        c.path([(x0 + u * t, 0), (x0 + u * t, 3.1)], color="light", width=0.4)
        c.label((x0 + u * t, 0), f"{t:+d}" if t else "0", pos="below", size="footnotesize", tick=True)
    c.segment((x0 - 3.2 * u, 0), (x0 + 3.2 * u, 0), width=0.8)
    for i, (words, k) in enumerate(ROWS):
        y, v = 2.7 - 0.75 * i, PULL[k]
        colour = FIXED if abs(v) > 2 else READ
        c.polygon([(x0, y - 0.2), (x0 + u * v, y - 0.2), (x0 + u * v, y + 0.2), (x0, y + 0.2)], fill=tint(colour, 0.35), color=colour, width=0.8)
        c.text((0, y), words, pos="right", gap=0)
    c.segment((x0, 0), (x0, 3.1), width=0.8)
    c.text((x0, -0.85), "the result moves by, in parts per million", pos="center")
