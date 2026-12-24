"""E2, Chapter 6: the measured infrared light of the earth over the Niger, with the light of three black bodies."""

from _e2_06 import COMPUTED, FINE, FULL, INK, STUFF, Plot, figure, niger, np, page, planck

H = 3.2


@figure("e2-06-earth-from-space", size=(FULL, H), kind="spectrum",
        alt="A graph of the light against the wavenumber from 400 to 1600 per centimetre. A dark measured line follows the thin line of 320 kelvin between 800 and 1000, falls into a deep bite at 667 down to the line of 215 kelvin, and has a smaller bite near 1040, named ozone. Beyond 1200 it lies near the line of 260 kelvin, named water, with a dip near 1306, named methane.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 12.2, 7.35), (400, 1600), (0, 180))
    p.axes(range(400, 1601, 200), range(0, 181, 30), xlabel="wavenumber in 1/cm")
    c.text((0.4, 7.75), r"\strut light in mW/(m² sr cm$^{-1}$)", pos="right", gap=0)
    p.room(633, 701, STUFF, 0.88)
    nu = np.linspace(400, 1600, 300)
    for t in (320, 260, 215):
        p.points(nu, planck(nu, t), COMPUTED, 0.8)
    for t, x, up in ((320, 1330, 6), (260, 505, 8), (215, 505, 8)):
        p.text(x, float(planck(x, t)) + up, f"{t} K", COMPUTED, pos="right" if t == 320 else "center", size=FINE)
    p.points(*niger(), INK, 1.4)
    p.text(667, 172, "CO₂", STUFF)
    p.text(900, 139, "the hot ground, through the window")
    p.show("ozone", (1075, 38), 1042, 68, pos="below")
    p.show("methane", (1345, 72), 1306, 22)
    p.text(1500, 42, "water")
    c.segment(p.at(1400, 32), p.at(1600, 32), color="muted", width=0.7)
