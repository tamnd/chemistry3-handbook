"""O2, Chapter 3, fig:imi-three-waves. The imine of retinal without a proton, with a proton in solution, and with a proton in the pocket."""
# only the tops are measured (380, 440 and 498 nm, sources in the text); the widths are drawn by hand

from _o2_03 import FULL, IN, OUT, axes, band, figure, lines, np, page

H = 2.75


@figure("o2-03-three-wavelengths", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A graph with the wavelength from 300 to 620 nanometres across and the light that is taken up. Three bands of the same height and form. "
            "The first has its top at 380 nanometres: imine without a proton. The second at 440: with a proton, in solution. The third at 498: with a "
            "proton, in the pocket of the protein.")
def three_waves(c):
    page(c, FULL, H)
    at = axes(c, (0.9, 1.2, 12.9, 6.08), (300, 620), (0, 1.45), range(300, 601, 50), (), "wavelength in nm", "light taken up")
    x = np.linspace(300, 620, 321)
    for nm, colour, dash, rows, dx in ((380, OUT, "dash dot", ("no proton", "380"), -0.6), (440, IN, "dashed", ("proton,", "in solution", "440"), 0),
                                       (498, "accent", "solid", ("proton,", "in the pocket", "498"), 0.5)):
        c.path([at(a, b) for a, b in zip(x, band(x, nm), strict=True)], color=colour, width=1.5, dash=dash)
        p = at(nm, 1)
        c.segment(p, at(nm, 0), color=colour, width=0.6, dash="dotted")
        lines(c, p[0] + dx, p[1] + 0.12 + 0.2 * len(rows) + 0.05, rows, colour)
