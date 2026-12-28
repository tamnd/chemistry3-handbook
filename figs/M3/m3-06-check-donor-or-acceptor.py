"""M3, Chapter 6, fig:jnc-check-donor. Four foreign atoms, the seat of each and the outer electrons of both."""

from _m3_06 import ATOM, ELECTRON, FILL, FULL, dot, figure, math, page, say

ROWS = (("arsenic", "As", 5, "silicon", "Si", 4), ("gallium", "Ga", 3, "silicon", "Si", 4), ("germanium", "Ge", 4, "silicon", "Si", 4),
        ("sulfur", "S", 6, "arsenic in GaAs", "As", 5))


def atom(c, x, y, name, n, fill):
    c.circle((x, y), 0.36, color=ATOM, width=0.9, fill=fill, layer=FILL)
    c.text((x, y), name)
    for i in range(n):
        t = math.pi / 2 + 2 * math.pi * i / n
        dot(c, x + 0.53 * math.cos(t), y + 0.53 * math.sin(t), ELECTRON, r=0.075)


@figure("m3-06-check-donor-or-acceptor", size=(FULL, 3.0), kind="structure",
        alt="Four rows. Each has a foreign atom on the left, an arrow, and the atom whose seat it takes on the right, with the outer electrons as dots. Arsenic with five in a seat of silicon "
            "with four. Gallium with three in a seat of silicon with four. Germanium with four in a seat of silicon with four. Sulfur with six in a seat of arsenic with five.")
def rows(c):
    page(c, FULL, 3.0)
    say(c, 3.4, 7.2, "the foreign atom")
    say(c, 9.3, 7.2, "the seat that it takes")
    for i, (name, sign, n, seat, host, m) in enumerate(ROWS):
        y = 6.1 - 1.62 * i
        atom(c, 4.4, y, sign, n, "#FDE68A")
        atom(c, 8.0, y, host, m, "#E5E7EB")
        c.path([(5.35, y), (7.05, y)], color="ink", width=1.0, arrow="->")
        say(c, 3.5, y + 0.2, name, f"has {n}", pos="left")
        say(c, 8.9, y + 0.2, seat, f"has {m}", pos="right")
