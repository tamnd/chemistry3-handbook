"""A3, Chapter 5, fig:glw-water. What a cell of clean water sends to the side with 350 nm going in, a model."""

from _a3_05 import BACK, DISTURB, FULL, GLOW, GREY, bell, graph, light_out, page, raman, tint, words

from chb.figlib import figure


@figure("a3-05-water-scatters-too", size=(FULL, 3.0), kind="spectrum",
        alt="A graph over the light that comes out, from 300 to 520 nanometres. A high narrow grey line stands at 350 and is "
            "cut off at the top. A small orange line stands at 397. A blue band, 1 milligram of quinine in a litre, begins "
            "near 390 and is cut off at the top.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (0.9, 1.35, 12.9, 5.9), (300, 520), (0, 1), (300, 350, 400, 450, 500), (), "light out / nm", "light to the side")
    tall = lambda x: 40 * bell(x, 350, 2.2)
    small = lambda x: 0.32 * bell(x, raman(350), 5)
    band = lambda x: 32 * light_out(x) if x >= 385 else 32 * light_out(385) * ((x - 362) / 23) ** 2
    for g, ink, a, b in ((tall, GREY, 300, 372), (small, DISTURB, 372, 425), (band, GLOW, 362, 520)):
        pts = [(x, g(x)) for x in [a + (b - a) * i / 3000 for i in range(3001)] if g(x) <= 1.0]
        left = [p for p in pts if p[0] < (350 if ink == GREY else 430)]
        right = [p for p in pts if p[0] >= (350 if ink == GREY else 430)]
        for part in (left, right):
            if len(part) > 1:
                c.path([f(*p) for p in part], color=ink, width=1.9)
    c.path([f(x, small(x)) for x in range(376, 420)], closed=True, color=None, fill=tint(DISTURB, 0.75), layer=BACK)
    words(c, *f(303, 0.85), "the lamp,", "scattered:", "350 nm", pos="right", color="mutedtext")
    words(c, *f(411, 0.22), "water: 397 nm", color=DISTURB, pos="right")
    q = f(400, 0.75)
    words(c, q[0], q[1], "1 mg/L of quinine", "goes on, far over the top", pos="right", color=GLOW)
    words(c, 12.9, 6.2, "a model", pos="left", color="mutedtext")
