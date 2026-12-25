"""P5, Chapter 1, fig:wlt-four-spectra. Four spectra of carbon monoxide, each with the axes of its trade."""

from _p5_01 import CO, FULL, JUMP, LOST, SHAKE, TURN, co_comb, figure, page, say, says, turning_lines

H = 3.6
BANDS = ((154.4, 0.75), (151.0, 1.0), (147.8, 0.95), (144.8, 0.7))
OUT = ((14.01, 1.0, 0), (16.54, 0.25, 0), (16.73, 0.55, 1), (16.92, 0.42, 1), (19.67, 0.5, 0))


@figure("p5-01-four-spectra-one-page", size=(FULL, H), kind="graph",
        alt="Four spectra of carbon monoxide. First, lines that stand up at equal distances of 115 gigahertz. Second, a comb that hangs down from wavenumber 2240 on the left to 2020 on the right. Third, four steps at 154.4, 151.0, 147.8 and 144.8 nanometres. Fourth, three groups of electrons at 14.01, 16.54 and 19.67 electronvolts.")
def draw(c):
    page(c, FULL, H)
    lines = [(29.9792458 * place, s) for _, place, s in turning_lines(CO.b(), 298.0, CO.d)]
    assert abs(lines[0][0] - 115.3) < 0.1
    views = ((0.4, 5.45, "it turns", TURN, "frequency, GHz", (0, 1500), (0, 500, 1000, 1500)), (7.2, 5.45, "it shakes", SHAKE, "wavenumber, $\\text{cm}^{-1}$", (2250, 2010), (2200, 2140, 2080, 2020)),
             (0.4, 0.95, "an electron is lifted", JUMP, "wavelength, nm", (142, 157), (145, 150, 155)), (7.2, 0.95, "an electron leaves", LOST, "energy to pull it out, eV", (13, 21), (14, 16, 18, 20)))
    for k, (x0, y0, words, colour, unit, (a, b), ticks) in enumerate(views):
        def x(v, x0=x0, a=a, b=b):
            return x0 + 5.9 * (v - a) / (b - a)
        c.arrow((x0 - 0.1, y0), (x0 + 6.2, y0), width=0.8)
        for t in ticks:
            c.tick((x(t), y0), (0, 1))
            say(c, x(t), y0 - 0.26, f"{t:g}", pos="center", size="footnotesize")
        say(c, x0 + 6.2, y0 - 0.65, unit, pos="left", color="mutedtext", size="footnotesize")
        say(c, x0, y0 + 3.25, words, color=colour, size="normalsize")
        if k == 0:
            for place, s in lines:
                if place < b:
                    c.segment((x(place), y0), (x(place), y0 + 2.6 * s), color=colour, width=1.6)
        elif k == 1:
            c.segment((x(a), y0 + 2.6), (x(b), y0 + 2.6), color="muted", width=0.6)
            for _, place, s in co_comb():
                c.segment((x(place), y0 + 2.6), (x(place), y0 + 2.6 - 2.3 * s), color=colour, width=1.0)
        elif k == 2:
            for place, s in BANDS:                                  # a sharp head at short waves and a tail to long ones
                c.path([(x(place), y0), (x(place), y0 + 2.3 * s), (x(place + 0.25), y0 + 1.0 * s), (x(place + 0.7), y0 + 0.3 * s), (x(place + 1.3), y0)], color=colour, width=1.4)
                say(c, x(place), y0 + 2.3 * s + 0.25, f"{place}", pos="center", size="footnotesize", color=colour)
        else:
            for place, s, small in OUT:
                c.segment((x(place), y0), (x(place), y0 + 2.3 * s), color=colour, width=1.4 if small else 2.4)
                if not small:
                    left = place == 16.54                           # two high lines stand at its right
                    say(c, x(place) - (0.12 if left else 0), y0 + 2.3 * s + (-0.1 if left else 0.25), f"{place}", pos="left" if left else "center", size="footnotesize")
    say(c, 0.3, 0.12, "heights drawn", color="mutedtext", size="footnotesize")
