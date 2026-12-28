"""B2, Chapter 4, fig:nad-light-340. The band of NADH at 340 nm, a model from three measured numbers."""

from _b2_04 import ELECTRON, EPS, GREY, Plot, np, page
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-04-light-at-340", size=(FULL, H), kind="spectrum",
        alt="The coefficient of absorption against the wavelength from 290 to 420 nanometres. NADH has a round band with its top at 340 nanometres "
            "and 6220. Half of the height is 60 nanometres wide, from 310 to 370. The line of NAD plus runs along the bottom. To the right of 400 "
            "nanometres the eye can see.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.7, 1.15, 12.9, 5.7), (300, 430), (0, 7000))
    p.room(400, 430, GREY, 0.88)
    p.axes(range(300, 431, 20), (0, 2000, 4000, 6000), "wavelength in nm", r"$\varepsilon$ in L/(mol cm)")
    x = np.linspace(300, 430, 160)
    p.points(x, EPS * 2.0 ** (-(((x - 340) / 30) ** 2)), ELECTRON, 1.9)
    p.points((300, 430), (50, 50), GREY, 1.6)
    p.level(EPS / 2, 310, 370, ELECTRON, 0.9)
    p.upright(340, 0, EPS, ELECTRON, 0.8, "dotted")
    p.text(354, 3480, "60 nm")
    p.text(352, 6500, "NADH, top at 340 nm", ELECTRON, "right")
    p.text(343, 420, r"$\mathrm{NAD^+}$: nothing", "mutedtext", "right")
    p.text(415, 4700, "your eyes", "mutedtext")
    p.text(415, 4150, "see this", "mutedtext")
