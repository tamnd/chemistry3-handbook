"""P1, Chapter 5, fig:lin-summary-three-views. The chapter in one picture: the four lines, the four jumps that make them, and
the two rules."""

from _p1_05 import CODES, HC, Strip, colour, level, line_h, wave

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
for _n, (_w, _) in zip((3, 4, 5, 6), CODES["H"], strict=True):
    assert abs(HC / (level(_n) - level(2)) - line_h(2, _n)) < 0.05 and abs(line_h(2, _n) / 1.000277 - _w) < 0.02


@figure("p1-05-summary-three-views", size=(FULL, 2.7), kind="three-views",
        alt="Three pictures. A dark strip with one red, one blue green and two violet lines. A ladder of the levels 1 to 6 of "
            "hydrogen with four arrows that end on level 2, each in the colour of its line. Three formulas: the "
            "energy of a photon is the difference of two levels, and it is h c divided by the wavelength; and the level n is minus 13.598 electronvolts divided by n squared.")
def summary_three_views(c):
    for x, words in ((2.0, "what you see"), (6.8, "what the atoms do"), (11.4, "what the symbols say")):
        c.text((x, 5.6), words)
    s = Strip(c, 0.1, 3.9, 2.2, 3.4, lo=390, hi=680).ground().lines(CODES["H"], width=2.0)
    s.scale((400, 500, 600), words=False)
    c.text((2.0, 1.3), "wavelength in nm", pos="center", size="footnotesize")
    # not to scale at the bottom: the level 1 is drawn under a cut
    x0, x1 = 5.5, 8.4
    ys = {2: 1.6, 3: 3.55, 4: 4.2, 5: 4.5, 6: 4.68}
    for n, y in ys.items():
        c.segment((x0, y), (x1, y), color="ink", width=1.4 if n == 2 else 1.0)
    for n in (2, 3, 4):
        c.label((x0, ys[n]), f"n = {n}", pos="left", gap=3, size="footnotesize")
    c.label((x0, 0.55), "n = 1", pos="left", gap=3, size="footnotesize")
    c.segment((x0, 0.55), (x1, 0.55), color="ink", width=1.4)
    for d in (0.98, 1.12):
        c.segment((x0 - 0.02, d - 0.06), (x0 + 0.3, d + 0.06), color="muted", width=0.8)
        c.segment((x1 - 0.3, d - 0.06), (x1 + 0.02, d + 0.06), color="muted", width=0.8)
    for k, (n, (w, _)) in enumerate(zip((3, 4, 5, 6), CODES["H"], strict=True)):
        x = x0 + 0.45 + 0.65 * k
        c.arrow((x, ys[n]), (x, ys[2] + 0.05), color=colour(w), width=1.6)
    wave(c, 8.45, 9.15, 2.6, 0.1, 0.24, color=colour(656), width=1.1)
    c.arrow((9.13, 2.6), (9.4, 2.6), color=colour(656), width=1.1)
    c.text((6.95, 5.0), "a jump down gives one photon", pos="center", size="footnotesize")
    c.label((11.5, 4.1), r"h\nu = E_\mathrm{upper} - E_\mathrm{lower}", pos="center")
    c.label((11.5, 3.0), r"E_n = -\frac{13.598\ \mathrm{eV}}{n^2}", pos="center")
    c.label((11.5, 1.8), r"h\nu = \frac{hc}{\lambda}", pos="center")
