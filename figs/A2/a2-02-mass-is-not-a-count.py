"""A2, Chapter 2, fig:mas-not-a-count. The mass of an isotope less its mass number, in thousandths of u."""

from _a2_02 import FULL, GREY, STRUT, exact, figure, page, tint

ROWS = (("H", 1), ("C", 12), ("N", 14), ("O", 16), ("F", 19), ("S", 32), ("Cl", 35))
UP, DOWN = "#475569", "#94A3B8"


@figure("a2-02-mass-is-not-a-count", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Bars up and down from a zero line for seven isotopes, in thousandths of u. Hydrogen 1 is 7.8 above. Carbon 12 is exactly "
            "zero. Nitrogen 14 is 3.1 above. Oxygen 16 is 5.1 below, fluorine 19 is 1.6 below, sulfur 32 is 27.9 below and chlorine "
            "35 is 31.1 below.")
def rests(c):
    page(c, FULL, 3.0)
    y0, k = 5.75, 0.155
    for v in (10, 0, -10, -20, -30):
        y = y0 + k * v
        c.segment((1.25, y), (13.2, y), color="ink" if v == 0 else GREY, width=0.9 if v == 0 else 0.35)
        c.text((0.7, y), STRUT + (f"$+{v}$" if v > 0 else f"${v}$"), color="mutedtext")
    for j, (el, a) in enumerate(ROWS):
        x = 2.15 + 1.68 * j
        rest = round(1000 * (exact(el) - a), 1)
        if rest:
            c.polygon([(x - 0.38, y0), (x + 0.38, y0), (x + 0.38, y0 + k * rest), (x - 0.38, y0 + k * rest)], color="ink", width=0.7,
                      fill=UP if rest > 0 else DOWN)
        c.text((x, y0 + k * rest + {"H": 0.58, "S": -0.6}.get(el, 0.28 if rest >= 0 else -0.3)), STRUT + (f"$+{rest}$" if rest > 0 else f"${rest}$" if rest else "$0$"))
        c.text((x, y0 + (-0.3 if rest >= 0 else 0.3)), STRUT + f"$^{{{a}}}${el}")
    c.text((0.25, 0.3), STRUT + "mass less mass number, in thousandths of u", pos="right", gap=0, color="mutedtext")
