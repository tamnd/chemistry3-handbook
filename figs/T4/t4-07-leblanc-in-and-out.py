"""T4, Chapter 7: the masses for one tonne of soda ash by the way of Leblanc."""

from _t4_07 import band, ENERGY, GONE, GREY, MASS, molar, page, panel, SALT_INK, says, SODA_INK, tint, words, WRONG

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-07-leblanc-in-and-out", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Bands whose width is a mass. In: salt 1.10, sulfuric acid 0.93, coal as carbon 0.23, limestone 0.94 tonnes. Out: soda ash 1.00, hydrogen chloride 0.69, calcium sulfide 0.68, carbon dioxide 0.83 tonnes. Hydrogen chloride and calcium sulfide are dark.")
def f(c):
    page(c, FULL, H)
    soda = molar("Na2CO3")
    come = [("salt", 2 * molar("NaCl") / soda, SALT_INK), ("sulfuric acid", molar("H2SO4") / soda, GONE), ("carbon of the coal", 2 * molar("C") / soda, GREY), ("limestone", molar("CaCO3") / soda, MASS)]
    go = [("soda ash", 1.0, SODA_INK), ("hydrogen chloride", 2 * molar("HCl") / soda, "#1F2937"), ("calcium sulfide", molar("CaS") / soda, "#1F2937"), ("carbon dioxide", 2 * molar("CO2") / soda, GREY)]
    total = sum(m for _, m, _ in come)
    assert abs(total - sum(m for _, m, _ in go)) < 0.01
    scale = 1.05
    for side, rows in (("in", come), ("out", go)):
        inner, outer = 3.3 + total * scale / 2, 3.3 + total * scale / 2 + 0.6
        for name, mass, ink in rows:
            wide = mass * scale
            a, b = outer - wide / 2, inner - wide / 2
            if side == "in":
                band(c, (3.7, a), (6.2, b), wide, ink)
                words(c, 1.85, a, f"{name} {mass:.2f}")
            else:
                band(c, (7.2, b), (9.7, a), wide, ink, k=0.25 if ink == "#1F2937" else 0.45)
                words(c, 11.55, a, f"{name} {mass:.2f}")
            inner -= wide
            outer -= wide + 0.4
    panel(c, 6.2, 3.3 - total * scale / 2 - 0.1, 7.2, 3.3 + total * scale / 2 + 0.1, GREY, 0.85)
    words(c, 6.7, 3.3, ["two", "steps"])
    words(c, 1.85, 6.2, "in, tonnes", colour=MASS)
    words(c, 11.55, 6.2, "out, tonnes", colour=GONE)
    says(c, 13.3, 0.35, "computed for 1 t of soda ash")
