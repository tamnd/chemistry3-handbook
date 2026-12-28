"""T4, Chapter 5: the plant for nitric acid as a flow sheet"""

from _t4_05 import arrow, molar, BROWN, ENERGY, figure, FULL, GONE, GREY, MASS, NITROGEN, page, ROUND, says, tint, tonne, unit, water, words

H = 3.55


@figure("t4-05-acid-line", size=(FULL, H), kind="apparatus",
        alt="A flow sheet. Ammonia and air go to the net, the gas with nitrogen monoxide goes to a cooler that makes steam, and the brown gas goes into a tower with water from above. Nitrogen monoxide goes round in the tower. Acid leaves at the foot, is cleaned with air, and the tail gas leaves at the top. A box says: one tonne of nitric acid takes 0.27 tonnes of ammonia and 1.02 tonnes of oxygen, and 0.29 tonnes of water come out with it.")
def f(c):
    page(c, FULL, H)
    net = unit(c, 2.9, 6.6, "net", 1.9, 1.0, ENERGY, True)
    cool = unit(c, 6.0, 6.6, "cooler", 1.9, 1.0)
    c.rounded_rect(8.4, 4.3, 10.2, 8.2, 0.2, color="ink", width=1.2, fill=tint(NITROGEN, 0.9))
    for k in range(1, 5):
        c.segment((8.4, 4.3 + 0.78 * k), (10.2, 4.3 + 0.78 * k), color=GREY, width=0.8)
    words(c, 9.3, 4.69, "tower")
    air = unit(c, 9.3, 2.6, ["clean", "with air"], 1.9, 1.1)
    arrow(c, [(0.3, 6.6), (1.9, 6.6)])
    words(c, 0.2, 7.35, ["ammonia", "and air"], pos="right", colour=MASS)
    arrow(c, [(3.85, 6.6), (5.0, 6.6)])
    words(c, 4.42, 6.95, "NO", colour=MASS)
    arrow(c, [(6.95, 6.6), (8.35, 6.6)])
    words(c, 7.65, 6.95, r"$\mathrm{NO_2}$", colour=BROWN)
    arrow(c, [(6.0, 7.15), (6.0, 8.2)], "energy")
    words(c, 5.8, 7.9, "steam", pos="left", colour=ENERGY)
    arrow(c, [(11.9, 7.8), (10.25, 7.8)])
    words(c, 11.95, 7.8, "water", pos="right", colour=MASS)
    arrow(c, [(9.3, 8.25), (9.3, 8.95)], "gone")
    words(c, 9.55, 8.7, "tail gas", pos="right", colour=GONE)
    arrow(c, [(10.25, 5.2), (11.3, 5.2), (11.3, 7.0), (10.25, 7.0)], "round")
    words(c, 11.45, 6.1, ["NO goes", "round"], pos="right", colour=ROUND)
    arrow(c, [(9.0, 4.25), (9.0, 3.2)])
    arrow(c, [(9.75, 3.2), (9.75, 4.25)], "round")
    arrow(c, [(10.3, 2.6), (11.9, 2.6)])
    words(c, 11.95, 2.6, "acid", pos="right", colour=MASS)
    arrow(c, [(7.2, 2.6), (8.3, 2.6)])
    words(c, 7.7, 2.95, "air", colour=MASS)
    assert (round(molar("NH3") / molar("HNO3"), 2), round(2 * molar("O2") / molar("HNO3"), 2), round(molar("H2O") / molar("HNO3"), 2)) == (0.27, 1.02, 0.29)
    tonne(c, 3.0, 4.7, "nitric acid", [("ammonia", "0.27 t"), ("oxygen", "1.02 t")], [("water", "0.29 t")], source="computed from the equation", w=5.5)
    says(c, 13.3, 1.3, "drawn as an idea, without sizes")
