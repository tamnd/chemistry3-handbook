"""T4, Chapter 13: four changes beside all the electricity of the world"""

from _t4_13 import figure, FIRE, FULL, GREEN, HEAT_LIME, page, POWER, rect, tint, words, WORLD

H = 2.75


@figure("t4-13-world-in-terawatt-hours", size=(FULL, H), kind="drawing",
        alt="A large field stands for 30,850 terawatt hours, all electricity of the world in 2024. Beside it, to the same scale, four blocks: ammonia 2130, methanol 920, lime 370 and ethene 320 terawatt hours.")
def f(c):
    page(c, FULL, H)
    k = 0.00185
    W, H1 = 9.0, WORLD * k / 9.0
    y0 = 0.45
    rect(c, 0.25, y0, 0.25 + W, y0 + H1, colour=POWER, width=1.4, fill=tint(POWER, 0.85))
    words(c, 0.25 + W / 2, y0 + H1 / 2, ["all electricity of the world in 2024", "30,850 TWh"])
    y, side = y0, 1.7
    for name, v in (("ammonia", 240 * GREEN), ("methanol", 97 * 9.44), ("lime", 424 * HEAT_LIME / 3.6), ("ethene", 234 * 1.356)):
        h = v * k / side
        rect(c, 9.55, y, 9.55 + side, y + h, colour=FIRE, width=1.0, fill=tint(FIRE, 0.5))
        words(c, 11.4, y + h / 2, f"{name} {round(v, -1):.0f}", pos="right")
        y += h + 0.14
    words(c, 9.55, y + 0.55, ["four changes,", "in TWh a year"], pos="right", colour=FIRE)
