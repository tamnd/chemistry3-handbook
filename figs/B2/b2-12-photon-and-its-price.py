"""B2, Chapter 12: the energy of a mole of photons. The still picture of the moving figure of the same name."""

from _b2_12 import FARADAY, energy, graph, page, words

from chb.figlib import FULL, MARK, figure

H = 2.75
COLOURS = {400: "#6D28D9", 450: "#1D4ED8", 500: "#0E7490", 550: "#15803D", 600: "#C2410C", 650: "#DC2626", 700: "#991B1B", 750: "#5B2121"}


@figure("b2-12-photon-and-its-price", size=(FULL, H), aspect="auto", kind="graph",
        alt="Energy of a mole of photons against the wavelength. The curve falls from 299 kJ at 400 nm to 160 kJ at 750 nm. Eight dots stand on it at every 50 nm. "
            "The axis on the right gives the same as volts for one electron, from 1.5 to 3.")
def price(c):
    page(c, FULL, H)
    f = graph(c, (380, 760), (100, 330), (1.35, 1.2, 12.0, 6.0), (400, 450, 500, 550, 600, 650, 700, 750), (100, 150, 200, 250, 300), "wavelength in nm", "kJ for a mole of photons")
    c.path([f(x, energy(x)) for x in range(380, 761, 4)], color="mutedtext", width=1.6)
    for x, k in COLOURS.items():
        p = f(x, energy(x))
        c.circle(p, 0.13, fill=k, color=k, width=0.8, layer=MARK)
        if x == 750:
            words(c, p[0] - 0.12, p[1] - 0.3, f"{energy(x):.0f}", pos="left")
        else:
            words(c, p[0] + 0.12, p[1] + 0.28, f"{energy(x):.0f}", pos="right")
    for v in (1.5, 2.0, 2.5, 3.0):
        x, y = f(760, v * FARADAY)
        c.segment((x, y), (x + 0.1, y), color="ink", width=0.8)
        words(c, x + 0.17, y, f"{v:.1f} V", pos="right")
    c.segment(f(760, 100), f(760, 330), color="ink", width=0.8)
