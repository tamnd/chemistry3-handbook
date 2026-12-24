"""T1, Chapter 9, Section 7. The wrong idea of a store of heat in the methane, and the two steps with bonds. The heats of single atoms are from P2, Chapter 3."""

from _t1_09 import ENERGY, FULL, GREY, HEIGHT, LOW, SMOKE, WATER, cross, figure, level, page, panel, scale, tint, words

from chb.figlib import particles as pt

H = 2.75


@figure("t1-09-error-heat-is-in-the-fuel", size=(FULL, H), kind="energy-profile",
        alt="Left, crossed out: a methane molecule as a sack full of heat. Right: methane and oxygen stand at 0. To break all bonds takes 2660 kilojoules, up to single atoms. The new bonds of carbon dioxide and water give back 3462 kilojoules, down to minus 802. The difference is the heat of the reaction.")
def way(c):
    page(c, FULL, H)
    atoms = 716.68 + 4 * 217.97 + 4 * 249.17 - HEIGHT["CH4"]
    assert round(atoms) == 2660 and round(atoms + LOW) == 3462
    panel(c, 0.1, 0.1, 4.6, 6.85, "the wrong idea")
    c.circle((2.35, 3.4), 1.45, color=ENERGY, width=1.4, fill=tint(ENERGY, 0.75))
    pt.molecule(c, (2.35, 3.75), "CH4", r=0.36)
    words(c, 2.35, 2.55, "802 kJ inside", colour=ENERGY)
    cross(c, 0.75, 1.75, 3.95, 5.05)
    words(c, 2.35, 0.75, "a store of heat")
    y = scale(1.15, 5.7, -802.3, 2660)
    c.segment((5.0, y(0)), (13.3, y(0)), color=GREY, width=0.6, dash="dashed")
    level(c, 5.1, 7.2, y(0))
    words(c, 6.15, y(0) - 0.32, "CH₄ + 2 O₂")
    level(c, 7.8, 10.4, y(2660))
    words(c, 9.1, y(2660) + 0.32, "single atoms")
    level(c, 11.0, 13.2, y(-802.3), colour=SMOKE)
    words(c, 12.1, y(-802.3) - 0.32, "CO₂ + 2 H₂O", colour=SMOKE)
    c.arrow((6.6, y(0) + 0.08), (8.0, y(2660) - 0.08), color=WATER, width=1.6)
    words(c, 7.15, y(1700), ["break all bonds:", "costs 2660 kJ"], pos="left", colour=WATER)
    c.arrow((10.0, y(2660) - 0.08), (11.5, y(-802.3) + 0.1), color=ENERGY, width=1.6)
    words(c, 10.85, y(1450), ["new bonds:", "give 3462 kJ"], pos="right", colour=ENERGY)
    c.arrow((12.9, y(0)), (12.9, y(-802.3) + 0.06), color=ENERGY, width=1.6)
    words(c, 12.75, y(-380), "802 kJ", pos="left", colour=ENERGY)
