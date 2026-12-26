"""P5, Chapter 14, fig:unk-wrong-match. The answer of a library, and the two questions that it did not ask."""

from _p5_14 import BLUE, CO_B0, CO_B1, FULL, GREY, RED, Frame, base, cross, figure, page, say, says, seen, straight, tint

H = 2.7
CO = straight(2143.27, CO_B0, CO_B1, top=30)
N2O = straight(2223.76, 0.419, 0.4155, top=70)


@figure("p5-14-wrong-match-is-proof", size=(FULL, H), kind="graph",
        alt="On the left a card with the words best match carbon monoxide 0.23, crossed out. On the right two bands over one axis: the measured one has two smooth hills around 2224, the one of carbon monoxide two hills with teeth around 2143. They hardly touch.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 2.6, 4.4, 5.6, 0.12, color=GREY, width=0.9, fill=tint(GREY, 0.94))
    say(c, 0.45, 5.0, "best match:", color="mutedtext")
    say(c, 0.45, 4.3, "carbon monoxide", size="normalsize")
    say(c, 0.45, 3.6, "match number 0.23")
    cross(c, 3.75, 3.1, 0.25, width=2.2)
    f = Frame(c, (2050, 2290), (0, 1.15), (5.3, 1.3, 12.9, 5.6))
    top = max(seen(N2O, 2170 + 0.5 * i, 2.4) for i in range(200))
    c.path([f(2160 + 0.4 * i, seen(N2O, 2160 + 0.4 * i, 2.4) / top) for i in range(326)], width=1.4)
    c.path([f(2050 + 0.4 * i, 0.9 * seen(CO, 2050 + 0.4 * i, 1.2)) for i in range(476)], color=BLUE, width=0.6)
    say(c, *(f(2224, 1.08) + (0, 0.35)), "in the tube", pos="center")
    say(c, *(f(2143, 1.08) + (0, 0.35)), "carbon monoxide", pos="center", color=BLUE)
    base(c, f, "wavenumber, cm⁻¹", range(2050, 2300, 50))
    say(c, 0.2, 1.7, "Is it at the same place? No.", color=RED)
    say(c, 0.2, 1.1, "Are the teeth the same? No.", color=RED)
    says(c, 0.2, 0.3, "calculated", pos="right")
