"""A2, Chapter 7, fig:shi-halogens. The shift of a CH3 group against the electronegativity of its neighbour. Shifts from the
table of the section, electronegativities on the scale of Pauling."""

from _a2_07 import ALIEN, FULL, GREY, PROTON, STRUT, axes, figure, np, page

HALOGENS = {"I": (2.66, 2.2), "Br": (2.96, 2.7), "Cl": (3.16, 3.0), "F": (3.98, 4.3)}
OTHERS = {"C": (2.55, 0.8), "O": (3.44, 3.3)}


@figure("a2-07-halogens-in-a-row", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of the shift of a CH3 group against the electronegativity of the atom beside it. The points of iodine, bromine, chlorine "
            "and fluorine lie on a straight line from 2.2 to 4.3 ppm. Carbon at 0.8 lies far below the line and oxygen at 3.3 a little below.")
def halogens(c):
    page(c, FULL, 3.0)
    a, b = np.polyfit(*np.array(list(HALOGENS.values())).T, 1)
    assert abs(a - 1.585) < 1e-3 and abs(b + 2.007) < 1e-3
    assert all(abs(a * x + b - y) < 0.05 for x, y in HALOGENS.values())
    at = axes(c, (1.3, 12.9, 1.25, 7.0), (2.4, 4.1), (0, 5), (2.5, 3, 3.5, 4), range(6), "electronegativity of the neighbour",
              "shift of the CH$_{3}$ in ppm", xdigits=1)
    c.segment(at(2.45, a * 2.45 + b), at(4.05, a * 4.05 + b), color=GREY, width=1.0, dash="dashed")
    for name, (x, y) in {**HALOGENS, **OTHERS}.items():
        on = name in HALOGENS
        ink = PROTON if on else ALIEN
        c.circle(at(x, y), 0.12, color=ink, fill=ink if on else "white", width=1.6)
        px, py = at(x, y)
        c.text((px + (0.0 if on else 0.5), py + (0.42 if on else 0 if name == "C" else -0.35)), STRUT + name, color=ink)
        if not on:
            c.segment((px, py + 0.15), at(x, a * x + b), color=ALIEN, width=0.7, dash="dotted")
