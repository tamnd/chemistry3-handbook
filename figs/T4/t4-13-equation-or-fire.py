"""T4, Chapter 13: the carbon dioxide of six products, split"""

from _t4_13 import BACK, bar, EQUATION, figure, FIRE, FULL, MARK, page, SPLIT, tonne, words, works

H = 2.75


@figure("t4-13-equation-or-fire", size=(FULL, H), kind="graph",
        alt="Six bars for one tonne of each product, split into carbon dioxide from the equation and from the fire: cement 0.56 and 0.37 tonnes, quicklime 0.78 and 0.21, ammonia 1.13 and 0.41, ethene 0 and 1.0 to 1.6, sulfuric acid 0, chlorine 0 at the works.")
def f(c):
    page(c, FULL, H)
    names = (("cement", "cement"), ("quicklime", "lime"), ("ammonia", "ammonia"), ("ethene", "ethene"), ("sulfuric acid", "sulfuric acid"), ("chlorine", "chlorine"))
    x0, k = 2.5, 5.6

    for v in (0, 0.5, 1, 1.5):
        c.segment((x0 + k * v, 2.85), (x0 + k * v, 6.0), color="light", width=0.7, layer=BACK)
        c.segment((x0 + k * v, 1.15), (x0 + k * v, 1.28), width=1.0)
        words(c, x0 + k * v, 0.85, f"{v:g}")
    c.segment((x0, 1.15), (x0, 6.0), width=1.0)
    c.segment((x0, 1.15), (x0 + 1.75 * k, 1.15), width=1.0)
    words(c, x0 + 0.75 * k, 0.4, "t of carbon dioxide for a tonne of product")
    for i, (name, key) in enumerate(names):
        y = 5.6 - 0.8 * i
        a, b = SPLIT[key]
        words(c, x0 - 0.12, y, name, pos="left")
        if a:
            bar(c, x0, y - 0.25, x0 + k * a, y + 0.25, EQUATION)
            words(c, x0 + k * a / 2, y, f"{a:.2f}" if key != "lime" else "0.78")
        if b:
            bar(c, x0 + k * a, y - 0.25, x0 + k * (a + b), y + 0.25, FIRE)
            words(c, x0 + k * (a + b / 2), y, f"{b:.2f}" if key != "ethene" else "1.0 to 1.6")
        if key == "sulfuric acid":
            words(c, x0 + 0.15, y, "0, and it gives heat away", pos="right")
        if key == "chlorine":
            words(c, x0 + 0.15, y, "0 at the works; it takes 2820 kWh from a power station", pos="right")
    c.segment((x0 + k, 3.2), (x0 + 1.6 * k, 3.2), width=1.2, layer=MARK)
    for v in (1.0, 1.6):
        c.segment((x0 + k * v, 3.1), (x0 + k * v, 3.3), width=1.2, layer=MARK)
    bar(c, 3.2, 6.45, 3.55, 6.75, EQUATION)
    words(c, 3.7, 6.6, "from the equation", pos="right")
    bar(c, 7.4, 6.45, 7.75, 6.75, FIRE)
    words(c, 7.9, 6.6, "from the fire", pos="right")
