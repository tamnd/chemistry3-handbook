"""P3, Chapter 11, fig:osm-three-views. Ice in a film of salt water: seen, as particles, and in symbols."""

import random

from _p3_11 import BRINE, ICE, SALT_WATER, STRUT, WATER, frame_of_ice, gap, ion, lna, places, tint, water

from chb.figlib import FULL, figure, particles


@figure("p3-11-three-views-brine", size=(FULL, 2.7), kind="three-views", panels=3,
        alt="Three views. What you see: a lump of ice that stands in a film of salt water, with grains of salt beside it. What the particles do: on the left water molecules in a regular frame, on the right crowded water molecules with ions of both signs among them. "
            "What the symbols say: the potential of ice equals the potential of pure water plus R T times the logarithm of the activity of water.")
def views(a, b, s):
    particles.three_views(a, b, s, height=11.5)
    a.path([(0.9, 2.0), (2.0, 1.4), (5.0, 1.2), (8.2, 1.45), (9.2, 2.1), (8.4, 3.0), (5.0, 3.3), (1.8, 2.9)], closed=True, smooth=True, fill=SALT_WATER, color=BRINE, width=0.9)
    a.path([(2.4, 2.4), (6.6, 2.0), (8.0, 3.1), (8.0, 7.4), (6.4, 8.6), (3.2, 8.1), (2.2, 6.9)], closed=True, fill=tint(ICE, 0.82), color=ICE, width=1.1)
    a.path([(2.2, 6.9), (6.5, 6.9), (8.0, 7.4)], color=ICE, width=0.7)
    a.path([(6.5, 6.9), (6.6, 2.0)], color=ICE, width=0.7)
    for x, y in ((1.5, 2.3), (1.9, 1.9), (3.3, 1.7), (8.5, 2.3), (7.9, 1.85)):
        a.path([(x - 0.16, y - 0.14), (x + 0.16, y - 0.16), (x + 0.17, y + 0.15), (x - 0.14, y + 0.17)], closed=True, fill="white", color="muted", width=0.6)
    a.text((4.4, 4.6), STRUT + "ice", color=ICE)
    a.text((5.0, 10.0), STRUT + "ice in a wet film, −5 °C", color="mutedtext", size="footnotesize")
    a.text((5.0, 0.55), STRUT + "salt water", color=BRINE, size="footnotesize")
    b.path([(4.55, 1.4), (9.85, 1.4), (9.85, 11.35), (4.55, 11.35)], closed=True, fill=SALT_WATER, color=None)
    b.path([(0.15, 1.4), (4.55, 1.4), (4.55, 11.35), (0.15, 11.35)], closed=True, fill=tint(ICE, 0.9), color=None)
    frame_of_ice(b, 0.45, 1.8, 2, 6, a=0.98, r=0.26)
    ions = [(5.9, 9.9, 1), (8.7, 8.7, 0), (6.6, 6.9, 0), (8.6, 5.6, 1), (6.0, 4.2, 1), (8.0, 2.5, 0)]
    for x, y, plus in ions:
        ion(b, x, y, 0.52, plus)
    rng = random.Random(2)
    for x, y in places(46, (5.0, 1.85, 9.45, 10.9), 0.74, seed=4, taken=[], keep=lambda x, y: all((x - u) ** 2 + (y - v) ** 2 > 0.9 ** 2 for u, v, _ in ions)):
        water(b, x, y, 0.26, rng.uniform(0, 360))
    b.text((2.3, 0.7), STRUT + "ice", color=ICE, size="footnotesize")
    b.text((7.2, 0.7), STRUT + "salt water", color=BRINE, size="footnotesize")
    assert round(gap(268.15)) == 108 and round(8.314 * 268.15 * lna(5)) == -108
    s.text((5.0, 10.0), STRUT + "ice stays as it was", color=ICE)
    s.text((5.0, 8.7), r"$\mu_\mathrm{ice}$", color=ICE)
    s.text((5.0, 7.3), STRUT + "water in brine lies lower", color=BRINE)
    s.text((5.0, 6.0), r"$\mu_\mathrm{w}^* + RT\ln a_\mathrm{w}$", color=BRINE)
    s.rounded_rect(0.6, 1.5, 9.4, 4.6, 0.3, color=WATER, width=1.0, fill=tint(WATER, 0.9))
    s.text((5.0, 3.7), STRUT + "equal at −5 °C,", color=WATER)
    s.text((5.0, 2.45), STRUT + "if there is enough salt", color=WATER)
