"""T1, Chapter 9, Section 4. The flame as a box without a way out for heat."""

from _t1_09 import ENERGY, FULL, GREY, MASS, SMOKE, arrow, cross, figure, flame, page, rect, tint, words

H = 2.2


@figure("t1-09-heat-has-nowhere-to-go", size=(FULL, H), kind="drawing",
        alt="A box with a flame inside it. Fuel and air come in at 25 degrees Celsius, and smoke leaves with an unknown temperature. The wavy red arrow for heat at the bottom is crossed out. All 802 kilojoules for one mole of methane stay in the smoke.")
def way(c):
    page(c, FULL, H)
    rect(c, 4.9, 1.9, 8.6, 4.5, width=1.3, fill=tint("#F59F00", 0.85))
    c.rounded_rect(4.65, 1.65, 8.85, 4.75, 0.1, width=1.3)
    for k in (-0.55, 0, 0.55):
        flame(c, 6.75 + k, 2.15, 0.55)
    words(c, 6.75, 4.05, "802 kJ are made here")
    arrow(c, [(2.2, 3.2), (4.55, 3.2)], "mass")
    words(c, 3.2, 3.75, ["fuel and air", "25 °C"], colour=MASS)
    arrow(c, [(8.95, 3.2), (12.2, 3.2)], "gone")
    words(c, 10.9, 3.75, ["all 802 kJ", "leave in the smoke"], colour=SMOKE)
    words(c, 10.9, 2.75, "how hot is it?", colour=ENERGY)
    arrow(c, [(6.75, 1.5), (6.75, 0.35)], "energy", width=1.8)
    cross(c, 6.35, 0.55, 7.15, 1.35)
    words(c, 7.4, 0.9, "no way out for heat", pos="right", colour=GREY)
