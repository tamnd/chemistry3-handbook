"""T4, Chapter 13: a warm cup in one bowl after the other, and in one bowl"""

from _t4_13 import arrow, BACK, ENERGY, figure, FILL, FULL, MASS, page, tint, WATER, words

H = 2.75


@figure("t4-13-lab-two-customers", size=(FULL, H), kind="apparatus",
        alt="On the left a thin cup of warm water stands in bowl A with 200 mL of cold water. An arrow shows that the same cup then goes to bowl B with 200 mL of fresh cold water. On the right a cup of warm water stands in bowl C with 400 mL of cold water.")
def f(c):
    page(c, FULL, H)
    def bowl(x, half, level, warm):
        y0, top = 1.6, 4.3
        slope = 0.35
        inner = lambda y: half - slope + slope * (y - y0) / (top - y0)
        c.polygon([(x - inner(y0), y0), (x + inner(y0), y0), (x + inner(level), level), (x - inner(level), level)], fill=tint(WATER, 0.6), color=None, layer=BACK)
        c.path([(x - half, top), (x - inner(y0), y0), (x + inner(y0), y0), (x + half, top)], color="ink", width=1.8)
        c.polygon([(x - 0.42, y0 + 0.12), (x + 0.42, y0 + 0.12), (x + 0.5, level - 0.1), (x - 0.5, level - 0.1)], fill=tint(ENERGY, warm), color=None, layer=FILL)
        c.path([(x - 0.6, 4.75), (x - 0.42, y0 + 0.12), (x + 0.42, y0 + 0.12), (x + 0.6, 4.75)], color="ink", width=1.2)

    bowl(2.0, 1.5, 3.4, 0.5)
    bowl(5.6, 1.5, 3.4, 0.72)
    bowl(11.0, 2.0, 3.55, 0.5)
    arrow(c, [(2.75, 5.0), (3.8, 5.45), (4.85, 5.0)], width=1.6)
    words(c, 3.8, 5.85, "the same cup")
    words(c, 2.0, 0.95, ["bowl A", "200 mL, cold"])
    words(c, 5.6, 0.95, ["bowl B", "200 mL, cold"])
    words(c, 11.0, 0.95, ["bowl C", "400 mL, cold"])
    c.segment((7.9, 0.6), (7.9, 6.7), color="light", width=1.0)
    words(c, 3.8, 6.65, "one after the other", colour=MASS)
    words(c, 11.0, 6.65, "both at once", colour=MASS)
