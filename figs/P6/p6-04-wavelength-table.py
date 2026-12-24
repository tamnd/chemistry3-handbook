"""P6, Chapter 4, fig:mon-table. The thermal wavelengths of six gases, as bars on one scale, with their numbers."""

from _p6_04 import ATM, BOILS, ENERGY, FULL, GREY, SMALL, WAY, hatch, page, power, rect, states, wave, words

from chb.figlib import figure

ROWS = (("H2", r"H$_2$", 272, 138), ("He", "He", 425, 7.5), ("N2", r"N$_2$", 37.5, 2.0e5), ("Ne", "Ne", 74.7, 8.9e3),
        ("Ar", "Ar", 29.6, 4.6e5), ("Hg", "Hg", 4.91, 7.2e8))


@figure("p6-04-wavelength-table", size=(FULL, 3.2), kind="drawing",
        alt="Bars for the thermal wavelength in picometres, first at 25 degrees Celsius and then at the boiling point. "
            "Hydrogen 71 and 272, helium 50.5 and 425, nitrogen 19.1 and 37.5, neon 22.5 and 74.7, argon 16.0 and 29.6, "
            "mercury 7.1 and 4.9. The states for each atom at the boiling point are 138, 7.5, 200 thousand, 8900, "
            "460 thousand and 720 million.")
def f(c):
    page(c, FULL, 3.2)
    x0, k = 3.0, 6.0 / 425
    words(c, 0.8, 7.7, "gas")
    words(c, 2.0, 7.7, "boils at")
    words(c, 6.0, 7.7, r"wavelength $\Lambda$ / pm")
    words(c, 11.9, 7.75, "states for each")
    words(c, 11.9, 7.32, "atom, at boiling")
    for i, (g, name, cold, q) in enumerate(ROWS):
        y = 6.35 - 1.08 * i
        hot, now, n = wave(g), wave(g, BOILS[g]), states(g, BOILS[g], ATM)
        assert abs(now / cold - 1) < 0.004 and abs(n / q - 1) < 0.02, (g, now, n)
        words(c, 0.8, y, name)
        words(c, 2.5, y, f"{BOILS[g]:.0f} K" if BOILS[g] > 100 else f"{BOILS[g]:g} K", pos="left", size=SMALL)
        rect(c, x0, y + 0.03, x0 + k * hot, y + 0.33, color=WAY, fill=WAY, k=0.4, width=0.7)
        words(c, x0 + k * hot + 0.12, y + 0.18, f"{hot:.1f}", pos="right", size=SMALL, color=WAY)
        rect(c, x0, y - 0.33, x0 + k * now, y - 0.03, color=ENERGY, fill=ENERGY, k=0.85, width=0.7)
        hatch(c, x0, y - 0.33, x0 + k * now, y - 0.03, color=ENERGY)
        words(c, x0 + k * now + 0.12, y - 0.18, f"{now:.0f}" if now > 100 else f"{now:.1f}", pos="right", size=SMALL, color=ENERGY)
        words(c, 11.9, y, f"{n:.0f}" if n > 100 and n < 1000 else f"{n:.1f}" if n < 100 else power(n, 1))
        c.segment((0.3, y - 0.54), (13.2, y - 0.54), color=GREY, width=0.3)
    c.segment((x0, 0.45), (x0, 6.85), width=0.8)
    rect(c, 3.0, 0.03, 3.5, 0.28, color=WAY, fill=WAY, k=0.4, width=0.7)
    words(c, 3.65, 0.16, "at 25 °C", pos="right", size=SMALL, color=WAY)
    rect(c, 6.0, 0.03, 6.5, 0.28, color=ENERGY, fill=ENERGY, k=0.85, width=0.7)
    hatch(c, 6.0, 0.03, 6.5, 0.28, color=ENERGY)
    words(c, 6.65, 0.16, "at the boiling point, 1 atm", pos="right", size=SMALL, color=ENERGY)
