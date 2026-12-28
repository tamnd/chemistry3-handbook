"""E3, Chapter 8. The three spectra. The places of the tops are published, the heights and widths are an idea."""

from _e3_08 import BRIGHT, BROWN, FULL, GREY, PURPLE, dashed, figure, graph, np, page, words


@figure("e3-08-three-spectra", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Three curves of absorbed light against the wavelength from 480 to 700 nm. Oxymyoglobin has two bands at 542 and "
             "582 nm, deoxymyoglobin one at 557 nm, metmyoglobin one at 503 nm and a weak one at 630 nm. All three cross at 525 "
             "nm.")
def three_spectra(c):
    page(c, FULL, 2.9)
    def bands(x, tops, floor):
        return floor + sum(h * np.exp(-0.5 * ((x - m) / w) ** 2) for m, w, h in tops)


    x = np.linspace(480, 700, 221)
    f = graph(c, (480, 700), (0, 1.4), (1.0, 1.15, 13.1, 6.5), (500, 525, 550, 575, 600, 625, 650, 675, 700), (0,), "wavelength / nm", "light taken up", yl=("0",))
    sets = (("oxymyoglobin", BRIGHT, ((542, 13, 1.0), (582, 9.5, 1.03)), 0.09), ("deoxymyoglobin", PURPLE, ((557, 28, 1.0),), 0.08),
            ("metmyoglobin", BROWN, ((503, 26, 1.0), (630, 17, 0.38)), 0.12))
    for name, color, tops, floor in sets:
        y = bands(x, tops, floor)
        y = 0.52 * y / bands(525.0, tops, floor)
        f.trace(x, y, color, 2.0)
    dashed(c, f.P((525, 0)), f.P((525, 1.4)), GREY)
    for (a, b), name, color in (((588, 1.07), "oxymyoglobin", BRIGHT), ((640, 0.36), "metmyoglobin", BROWN)):
        words(c, *f.P((a, b)), name, pos="right", color=color)
    words(c, *f.P((557, 1.27)), "deoxymyoglobin", color=PURPLE)
    c.segment(f.P((557, 1.2)), f.P((557, 0.97)), color=PURPLE, width=0.8)
    words(c, *f.P((522, 1.27)), "all cross at 525", pos="left", color="mutedtext")
