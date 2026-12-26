"""B2, Chapter 3: six phosphates in order, the list with a gap, three coins, and the coin on the map of the volume."""

from _b2_03 import FULL, GIBBS, GREY, HEAT, INK, NARROW, PHOSPHATE, PRICES, RIGHT, Plot, adp, atp, figure, near, page, rect, tint, words
from _b2_map import HEIGHT, WIDTH, Map

SIX = ("phosphoenolpyruvate", "1,3-bisphosphoglycerate", "phosphocreatine", "ATP", "glucose 6-phosphate", "glycerol 3-phosphate")
for _name, _v in zip(SIX, (61.9, 49.4, 43.1, 30.5, 13.8, 9.2), strict=True):
    near(-PRICES[_name], _v, 1)


@figure("b2-03-price-list", size=(FULL, 3.3), kind="graph",
        alt="An upright line from 0 to 70 kilojoules for one mole. Phosphoenolpyruvate stands at 61.9, 1,3-bisphosphoglycerate at 49.4, phosphocreatine at 43.1, ATP at 30.5, glucose "
            "6-phosphate at 13.8 and glycerol 3-phosphate at 9.2. Arrows lead from the upper three to ATP and from ATP to the lower two.")
def prices(c):
    page(c, FULL, 3.3)
    p = Plot(c, (1.4, 0.45, 12.9, 7.55), (0, 10), (0, 70))
    p.axes((), range(0, 71, 10), "", "length of the fall with water, kJ/mol", bottom=False)
    p.level(0, color=INK, dash="solid", width=0.8)
    for name in SIX:
        v, ink = -PRICES[name], PHOSPHATE if name == "ATP" else INK
        low = name.startswith("gl")
        a, b = (6.2, 7.6) if low else (0.25, 1.65)
        if name == "ATP":
            a, b = 3.6, 5.0
        c.segment(p.at(a, v), p.at(b, v), color=ink, width=2.6)
        words(c, p.u(b) + 0.15, p.v(v), f"{name}  {v:g}", ink, pos="right")
    c.arrow(p.at(2.6, 41.0), p.at(3.8, 31.8), color=GIBBS, width=1.6)
    c.arrow(p.at(5.0, 28.6), p.at(6.3, 15.2), color=GIBBS, width=1.6)
    words(c, p.u(3.35), p.v(37.3), "can fill ADP", GIBBS, pos="right")
    words(c, p.u(5.8), p.v(23.5), "can be filled by ATP", GIBBS, pos="right")


@figure("b2-03-problem-list-with-a-gap", size=(NARROW, 2.7), kind="graph",
        alt="A list with the largest fall on top. Phosphoenolpyruvate minus 61.9, 1,3-bisphosphoglycerate minus 49.4, a free box P, ATP minus 30.5, a free box Q, glucose 6-phosphate "
            "minus 13.8, glycerol 3-phosphate minus 9.2.")
def gap(c):
    page(c, NARROW, 2.7)
    rows = [SIX[0], SIX[1], "P", "ATP", "Q", SIX[4], SIX[5]]
    words(c, 8.6, 6.4, "with water, kJ/mol", GREY, pos="center")
    for k, name in enumerate(rows):
        y = 5.75 - 0.82 * k
        free = len(name) == 1
        c.rounded_rect(0.9, y - 0.32, 6.4, y + 0.32, 0.1, fill="white" if free else tint(PHOSPHATE if name == "ATP" else GREY, 0.88),
                       color=HEAT if free else PHOSPHATE if name == "ATP" else GREY, width=1.3 if free else 0.8, dash="dashed" if free else "solid")
        words(c, 3.65, y, f"box {name}" if free else name, HEAT if free else INK)
        words(c, 8.6, y, "?" if free else f"$-${-PRICES[name]:g}", HEAT if free else INK)
    assert PRICES[SIX[1]] < PRICES["acetyl phosphate"] < PRICES["ATP"] < PRICES["glucose 1-phosphate"] < PRICES[SIX[4]]
    c.arrow((11.2, 5.9), (11.2, 0.7), color=GIBBS, width=1.5)
    words(c, 11.0, 3.3, "down", GIBBS, pos="left")


@figure("b2-03-why-the-middle", size=(FULL, 2.7), kind="graph",
        alt="Three coins as bars: 80, 30.5 and 10 kilojoules for one mole. A line at 13.8 is what a phosphate on glucose costs. Of the first coin 66 become heat, of the second 16.7, "
            "and the third one does not reach the line.")
def coins(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.4, 0.95, 12.9, 5.9), (0, 3), (0, 90))
    p.axes((), range(0, 91, 15), "", "kJ/mol", bottom=False)
    p.level(0, color=INK, dash="solid", width=0.8)
    need = -PRICES["glucose 6-phosphate"]
    for k, (coin, said) in enumerate(((80.0, "too large, invented"), (-PRICES["ATP"], "ATP"), (10.0, "too small, invented"))):
        u, w = p.u(k + 0.3), 0.6
        kept = min(coin, need)
        rect(c, u - w, p.v(0), u + w, p.v(kept), tint(PHOSPHATE, 0.55), PHOSPHATE, 0.9)
        if coin > need:
            rect(c, u - w, p.v(kept), u + w, p.v(coin), tint(HEAT, 0.8), HEAT, 0.9)
            words(c, u, p.v((kept + coin) / 2), f"{coin - need:.0f}" if coin == 80 else f"{coin - need:.1f}", HEAT)
            words(c, u + w + 0.12, p.v((kept + coin) / 2), "heat", HEAT, pos="right")
        words(c, u, p.v(coin) + (0.25 if coin > need else -0.3), f"{coin:g}")
        words(c, u, 0.5, said, PHOSPHATE if k == 1 else GREY)
    near(80 - need, 66, 0)
    p.level(need, color=RIGHT, width=1.2)
    words(c, 12.9, p.v(need) + 0.27, "a phosphate on glucose: 13.8", RIGHT, pos="left")
    words(c, 12.9, p.v(10) + 1.25, "not enough", HEAT, pos="left")


@figure("b2-03-map-the-coin", size=(WIDTH, HEIGHT), kind="map",
        alt="The map of the volume. Signs of ATP stand beside the streets where it is made: glycolysis, the citric acid cycle and the ATP synthase. Signs of ADP stand where ATP is "
            "used: at the start of glycolysis, at the store of glycogen, at urea, at the fatty acids, on the way back to sugar and in the leaf.")
def the_map(c):
    page(c, WIDTH, HEIGHT)
    m = Map(c, seen=(1,))
    for street, part, at, off in (("glycolysis", 1, 0.45, -0.32), ("circle", 0, 0.45, 0.32), ("synthase", 1, 0.4, 0.32)):
        m.mark(street, "atp", part, at, off)
    for street, part, at, off in (("glycolysis", 0, 0.5, -0.32), ("store", 0, 0.5, 0.32), ("nitrogen", 0, 0.5, 0.32), ("fats", 0, 0.45, 0.32), ("calvin", 0, 0.3, -0.3),
                                  ("back", 0, 0.5, -0.32)):
        m.mark(street, "adp", part, at, off)
    atp(c, 3.2, 0.92, 0.2, "")
    words(c, 3.5, 0.88, "ATP is made", PHOSPHATE, pos="right")
    adp(c, 3.2, 0.4, 0.2, "")
    words(c, 3.5, 0.36, "ATP is used", PHOSPHATE, pos="right")
