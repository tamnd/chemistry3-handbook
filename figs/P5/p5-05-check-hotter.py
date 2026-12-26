"""P5, Chapter 5, fig:hcl-check-hotter. Two bands of carbon monoxide behind a coarse window, G at 200 K and H at 800 K."""

from _p5_05 import FULL, Frame, band, base, curve, figure, page, say, says

H = 3.0
CO = (2143.27, 1.92253, 1.90502)


@figure("p5-05-check-hotter", size=(FULL, H), kind="spectrum",
        alt="Two bands of carbon monoxide on the same axis from 2000 to 2280. Each has two smooth hills without teeth and a hollow at 2143. In G the tops stand near 2121 and 2167, in H near 2098 and 2190. Both have the same height.")
def draw(c):
    page(c, FULL, H)
    for letter, T, y0 in (("G", 200, 4.55), ("H", 800, 1.25)):
        f = Frame(c, (2000, 2280), (0, 1), (0.7, y0, 12.6, y0 + 2.5))
        curve(c, band(*CO, T, 6.1e-6), f, 2000, 2280, 8.0, line_width=1.6)
        base(c, f, "place, cm⁻¹" if letter == "H" else "", range(2000, 2261, 40), numbers=letter == "H")
        say(c, 0.8, y0 + 2.1, letter)
    says(c, 0.7, 0.3, "calculated, with a window of 8 cm⁻¹", pos="right")
