"""O2, Chapter 3, fig:imi-check-form. Three bands of the imine of retinal, for the check."""
# the tops: 380 nm without a proton, 440 nm with a proton in solution, 498 nm in the pocket, from the sources of the text; the widths are drawn

from _o2_03 import FULL, axes, band, figure, np, page, tag

H = 2.3


@figure("o2-03-check-which-form", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A graph with the wavelength from 300 to 620 nanometres across and the light that is taken up. Three bands of the same height with the "
            "letters B, C and A from the left to the right. Their tops are at 380, 440 and 498 nanometres.")
def which_form(c):
    page(c, FULL, H)
    at = axes(c, (1.2, 1.2, 12.8, 4.7), (300, 620), (0, 1.1), range(300, 601, 50), (), "wavelength in nm", "light taken up")
    x = np.linspace(300, 620, 321)
    for nm, t, dash in ((380, "B", "solid"), (440, "C", "dashed"), (498, "A", "solid")):
        c.path([at(a, b) for a, b in zip(x, band(x, nm), strict=True)], color="ink", width=1.3, dash=dash)
        p = at(nm, 1)
        tag(c, p[0], p[1] + 0.36, t)
