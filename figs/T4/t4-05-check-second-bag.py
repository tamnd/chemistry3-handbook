"""T4, Chapter 5: what each bag of nitrogen brings on the model field"""

from _t4_05 import bag, figure, FULL, harvest, LEAF, page, plot, rect, says, tint, words

H = 2.6


@figure("t4-05-check-second-bag", size=(FULL, H), kind="graph", aspect="auto",
        alt="Four bars. The first bag of 50 kg of nitrogen brings 29 kg more in the harvest, the second 20, the third 13 and the fourth 9.")
def f(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.7, 12.6, 5.6), (0, 200), (0, 35), (0, 50, 100, 150, 200), (0, 10, 20, 30), "fertilizer, kg of nitrogen per hectare", "more nitrogen in the harvest, kg")
    for k in range(4):
        gain = harvest(50 * k + 50) - harvest(50 * k)
        assert round(gain) == (29, 20, 13, 9)[k]
        rect(c, *at(50 * k + 4, 0), *at(50 * k + 46, gain), colour=LEAF, width=1.0, fill=tint(LEAF, 0.5))
        words(c, *at(50 * k + 25, gain + 2.4), f"{gain:.0f} kg", colour=LEAF)
        words(c, *at(50 * k + 25, 3), ["first bag", "second bag", "third bag", "fourth bag"][k])
    says(c, 13.3, 0.3, "model with our round numbers")
