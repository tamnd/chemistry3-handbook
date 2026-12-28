"""T4, Chapter 12, Section 2. From carbon monoxide and from carbon dioxide at 50 bar; the still picture of the moving figure."""

from _t4_12 import CO2_INK, CO_INK, FULL, curve, figure, mark, methanol, page, plot, says, words

H = 3.0


@figure("t4-12-slide-the-methanol", size=(FULL, H), kind="graph",
        alt="A graph of the share of carbon in methanol at equilibrium at 50 bar against the temperature from 150 to 350 degrees Celsius. The curve from carbon monoxide falls from 93 percent through 52 at 250 degrees to 4 percent. The curve from carbon dioxide lies below it and falls from 49 through 21 at 250 to 8 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 10.4, 6.4), (150, 350), (0, 100), (150, 200, 250, 300, 350), (0, 20, 40, 60, 80, 100), "temperature, °C", r"share in methanol at 50 bar, percent", True)
    for gas, ink, name, dash, t, up in (("CO", CO_INK, "from carbon monoxide", "solid", 205, 0.25), ("CO2", CO2_INK, "from carbon dioxide", "dashed", 160, -1.4)):
        curve(c, at, lambda u: 100 * methanol(u, 50, gas), 150, 350, ink, 2.2, dash)
        p = at(250, 100 * methanol(250, 50, gas))
        mark(c, *p, ink)
        words(c, p[0] + 0.15, p[1] + 0.25, f"{100 * methanol(250, 50, gas):.0f}", pos="right", colour=ink, halo=True)
        q = at(t, 100 * methanol(t, 50, gas))
        words(c, q[0] + 0.15, q[1] + up, name, pos="right", colour=ink, halo=True)
    says(c, 13.3, 7.3, "computed, for ideal gases")
