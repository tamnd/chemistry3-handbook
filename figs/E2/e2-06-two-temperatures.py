"""E2, Chapter 6: the temperature of the bare ball and of the real ground on one scale."""

from _e2_06 import BACK, BLUE, COMPUTED, FINE, FULL, HEAT, INK, WATER, Plot, earth, figure, page, tint, words

H = 2.05


@figure("e2-06-two-temperatures", size=(FULL, H), kind="graph",
        alt="A level scale of temperature from minus 40 to plus 30 degrees Celsius, with kelvin under it. An open mark at minus 18 degrees, 255 kelvin, is named: a bare ball, calculated. A filled dot at plus 15 degrees, 288 kelvin, is named: the ground, measured. An arrow between them says 33 degrees. The scale crosses the freezing point of water between them.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (0.7, 1.55, 12.8, 1.56), (-40, 30), (0, 1))
    c.polygon([(0.7, 1.55), (p.at(0, 0)[0], 1.55), (p.at(0, 0)[0], 5.2), (0.7, 5.2)], fill=tint(BLUE, 0.75), color=None, layer=BACK)
    c.segment((0.7, 1.55), (12.8, 1.55), width=1.0)
    for t in range(-40, 31, 10):
        x = p.at(t, 0)[0]
        c.segment((x, 1.45), (x, 1.65), width=0.8)
        words(c, x, 1.12, (f"$-${-t}" if t < 0 else str(t)) + (" °C" if t in (-40, 30) else ""), size=FINE)
        words(c, x, 0.65, f"{t + 273}" + (" K" if t in (-40, 30) else ""), "muted", size=FINE)
    words(c, 6.75, 0.2, "the same scale in degrees Celsius and in kelvin", size=FINE)
    a, b = p.at(-18, 0)[0], p.at(15, 0)[0]
    c.segment((a, 1.55), (a, 3.3), color=COMPUTED, width=1.4, dash="dashed")
    c.segment((b, 1.55), (b, 3.3), width=1.4)
    c.circle((a, 3.75), 0.42, color=INK, fill="#D1D5DB", width=1.0)
    earth(c, b, 3.75, 0.42)
    words(c, a, 4.75, "a bare ball", COMPUTED)
    words(c, a, 4.4, "calculated: $-$18 °C", COMPUTED, size=FINE)
    words(c, b, 4.75, "the ground")
    words(c, b, 4.4, "measured: +15 °C", size=FINE)
    c.arrow((a + 0.08, 2.3), (b - 0.08, 2.3), color=HEAT, width=1.6)
    words(c, (a + b) / 2, 2.65, "33 degrees", HEAT)
    words(c, 0.85, 1.95, "water freezes", WATER, pos="right", size=FINE)
    c.point((b, 1.55), r=2.6)
    c.point((a, 1.55), color=COMPUTED, r=2.6, hollow=True)
