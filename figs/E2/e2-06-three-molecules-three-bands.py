"""E2, Chapter 6: the places of the bands of three gases beside the light of the ground."""

from _e2_06 import BACK, FILL, FINE, FULL, GREY, HEAT, METHANE, STUFF, WATER, YELLOW, Plot, figure, np, page, planck, tint, words

H = 3.1


@figure("e2-06-three-molecules-three-bands", size=(FULL, H), kind="spectrum",
        alt="Above, a hill of light against the wavenumber from 0 to 2600 per centimetre, with its top near 560. Below it three rows. Carbon dioxide has lines at 667 and 2349, water a grey field from 0 to 500 and a line at 1595, methane a line at 1306. A pale stripe between 800 and 1200, in which none of them has a line, is named: the window.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.9, 3.6, 13.1, 7.0), (0, 2600), (0, 150))
    p.room(800, 1200, "#FCD34D", 0.7)
    nu = np.linspace(1, 2600, 500)
    c.polygon([p.at(0, 0)] + [p.at(a, b) for a, b in zip(nu, planck(nu, 288), strict=True)] + [p.at(2600, 0)], fill=tint(HEAT, 0.85), color=None, layer=FILL)
    p.points(nu, planck(nu, 288), HEAT, 1.5)
    p.axes(yticks=(0, 50, 100, 150))
    c.text((1.8, 7.35), r"\strut light of a black ground at 288 K, mW/(m² sr cm$^{-1}$)", pos="right", gap=0)
    p.text(1000, 137, "the window")
    low = Plot(c, (1.9, 1.25, 13.1, 3.45), (0, 2600), (0, 3))
    c.polygon([low.at(800, 0), low.at(1200, 0), low.at(1200, 3), low.at(800, 3)], fill=tint(YELLOW, 0.7), color=None, layer=BACK)
    c.polygon([low.at(0, 1.08), low.at(500, 1.08), low.at(500, 1.92), low.at(0, 1.92)], fill=tint(GREY, 0.6), color=None, layer=FILL)
    low.axes(range(0, 2601, 400), xlabel="wavenumber in 1/cm", left=False)
    for y, name, color, bands in ((2.5, "CO₂", STUFF, (667, 2349)), (1.5, "water", WATER, (1595,)), (0.5, "methane", METHANE, (1306,))):
        c.segment(low.at(0, y - 0.45), low.at(2600, y - 0.45), color="light", width=0.6)
        words(c, 1.75, low.at(0, y)[1], name, color, pos="left")
        for b in bands:
            low.upright(b, y - 0.42, y + 0.42, color, 2.6, "solid")
            low.text(b + 35, y, str(b), color, pos="right", size=FINE)
    low.text(250, 1.5, "by turning", size=FINE)
