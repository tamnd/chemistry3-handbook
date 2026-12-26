"""E2, Chapter 6: five steps from the light of the sun to the warming, each with one number."""

from _e2_06 import COMPUTED, FINE, FULL, HEAT, Plot, card, earth, figure, force, gas, ground, heat, np, page, shine, sun, table, words

H = 3.2
W = 2.45


@figure("e2-06-summary-greenhouse", size=(FULL, H), kind="drawing",
        alt="Five cards beside each other with arrows. Light in: a sun and an earth, 240 watts for each square metre. Heat out: a wavy ray from the ground, ground 288 kelvin, space sees 255 kelvin. The catch: a bent CO2 and a wavy ray, 667 per centimetre. The push: 3.7 watts for each doubling. The warming: 1.39 degrees in 2025.")
def draw(c):
    page(c, FULL, H)
    for k, (name, a, b, d) in enumerate((("light in", "240 W/m²", "a quarter of the sun,", "less 29 percent"), ("heat out", "288 K below", "255 K is what", "space sees"), ("the catch", "667/cm", "CO₂ bends and", "takes the photon"),
                                          ("the push", "3.7 W/m²", "for each doubling,", "2.4 in 2025"), ("the warming", "1.39 °C", "in 2025, against", "1850 to 1900"))):
        x = 0.05 + 2.72 * k
        card(c, x, 2.2, x + W, 6.9)
        words(c, x + W / 2, 7.3, name)
        c.text((x + W / 2, 1.65), r"\strut\textbf{" + a + "}", pos="center", gap=0)
        words(c, x + W / 2, 1.0, b, size=FINE)
        words(c, x + W / 2, 0.52, d, size=FINE)
        if k < 4:
            c.arrow((x + W - 0.18, 7.3), (x + W + 0.38, 7.3), width=1.2)
    sun(c, 0.7, 6.1, 0.32)
    earth(c, 1.65, 3.4, 0.62)
    for k in range(3):
        shine(c, (0.75 + 0.28 * k, 5.35 + 0.1 * k), (1.25 + 0.28 * k, 4.2 + 0.05 * k), width=1.1)
    ground(c, 2.9, 5.1, 2.7)
    for k, wide in enumerate((2.4, 1.7, 1.0)):
        heat(c, (4.0, 2.8 + 1.3 * k), (4.0, 3.95 + 1.3 * k), width=wide)
    for k in range(2):
        c.segment((2.95, 4.03 + 1.3 * k), (5.05, 4.03 + 1.3 * k), color="muted", width=0.7, dash="dashed")
    heat(c, (6.72, 2.5), (6.72, 4.2), width=1.8)
    gas(c, 6.72, 4.75, r=0.36, angle=135)
    c.arrow((6.72, 5.35), (6.72, 6.1), color="#1D4ED8", width=1.6)
    p = Plot(c, (8.55, 2.75, 10.35, 6.4), (200, 1300), (0, 9))
    p.points(np.linspace(280, 1300, 80), force(np.linspace(280, 1300, 80)), COMPUTED, 1.8)
    p.axes(bottom=True)
    for v in (560, 1120):
        p.upright(v, 0, float(force(v)), "muted", 0.7)
        p.level(float(force(v)), 200, v, "muted", 0.7)
    year, seen = table("climate-indicators/extract/warming.csv", "year", "observed_C")
    p = Plot(c, (11.15, 2.75, 13.15, 6.4), (1850, 2026), (-0.3, 1.6))
    p.dots(year, seen, 0.9, HEAT)
    p.axes()
