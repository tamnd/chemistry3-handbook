"""T4, Preface, fig:t4-one-tonne. The box "One tonne of ..." and the five questions that fill it."""

from _t4_00 import AMMONIA, ENERGY, FULL, GONE, GREY, MASS, NH3, figure, molar, page, tonne, words

H = 2.35
BURNED = 7 / 16 * molar("CH4") / NH3             # tonnes of methane for a tonne of ammonia: 7 CH4 for 16 NH3
WATER = 10 / 16 * molar("H2O") / NH3
AIR = (8 / 16 * molar("N2") / NH3, 2 / 16 * molar("O2") / NH3)
assert (round(BURNED, 2), round(WATER, 2), round(AIR[0], 2), round(AIR[1], 2)) == (0.41, 0.66, 0.82, 0.23)
assert abs(BURNED + WATER + sum(AIR) - AMMONIA["co2"] - 1) < 1e-3   # what goes in comes out


@figure("t4-00-one-tonne", size=(FULL, H), kind="drawing",
        alt="The box of one tonne of ammonia, computed from the equation. In: methane 0.41 tonnes with 20.6 gigajoules, water 0.66 tonnes, nitrogen and oxygen of the air 1.06 tonnes. Out: carbon dioxide 1.13 tonnes. "
            "Lines go from the box to five questions: What goes in? How much energy is in it? Does it add up? What comes out that nobody ordered? Who says so?")
def way(c):
    page(c, FULL, H)
    top, row = 5.55, 0.56
    tonne(c, 3.75, top, "ammonia", goes_in=[("methane", f"{BURNED:.2f} t"), ("energy of the methane", f"{AMMONIA['methane']:.1f} GJ"), ("water", f"{WATER:.2f} t"), ("air", f"{sum(AIR):.2f} t")],
          out=[("carbon dioxide", f"{AMMONIA['co2']:.2f} t")], source="computed, from the equation", w=7.1, row=row)
    ys = [top - 0.62 - row * (k + 0.6) for k in range(6)]
    for y, to, ink, say in ((ys[0], 5.0, MASS, "What goes in?"), (ys[1], 4.0, ENERGY, "How much energy is in it?"), (ys[3], 3.0, MASS, "Does it add up?"),
                            (ys[4], 2.0, GONE, "What comes out that nobody ordered?"), (ys[5], 1.0, GREY, "Who says so?")):
        c.path([(7.4, y), (7.75, y), (8.05, to), (8.3, to)], color=ink, width=1.0)
        words(c, 8.4, to, say, pos="right", colour=ink)
