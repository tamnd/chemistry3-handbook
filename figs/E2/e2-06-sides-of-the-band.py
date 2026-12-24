"""E2, Chapter 6: the height of the last layer against the place in the band of CO2, for 280 ppm and for twice as much."""

from _e2_06 import BACK, FINE, FULL, HEAT, INK, Plot, figure, last, np, page, standard, tint, words

H = 3.2


@figure("e2-06-sides-of-the-band", size=(FULL, H), kind="graph",
        alt="A graph of height in kilometres against the wavenumber from 567 to 767 per centimetre. Two lines have the form of a tent with a high top in the middle at 667 and flanks that fall to the ground on both sides. The line for 560 ppm lies outside the line for 280 ppm. In the flanks red arrows between the two lines point up. At the right the temperature of the air stands at each height: 288 kelvin at the ground, 217 between 11 and 20 kilometres, 225 at 28.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 11.3, 7.35), (567, 767), (0, 28))
    for z in range(28):
        k = 0.9 - 0.62 * (standard(z + 0.5)[0] - 216.65) / 71.5
        a, b = p.at(567, z)[1], p.at(567, z + 1)[1]
        c.polygon([(1.35, a), (11.3, a), (11.3, 7.35), (1.35, 7.35)], fill=tint(HEAT, k), color=None, layer=BACK)
    p.axes(range(567, 768, 50), range(0, 29, 4), xlabel="wavenumber in 1/cm", ylabel="height of the last layer in km")
    for z in (0, 4, 8, 11, 16, 20, 28):
        words(c, 11.45, p.at(0, z)[1], f"{standard(z)[0]:.0f} K", HEAT, pos="right", size=FINE)
    words(c, 12.35, 7.65, "the air there", HEAT, size=FINE)
    d = np.linspace(-100, 100, 801)
    for ppm, dash in ((280, "solid"), (560, "dashed")):
        p.points(667 + d, [last(ppm, abs(u))[0] for u in d], INK, 1.7, dash)
    for u in (45, 55, 65, 75):
        for s in (-1, 1):
            a, b = last(280, u)[0], last(560, u)[0]
            c.arrow(p.at(667 + s * u, a + 0.15), p.at(667 + s * u, b - 0.1), color="#1D4ED8", width=1.5)
    p.show("280 ppm", (667, 13.5), 698, last(280, 31)[0], pos="center", gap=0)
    p.show("560 ppm", (725, 24), 684, last(560, 17)[0], pos="right")
    words(c, *p.at(667, 5.6), "In the flanks the last layer")
    words(c, *p.at(667, 3.7), "moves up into colder air.")
