"""P5, Chapter 13, fig:sky-change-amount. The last stop around 667 cm⁻¹ for 420 ppm. The moving figure change-the-amount lets the reader
choose the amount."""

from _p5_13 import BACK, BAND, BITE, COOL, FULL, Frame, base, edge, figure, page, say, says, side, stop, tint

H = 2.8


@figure("p5-13-change-the-amount", size=(FULL, H), kind="graph",
        alt="The temperature of the last stop against the wavenumber for 420 parts in a million. Outside 586 and 748 it is 288 kelvin, the ground. Inside it falls on both sides to a flat bottom of 217 kelvin, with a small tip of 220 in the middle at 667.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (557, 777), (205, 295), (1.3, 0.95, 12.8, 5.9))
    line = [(557 + 0.5 * k, stop(420, 557 + 0.5 * k - BAND)[1]) for k in range(441)]
    c.polygon([f(557, 288.15), *[f(*p) for p in line], f(777, 288.15)], color=None, fill=tint(COOL, 0.86), layer=BACK)
    c.path([f(*p) for p in line], color=COOL, width=1.8)
    c.segment(f(557, 288.15), f(777, 288.15), color="muted", width=0.6, dash="dashed")
    e = edge(420)
    y = f(557, 292.5)[1]
    c.arrow((f(BAND - e, 0)[0], y), (f(BAND + e, 0)[0], y), color=BITE, width=0.9, both=True)
    say(c, f(BAND, 0)[0], f(557, 284)[1], f"{2 * round(e, 1):.0f} cm⁻¹ wide", pos="center", color=BITE)
    say(c, f(BAND, 0)[0], f(557, 211)[1], "the bottom: 217 to 220 K", pos="center")
    base(c, f, "wavenumber, cm⁻¹", (567, 617, 667, 717, 767))
    side(c, f, "", (220, 240, 260, 280))
    say(c, 0.2, 6.6, "temperature of the last stop, K")
    says(c, 13.2, 6.6, "calculated, 420 ppm")
