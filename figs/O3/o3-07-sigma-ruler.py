"""O3, Chapter 7, fig:ham-sigma-ruler. The constants of eleven guests on one ruler, meta above and para below."""

from _o3_07 import FULL, META, PARA, PULL, PUSH, figure, formula, page, say, sigma


@figure("o3-07-sigma-ruler", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A ruler from minus 0.8 to 0.9. Above it the meta guests: NH2 minus 0.16, CH3 minus 0.07, OCH3 0.12, F 0.34, Cl 0.37, Br 0.39, "
            "CF3 0.43, CN 0.57, NO2 0.71. Below it the para guests: NH2 minus 0.66, OCH3 minus 0.27, CH3 minus 0.17, F 0.06, Cl and Br 0.23, "
            "CF3 0.54, CN 0.62, NO2 0.78. The guest H stands at 0. To the left a guest pushes, to the right it pulls.")
def sigma_ruler(c):
    page(c, FULL, 2.35)
    x0, x1, y = 0.6, 12.9, 3.25
    at = lambda v: x0 + (x1 - x0) * (v + 0.8) / 1.7
    c.segment((x0, y), (x1, y), color="ink", width=1.2)
    for k in range(-8, 10):
        c.segment((at(k / 10), y - 0.08), (at(k / 10), y + 0.08), color="ink", width=0.7)
    for v in (-0.8, -0.4, 0.4, 0.8):
        c.segment((at(v), y - 0.14), (at(v), y + 0.14), color="ink", width=1.1)
    rows = ("NH2", "OCH3", "CH3", "F", "Cl", "Br", "CF3", "CN", "NO2")
    up = {"NH2": -0.23, "CH3": -0.06, "OCH3": 0.12, "F": 0.27, "Cl": 0.37, "Br": 0.47, "CF3": 0.58, "CN": 0.70, "NO2": 0.82}
    down = {"NH2": -0.66, "OCH3": -0.32, "CH3": -0.14, "F": 0.06, "Cl": 0.19, "Br": 0.29, "CF3": 0.50, "CN": 0.63, "NO2": 0.79}
    for guest in rows:
        for place, spread, s, colour in (("m", up, 1, META), ("p", down, -1, PARA)):
            v = sigma(place, guest)
            c.path([(at(v), y + s * 0.09), (at(v), y + s * 0.5), (at(spread[guest]), y + s * 1.05)], color=colour, width=0.8)
            c.circle((at(v), y), 0.09, fill=colour, color="white", width=0.4)
            say(c, at(spread[guest]), y + s * 1.3, formula(guest))
            say(c, at(spread[guest]), y + s * 1.72, f"${v:.2f}$", colour)
    c.segment((at(0), y - 0.3), (at(0), y + 0.3), color="ink", width=1.8)
    say(c, at(0) + 0.05, y - 0.52, "H, 0", pos="center")
    say(c, x0 - 0.35, y + 1.5, r"\textit{meta}", META, "right")
    say(c, x0 - 0.35, y - 1.5, r"\textit{para}", PARA, "right")
    say(c, x0 - 0.35, y + 0.55, "pushes", PUSH, "right")
    say(c, x1 + 0.35, y + 0.55, "pulls", PULL, "left")
    say(c, (x0 + x1) / 2, 0.45, r"$\sigma$ from the acids in water at 25 °C", "mutedtext")
