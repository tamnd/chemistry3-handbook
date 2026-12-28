"""T4, Chapter 12, Section 2. The share of the carbon that is methanol at equilibrium, for four pressures."""

from _t4_12 import CO_INK, FULL, GREY, curve, figure, mark, methanol, page, plot, says, words

H = 3.3
LINES = ((300, "#1D4ED8", "dash dot"), (100, "#B45309", "dashed"), (50, CO_INK, "solid"), (10, GREY, "densely dashed"))


@figure("t4-12-methanol-at-equilibrium", size=(FULL, H), kind="graph",
        alt="A graph of the share of carbon in methanol at equilibrium in percent against the temperature from 150 to 350 degrees Celsius. Four falling curves for 10, 50, 100 and 300 bar, each one above the one before. At 250 degrees they stand at 7, 52, 71 and 87 percent. At 150 degrees the curve for 10 bar stands at 78 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 11.4, 7.1), (150, 350), (0, 100), (150, 200, 250, 300, 350), (0, 20, 40, 60, 80, 100), "temperature, °C", r"share in methanol, percent", True)
    for bar, ink, dash in LINES:
        curve(c, at, lambda t: 100 * methanol(t, bar), 150, 350, ink, 2.2, dash)
        x, y = at(352, 100 * methanol(350, bar))
        words(c, x + 0.05, y + {50: 0.12, 10: -0.08}.get(bar, 0), f"{bar} bar", pos="right", colour=ink)
    for bar, ink, _ in LINES:
        p = at(250, 100 * methanol(250, bar))
        mark(c, *p, ink)
        words(c, p[0] + 0.12, p[1] + 0.25, f"{100 * methanol(250, bar):.0f}", pos="right", colour=ink, halo=True)
    says(c, 13.3, 8.0, "computed, for ideal gases")
