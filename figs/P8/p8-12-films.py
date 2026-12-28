"""P8, Chapter 12: films cut open, and the push between their faces (section 12.3)."""

from _p8_12 import BACK, BLUE, E, EPS, FULL, KT, NA, ORANGE, RED, WATER, arrow, debye, figure, film, math, page, says, sodium, tint, words

PULL = 3.7e-20                               # J, water between two gases


@figure("p8-12-film-cut-open", size=(FULL, 2.6), kind="particles",
        alt="A strip of water from left to right. On its upper and on its lower face stands a row of soap molecules, the round heads in the water and the tails out in the air. Small ions with a plus swim in the water.")
def cut_open(c):
    page(c, FULL, 2.6)
    film(c, 0.2, 10.4, 4.25, 2.25, 26, length=1.05, r=0.16, width=1.2)
    for k in range(17):
        sodium(c, (0.55 + 0.6 * k, 3.25 + 0.55 * math.sin(2.4 * k)), 0.1)
    for y, t in ((6.1, "air"), (0.4, "air")):
        words(c, 5.3, y, t, colour="mutedtext")
    words(c, 10.75, 5.0, "tails, in the air", pos="right")
    words(c, 10.75, 4.15, "heads, in the water", pos="right")
    words(c, 10.75, 3.25, "water", pos="right", colour=BLUE)
    words(c, 10.75, 2.35, "heads", pos="right")
    words(c, 10.75, 1.5, "tails", pos="right")


@figure("p8-12-pressure-in-a-film", size=(FULL, 3.0), kind="graph",
        alt="A graph of the push between the faces in pascal, in steps of ten above and below zero, against the thickness from 0 to 40 nm. The line for 10 mmol/L comes up through 100 Pa at 25 nm. The line for "
            "100 mmol/L stays below zero down to 7 nm and then rises steeply. Below 4 nm a grey band.")
def pressure(c):
    page(c, FULL, 3.0)

    def push_of(h, salt):
        g = math.tanh(E * 0.100 / (4 * KT))
        return 64 * salt * 1000 * NA * KT * g * g * math.exp(-h / debye(salt)) - PULL / (6 * math.pi * (h * 1e-9) ** 3)

    def meets(salt):
        """The largest gap at which the push is 100 Pa."""
        return next(h / 100 for h in range(9000, 100, -1) if push_of(h / 100, salt) >= 100)
    assert (round(meets(0.01)), round(meets(0.1)), round(meets(0.001))) == (25, 7, 65)
    x0, x1, y0, y1 = 2.3, 13.0, 1.2, 6.55

    def scale(v):
        return math.asinh(v / 20)
    lo, hi = scale(-4000), scale(40000)

    def at(h, v):
        return x0 + (x1 - x0) * h / 40, y0 + (y1 - y0) * (scale(v) - lo) / (hi - lo)
    c.path([(x0, y0), (at(4, 0)[0], y0), (at(4, 0)[0], y1), (x0, y1)], closed=True, color=None, fill="#E5E7EB", layer=BACK)
    words(c, at(2, 0)[0], y1 - 0.5, ["layers", "touch"], size="small", line=0.33, colour="mutedtext")
    c.segment((x0, y0), (x0, y1), width=0.8)
    c.segment((x0, y0), (x1, y0), width=0.8)
    for v, t in ((-1000, "−1000"), (-100, "−100"), (0, "0"), (100, "100"), (1000, "1000"), (10000, "10 000")):
        c.segment(at(0, v), (x0 - 0.1, at(0, v)[1]), width=0.8)
        words(c, x0 - 0.18, at(0, v)[1], t, pos="left", size="small")
    for h in range(0, 41, 5):
        c.segment(at(h, -4000), (at(h, 0)[0], y0 - 0.1), width=0.8)
        words(c, at(h, 0)[0], y0 - 0.33, str(h), size="small")
    words(c, (x0 + x1) / 2, 0.3, "thickness of the film, in nm", size="small")
    words(c, 0.15, 6.95, "push between the faces, in Pa", pos="right", size="small")
    c.segment(at(0, 0), at(40, 0), color="mutedtext", width=0.8)
    c.segment(at(0, 100), at(40, 100), color="ink", width=1.0, dash="dashed")
    words(c, x1, at(0, 100)[1] + 0.24, "the suction, 100 Pa", pos="left", size="small")
    for salt, k in ((0.01, BLUE), (0.1, RED)):
        c.path([at(h / 50, push_of(h / 50, salt)) for h in range(200, 2001) if -4000 < push_of(h / 50, salt) < 40000], color=k, width=2.2)
        c.circle(at(meets(salt), 100), 0.09, color=k, width=1.2, fill="white")
    words(c, at(17.5, 0)[0], at(0, 5000)[1], "10 mmol/L of salt", pos="right", colour=BLUE)
    words(c, at(15.8, 0)[0], at(0, -900)[1], "100 mmol/L of salt", pos="right", colour=RED)
    says(c, 13.35, 6.95, "computed")


@figure("p8-12-film-heals", size=(FULL, 2.6), kind="particles",
        alt="A film of water from left to right with a thin place in the middle. The heads of the soap stand close together at both ends and far apart in the thin place. Orange arrows on both faces point to the thin "
            "place, and blue arrows in the water, too.")
def heals(c):
    page(c, FULL, 2.6)
    m = 6.73

    def half(x):
        return 0.95 - 0.62 * math.exp(-((x - m) / 1.7) ** 2)
    places, u = [], 0.25
    while u < 2 * m - 0.1:
        places.append(u)
        u += 0.36 + 0.55 * math.exp(-((u - m) / 1.7) ** 2)
    shift = m - (places[0] + places[-1]) / 2
    film(c, 0.1, 2 * m - 0.1, lambda x: 3.3 + half(x), lambda x: 3.3 - half(x), [p + shift for p in places], length=0.8, r=0.14, width=1.1)
    for s in (-1, 1):
        for q in (-1, 1):
            arrow(c, (m + s * 4.2, 3.3 + q * 2.2), (m + s * 2.0, 3.3 + q * 1.75), ORANGE, 2.2)
        arrow(c, (m + s * 4.6, 3.3), (m + s * 2.2, 3.3), BLUE, 2.6)
    words(c, m, 6.0, "few heads, higher tension")
    arrow(c, (m, 5.75), (m, 4.75), "ink", 0.9)
    words(c, 2.0, 5.95, "The surface runs.", colour=ORANGE)
    words(c, 11.4, 5.95, "The water goes with it.", colour=BLUE)
    words(c, m, 0.45, "The thin place gets thicker again.", colour="mutedtext")


assert tint and WATER
