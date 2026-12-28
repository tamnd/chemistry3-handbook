"""P5, Chapter 13, fig:sky-warm-curves. The light of three warm bodies against the wavenumber."""

from _p5_13 import COOL, FULL, WARM, Frame, base, figure, page, say, says, side, warm

H = 2.35


@figure("p5-13-warm-body-curves", size=(FULL, H), kind="spectrum",
        alt="Three hills one inside the other, for 288, 250 and 220 kelvin. The higher the temperature, the higher the hill, and the farther to the right is its top: at 431, 490 and 565 per centimetre. The curves never cross.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 2000), (0, 450), (1.3, 0.95, 12.8, 5.1))
    for T, colour, dash in ((288, WARM, "solid"), (250, "ink", "dashed"), (220, COOL, "dash dot")):
        c.path([f(10 * k, warm(10 * k, T)) for k in range(1, 201)], color=colour, width=1.5, dash=dash)
        top = 1.961 * T
        c.segment(f(top, warm(top, T)), f(top, warm(top, T)) + (0, 0.18), color=colour, width=1.0)
        up = -0.68 if T == 220 else 0.36 if T == 288 else 0.24
        say(c, *(f(500 if T == 220 else top, warm(top, T)) + (0, up)), f"{T} K: {top:.0f} cm⁻¹", color=colour, pos="center" if T == 220 else "right", size="small")
    base(c, f, "wavenumber, cm⁻¹", range(0, 1801, 200))
    side(c, f, "", (0, 100, 200, 300, 400))
    say(c, 0.2, 5.65, "light for each cm⁻¹, mW/m²")
    says(c, 13.2, 5.65, "calculated")
