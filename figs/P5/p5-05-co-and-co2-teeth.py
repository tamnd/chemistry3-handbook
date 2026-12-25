"""P5, Chapter 5, fig:hcl-co-co2. The bands of carbon monoxide and of carbon dioxide in one scale."""

from _p5_05 import FULL, MARKED, Frame, band, base, branches, dioxide, figure, page, say, says

H = 3.2
CO = (0.0, 1.92253, 1.90502)


@figure("p5-05-co-and-co2-teeth", size=(FULL, H), kind="spectrum",
        alt="Two bands on the same axis, from 90 below the middle to 90 above it. Above, carbon monoxide with teeth 3.8 apart and tops about 55 apart. Below, carbon dioxide with much closer teeth, 1.6 apart, and tops about 25 apart.")
def draw(c):
    page(c, FULL, H)
    co = [(a, j, p - 2143.27, s) for a, j, p, s in band(2143.27, *CO[1:], 298, 6.1e-6)]
    for name, lines, y0, words, step in (("CO", co, 4.75, "carbon monoxide, 2143 cm⁻¹", 3.8), ("CO2", dioxide("stretch", 298, 2349.14, 0.38714), 1.3, "carbon dioxide, 2349 cm⁻¹", 1.6)):
        if name == "CO2":
            lines = [(a, j, p - 2349.14, s) for a, j, p, s in lines]
        f = Frame(c, (-90, 90), (0, 1), (0.6, y0, 12.8, y0 + 2.5))
        shown = [x for x in lines if abs(x[2]) < 90]
        branches(c, shown, f, 1.3 if name == "CO" else 0.9)
        base(c, f, "distance from the middle, cm⁻¹" if name == "CO2" else "", range(-80, 81, 20), numbers=name == "CO2")
        say(c, 0.6, y0 + 2.6, words)
        say(c, 0.6, y0 + 2.15, f"teeth {step} apart", color=MARKED)
    says(c, 0.6, 0.3, "calculated for 298 K", pos="right")
