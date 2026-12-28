"""E3, Chapter 4, fig:egg-problem-slabs. The middle of two flat pieces P (2 cm) and Q (4 cm) in water of 60 °C, both computed."""

from _e3_04 import ALPHA, COMPUTED, DARK, FULL, WATER, Plot, figure, np, page, slab


@figure("e3-04-problem-two-slabs", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Temperature in the middle against time from 0 to 80 minutes for two flat pieces that start at 20 degrees Celsius. A "
            "dashed line at 56 degrees marks nine tenths of the way to 60. The curve of P meets it after about 12 minutes, the "
            "curve of Q after about 49 minutes.")
def slabs(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.4, 1.15, 12.9, 6.4), (0, 80), (15, 62))
    p.axes(range(0, 81, 10), range(20, 61, 10), "time / min", "temperature in the middle / °C")
    t = np.linspace(0, 80, 481)
    meet = {}
    for d, color in ((0.02, COMPUTED), (0.04, DARK)):
        y = [slab(60 * u, d, 20, 60) for u in t]
        p.points(t, y, color, 2.2)
        meet[d] = next(u for u, v in zip(t, y, strict=True) if v >= 56)
        assert abs(slab(d**2 / 4 / ALPHA, d, 20, 60) - 55.7) < 0.1
        p.upright(meet[d], 15, 56, width=0.8)
    assert 11.9 < meet[0.02] < 12.6 and 47.6 < meet[0.04] < 50
    p.level(56, color=WATER)
    p.text(79, 53.2, "nine tenths of the way", pos="left", color=WATER)
    p.show("P", (3.6, 48), 6.5, slab(390, 0.02, 20, 60), pos="left")
    p.show("Q", (32.5, 40), 27, slab(1620, 0.04, 20, 60), pos="right")
