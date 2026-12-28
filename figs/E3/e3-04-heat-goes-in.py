"""E3, Chapter 4, fig:egg-heat-goes-in. A flat piece of 2 cm from 5 °C in water of 60 °C: halfway in and in the middle."""

from _e3_04 import ALPHA, COMPUTED, FULL, GREY, INK, WATER, Plot, figure, np, page, slab, tint, way, words

D = 0.02


@figure("e3-04-heat-goes-in", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Left, a flat piece 2 centimetres thick, with heat going in from both sides, a dashed line halfway in and a line in the "
            "middle. Right, two curves of temperature against time that start at 5 degrees Celsius and come close to 60 degrees. "
            "The curve halfway in runs ahead. A dot on the curve of the middle stands at 12 minutes and 54 degrees.")
def heat(c):
    page(c, FULL, 2.8)
    c.polygon([(1.0, 1.6), (3.4, 1.6), (3.4, 5.4), (1.0, 5.4)], color=INK, fill=tint("#BE123C", 0.85), width=1.2)
    c.segment((2.2, 1.6), (2.2, 5.4), color=COMPUTED, width=1.8)
    c.segment((1.6, 1.6), (1.6, 5.4), color=GREY, width=1.4, dash="dashed")
    for y in (2.5, 3.5, 4.5):
        way(c, (0.25, y), (0.95, y), color="#B91C1C")
        way(c, (4.15, y), (3.45, y), color="#B91C1C")
    words(c, 2.2, 6.0, "$d$ = 2 cm")
    c.arrow((1.0, 5.65), (3.4, 5.65), color=INK, both=True, width=0.8)
    words(c, 2.2, 1.15, "water, 60 °C", color=WATER)
    p = Plot(c, (5.6, 1.15, 13.0, 6.1), (0, 24), (0, 76))
    p.axes(range(0, 25, 4), range(0, 61, 10), "time / min", "temperature / °C")
    p.level(60, color=WATER)
    t = np.linspace(0, 24, 300)
    p.points(t, [slab(60 * u, D, 5, 60, 0.25) for u in t], GREY, 1.7, "dashed")
    p.points(t, [slab(60 * u, D, 5, 60) for u in t], COMPUTED, 2.2)
    at = D**2 / 4 / ALPHA / 60
    warm = slab(60 * at, D, 5, 60)
    assert abs(at - 11.9) < 0.05 and abs((warm - 5) / 55 - 0.892) < 0.002
    p.upright(at, 0, warm, width=0.8)
    c.point(p.at(at, warm), color=INK, r=3)
    p.text(at + 0.5, 12, "$t = d^2/4\\alpha$", pos="right")
    p.show("halfway in", (2.0, 68), 5, slab(300, D, 5, 60, 0.25), pos="right")
    p.show("middle", (7.6, 24), 6.6, slab(396, D, 5, 60), pos="right")
