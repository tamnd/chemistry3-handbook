"""E2, Chapter 6: the same measured spectrum with three marked places and thin lines for four temperatures."""

from _e2_06 import COMPUTED, FINE, FULL, INK, STUFF, Plot, figure, niger, np, page, planck

H = 3.0


@figure("e2-06-check-window", size=(FULL, H), kind="spectrum",
        alt="The measured spectrum over the Niger again. Thin lines show black bodies at 320, 290, 255 and 215 kelvin. Three dots are marked: C near 690 in the bite on the lowest thin line, A near 1180 just under the highest, and B near 1400 close to the line of 255 kelvin.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 12.2, 6.9), (400, 1600), (0, 200))
    p.axes(range(400, 1601, 200), range(0, 201, 40), xlabel="wavenumber in 1/cm")
    c.text((0.4, 7.3), r"\strut light in mW/(m² sr cm$^{-1}$)", pos="right", gap=0)
    nu = np.linspace(400, 1600, 300)
    for t in (320, 290, 255, 215):
        p.points(nu, planck(nu, t), COMPUTED, 0.8)
    for t, x, up in ((320, 1330, 11), (290, 880, 10), (255, 880, 9), (215, 880, 8)):
        p.text(x, float(planck(x, t)) + up, f"{t} K", COMPUTED, size=FINE)
    x, y = niger()
    p.points(x, y, INK, 1.4)
    for name, a, side in (("A", 1180, 14), ("B", 1400, 14), ("C", 687, -11)):
        v = float(np.interp(a, x, y))
        p.dots([a], [v], 3.2, STUFF)
        p.text(a + (12 if name != "C" else 0), v + side, name, STUFF)
