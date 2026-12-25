"""E2, Chapter 7: the pH of pure water against the carbon dioxide in the air over it."""

from _e2_07 import AIR_2025, COMPUTED, FINE, FULL, GREY, STUFF, Plot, figure, math, page, rain_ph, squares, words

H = 3.0


@figure("e2-07-rain-from-seven-to-five-six", size=(FULL, H), kind="graph",
        alt="A graph of the pH from 3.5 to 7.5 against carbon dioxide from 10 to 1,000,000 ppm in powers of ten. A straight line falls from 6.4 to 3.9. Dots on it mark the air of 1750 at 278 ppm and pH 5.68, the air of 2025 at 425.6 ppm and pH 5.59, and the air in a soil at 20,000 ppm and pH 4.76. A dashed level line at pH 7 is named water without any air.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.2, 1.25, 12.9, 6.75), (1, 6), (3.5, 7.5))
    squares(c, p, range(1, 7), (4, 5, 6))
    p.axes((), (4, 5, 6, 7), ylabel="pH")
    for k in range(1, 7):
        words(c, p.at(k, 0)[0], 0.93, f"{10**k:,}" if k > 3 else str(10**k), size=FINE)
    words(c, 7.05, 0.4, "CO₂ in the air, ppm")
    p.level(7, color=GREY)
    p.text(3.9, 7.22, "pure water without any air")
    p.points([1, 6], [float(rain_ph(10)), float(rain_ph(1e6))], COMPUTED, 1.8)
    p.dots([math.log10(v) for v in (278, AIR_2025, 20000)], [float(rain_ph(v)) for v in (278, AIR_2025, 20000)], 3.0, STUFF)
    p.show("the air of 1750, pH 5.68", (1.75, 5.0), math.log10(278) - 0.02, 5.62, pos="below")
    p.show("the air of 2025, pH 5.59", (3.35, 6.05), math.log10(AIR_2025) + 0.02, 5.64, pos="right")
    p.show("the air in a soil, pH 4.76", (4.5, 5.35), math.log10(20000) + 0.01, 4.82, pos="above")
