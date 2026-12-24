"""E2, Chapter 6: the bite in the measured spectrum, a molecule that bends, and the line of the forcing."""

from _e2_06 import COMPUTED, FINE, FULL, GREY, HEAT, INK, STUFF, Plot, card, figure, gas, ground, heat, niger, np, page, planck, words

H = 2.6


@figure("e2-06-three-views-warm-air", size=(FULL, H), kind="three-views",
        alt="Three cards beside each other. The first shows the measured light of the earth with a bite at 667. The second shows a wavy ray from below that ends at a bent CO2. The third has the formula of the forcing: 5.35 watts for each square metre times the logarithm of C over C0.")
def draw(c):
    page(c, FULL, H)
    X = (2.25, 6.73, 11.21)
    for x, name in zip(X, ("what an instrument sees", "what the molecules do", "what we write"), strict=True):
        card(c, x - 2.12, 0.1, x + 2.12, 5.85)
        words(c, x, 6.25, name)
    p = Plot(c, (0.55, 1.5, 4.1, 5.3), (400, 1600), (0, 170))
    p.axes((667, 1000, 1400), xlabel="wavenumber in 1/cm")
    nu = np.linspace(400, 1600, 200)
    p.points(nu, planck(nu, 320), COMPUTED, 0.8)
    p.points(*niger(), INK, 1.2)
    p.text(1130, 158, "the ground, 320 K", COMPUTED, size=FINE)
    p.show("the bite", (1000, 24), 690, 62, STUFF, pos="right", size=FINE)
    ground(c, 4.75, 8.7, 0.75)
    heat(c, (6.73, 0.85), (6.73, 3.35), width=2.0)
    gas(c, 6.73, 3.85, r=0.42, angle=135)
    for s in (-1, 1):
        c.arrow((6.73 + s * 0.62, 4.15), (6.73 + s * 0.62, 4.75), color=GREY, width=1.2)
    c.arrow((6.73, 4.4), (6.73, 3.95), color="white", width=1.2)
    words(c, 6.73, 5.3, "CO₂ bends", size=FINE)
    words(c, 7.05, 1.9, "a photon", HEAT, pos="right", size=FINE)
    c.text((11.21, 3.9), r"$\displaystyle \Delta F = 5.35\ \frac{\mathrm{W}}{\mathrm{m}^2} \times \ln\frac{C}{C_0}$", pos="center")
    words(c, 11.21, 2.3, "2025, against 1750:", size=FINE)
    words(c, 11.21, 1.8, "2.3 W/m²")
