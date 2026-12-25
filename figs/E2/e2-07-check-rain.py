"""E2, Chapter 7: the line of clean rain on squared paper."""

from _e2_07 import COMPUTED, FINE, FULL, Plot, figure, math, page, rain_ph, squares, words

H = 3.1


@figure("e2-07-check-rain", size=(FULL, H), kind="graph",
        alt="The pH from 4.0 to 6.2 against carbon dioxide from 100 to 100,000 ppm, on squared paper with a line for each tenth of the pH and for each of the numbers 1 to 9 in a power of ten. A straight line falls from 5.9 at 100 ppm to 4.4 at 100,000 ppm. There are no dots on it.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.2, 1.25, 13.1, 7.1), (2, 5), (4, 6.2))
    squares(c, p, [k + math.log10(m) for k in (2, 3, 4) for m in range(2, 10)], [4 + 0.1 * k for k in range(1, 23)])
    for v in (3, 4, 5):
        p.upright(v, color="muted", width=0.8, dash="solid")
    for v in (4.5, 5, 5.5, 6):
        p.level(v, color="muted", width=0.8, dash="solid")
    p.axes((), (4, 4.5, 5, 5.5, 6), ylabel="pH", fy="{:.1f}")
    for v in (100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000):
        words(c, p.at(math.log10(v), 0)[0], 0.93, f"{v:,}" if v > 9999 else str(v), size=FINE)
    words(c, 7.15, 0.4, "CO₂ in the air, ppm")
    p.points([2, 5], [float(rain_ph(100)), float(rain_ph(1e5))], COMPUTED, 2.0)
