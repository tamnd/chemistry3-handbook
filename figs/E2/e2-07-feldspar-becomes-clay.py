"""E2, Chapter 7: where the atoms of two units of sodium feldspar go."""

from _e2_07 import AIR, BLUE, CLAY, FINE, FULL, INK, WATER, bead, figure, gas, page, tint, words

H = 3.05
SI, AL = "#64748B", "#9333EA"


def ball(c, x, y, name, color, r=0.27):
    c.circle((x, y), r, color=color, fill=tint(color, 0.6), width=1.0)
    words(c, x, y, name, size=FINE)


@figure("e2-07-feldspar-becomes-clay", size=(FULL, H), kind="drawing",
        alt="Left a block of feldspar with 2 sodium, 2 aluminium and 6 silicon as balls. Above, 2 carbon dioxide and 11 water come in with an arrow. Right above a block of clay with 2 aluminium and 2 silicon. Right below water with 2 sodium ions, 2 hydrogencarbonate ions and 4 silicon as dissolved silica.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 1.7, 3.9, 5.3, 0.12, color=INK, fill="#EFE3DC", width=1.3)
    words(c, 2.05, 5.75, "feldspar, a part of granite")
    for k in range(6):
        ball(c, 0.75 + 0.52 * k, 2.35, "Si", SI, 0.23)
    for x in (1.45, 2.65):
        ball(c, x, 3.45, "Al", AL)
        bead(c, x, 4.55, "Na")
    words(c, 2.05, 1.3, r"$\mathsf{2\,NaAlSi_3O_8}$")
    for x, a in ((4.35, 65), (4.95, 115)):
        gas(c, x, 6.75, r=0.15, turn=a)
    gas(c, 5.75, 6.7, "H2O", r=0.17)
    words(c, 6.15, 6.75, "11 water", WATER, pos="right")
    words(c, 4.05, 7.4, "2 CO₂ from the air of the soil", AIR, pos="right")
    c.arrow((5.2, 6.25), (5.2, 4.1), color=AIR, width=1.8)
    c.arrow((4.2, 3.5), (6.6, 5.0), width=2.2)
    c.arrow((4.2, 3.3), (6.6, 1.9), color=WATER, width=2.2)
    words(c, 5.75, 4.0, "stays", pos="right")
    words(c, 5.6, 1.95, "goes", WATER, pos="left")
    c.rounded_rect(6.85, 4.1, 10.2, 5.95, 0.12, color=INK, fill=tint(CLAY, 0.6), width=1.3)
    for k in range(2):
        ball(c, 7.5 + 0.6 * k, 5.02, "Al", AL)
        ball(c, 8.95 + 0.6 * k, 5.02, "Si", SI, 0.23)
    words(c, 10.4, 5.3, "clay, solid", pos="right")
    words(c, 10.4, 4.75, r"$\mathsf{Al_2Si_2O_5(OH)_4}$", pos="right")
    c.rounded_rect(6.85, 0.6, 10.2, 3.4, 0.12, color=WATER, fill=tint(BLUE, 0.6), width=1.3)
    for k in range(2):
        bead(c, 7.32 + 0.74 * k, 2.85, "Na")
        gas(c, 8.93 + 0.79 * k, 2.85, "HCO3-", r=0.13)
    for k in range(4):
        ball(c, 7.55 + 0.68 * k, 1.35, "Si", SI, 0.23)
    words(c, 10.4, 2.85, r"$\mathsf{2\,Na^+}$ and $\mathsf{2\,HCO_3^-}$", WATER, pos="right")
    words(c, 10.4, 1.35, r"$\mathsf{4\,H_4SiO_4}$, silica", WATER, pos="right")
    words(c, 6.7, 0.12, "Oxygen and hydrogen are not drawn in the solids.", "muted", size=FINE)
