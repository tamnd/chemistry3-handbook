"""T4, Chapter 13: megawatt hours for a tonne of five products"""

from _t4_13 import BACK, bar, ENERGY, figure, FULL, GREEN, HEAT_LIME, page, POWER, tonne, words

H = 2.35


@figure("t4-13-current-for-a-tonne", size=(FULL, H), kind="graph",
        alt="Bars of electricity for one tonne: quicklime 0.88 megawatt hours and ethene 1.36, both for heat; chlorine 2.8, ammonia 8.9 and methanol 9.4, where a molecule is taken apart.")
def f(c):
    page(c, FULL, H)
    data = (("quicklime", HEAT_LIME / 3.6, ENERGY), ("ethene", 1.36, ENERGY), ("chlorine", 2.82, POWER), ("ammonia", GREEN, POWER), ("methanol", 9.44, POWER))
    x0, k = 2.3, 1.0
    for v in (0, 2, 4, 6, 8, 10):
        c.segment((x0 + k * v, 1.1), (x0 + k * v, 5.55), color="light", width=0.7, layer=BACK)
        words(c, x0 + k * v, 0.8, str(v))
    c.segment((x0, 1.1), (x0, 5.55), width=1.0)
    for i, (name, v, ink) in enumerate(data):
        y = 5.1 - 0.85 * i
        words(c, x0 - 0.12, y, name, pos="left")
        bar(c, x0, y - 0.27, x0 + k * v, y + 0.27, ink)
        words(c, x0 + k * v + 0.1, y, f"{v:.1f}" if v > 1.5 else f"{v:.2f}", pos="right")
    words(c, x0 + 5, 0.3, "MWh of electricity for a tonne")
    bar(c, 8.2, 4.75, 8.5, 5.05, ENERGY)
    words(c, 8.65, 4.9, "gives heat", pos="right")
    bar(c, 8.2, 4.2, 8.5, 4.5, POWER)
    words(c, 8.65, 4.35, "takes a molecule apart", pos="right")
