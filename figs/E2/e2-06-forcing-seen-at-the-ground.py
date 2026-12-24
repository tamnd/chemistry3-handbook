"""E2, Chapter 6: how much more infrared light CO2 sent down at two stations from 2000 to 2010."""

from _e2_06 import COMPUTED, FILL, FINE, FULL, GREY, INK, Plot, figure, np, page, tint, words

H = 2.9


@figure("e2-06-forcing-seen-at-the-ground", size=(FULL, H), kind="graph",
        alt="Two graphs beside each other, Oklahoma and Alaska, from 2000 to 2011. In each a dark line rises from 0 by 0.2 watts for each square metre in ten years, inside a pale fan of the uncertainty and a grey band of the swing in a year.")
def draw(c):
    page(c, FULL, H)
    for x0, place, wide, fan in ((1.35, "Oklahoma, plains", 0.15, 0.06), (7.9, "Alaska, coast", 0.10, 0.07)):
        p = Plot(c, (x0, 1.25, x0 + 5.3, 6.2), (2000, 2011), (-0.1, 0.35))
        t = np.array([2000, 2011])
        s = (t - 2000) / 10
        for low, high, fill in ((0.2 * s - wide / 2, 0.2 * s + wide / 2, tint(GREY, 0.72)), ((0.2 - fan) * s, (0.2 + fan) * s, tint(COMPUTED, 0.45))):
            c.polygon([p.at(a, b) for a, b in zip(t, low, strict=True)] + [p.at(a, b) for a, b in zip(t[::-1], high[::-1], strict=True)], fill=fill, color=None, layer=FILL)
        p.points(t, 0.2 * s, INK, 1.9)
        p.axes((2000, 2005, 2010), (-0.1, 0, 0.1, 0.2, 0.3), fx="{:.0f}", zero=True)
        words(c, x0 + 2.65, 6.5, place)
        p.show("swing within a year", (2005.6, -0.068), 2002.1, -0.02 if wide > 0.12 else 0.0, pos="right", size=FINE)
        p.show(f"0.2 ± {fan:.2f} in ten years", (2004.6, 0.295), 2008.8, 0.176, pos="above", size=FINE)
    words(c, 1.2, 7.05, "more infrared light from CO₂, in W/m², since 2000", pos="right", size=FINE)
