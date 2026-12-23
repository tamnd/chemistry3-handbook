"""Q1, Chapter 12, fig:huc-error-beta. The size of beta from eight measurements of this chapter, and the wrong single line."""

from _q1_12 import FULL, GAIN, GREY, KINETIC, STRUT, frame, page

from chb.figlib import figure

EV, NM = 96.485, 1239.84
POINTS = (("benzene", 150.3 / 2, 75, 0), ("naphthalene", 262 / 3.683, 71, 0), ("butadiene", 17.0 / 0.4721, 36, 0), ("cyclohexadiene", 9.9 / 0.4721, 21, 0),
          ("ethene", NM / 171 / 2 * EV, 350, 1), ("butadiene", NM / 217 / 1.2361 * EV, 446, 1), ("hexatriene", NM / 252 / 0.8901 * EV, 533, 1),
          ("octatetraene", NM / 304 / 0.6946 * EV, 567, 1))


@figure("q1-12-error-beta-is-a-constant", size=(FULL, 3.05), kind="graph",
        alt="Eight points for the size of beta in kilojoules per mole. From heats: benzene 75, naphthalene 71, butadiene 36, cyclohexadiene 21. From light: ethene 350, butadiene 446, hexatriene 533, "
            "octatetraene 567. A dashed line at 75 is the wrong idea of one value for all.")
def constant(c):
    page(c, FULL, 3.05)
    f = frame(c, (0, 8), (0, 640), (1.45, 1.75, 13.0, 6.9))
    f.axes("", r"|\beta|", "", r"\mathrm{kJ/mol}", xticks=(), yticks=(0, 200, 400, 600))
    f.curve(((0, 8), (75, 75)), color=GREY, width=1.6, dash="dashed")
    c.text(tuple(f(1.95, 75)), STRUT + "one value for all: wrong", pos="above right", gap=2, color=GREY, size="footnotesize")
    for i, (name, v, printed, light) in enumerate(POINTS):
        assert abs(v - printed) < 1.0, (name, v)
        x, colour = i + 0.5, KINETIC if light else GAIN
        c.segment(tuple(f(x, 0)), tuple(f(x, v)), color=colour, width=0.8)
        f.point(x, v, color=colour, r=3.4)
        c.label(tuple(f(x, v)), str(printed), pos="right" if printed < 40 else "above", gap=5, size="footnotesize", tick=True)
        c.text((f(x, 0)[0], 1.45 if i % 2 == 0 else 1.08), STRUT + name, size="footnotesize")
    for a, b, words, colour in ((0.05, 3.95, "from heats", GAIN), (4.05, 7.95, "from light", KINETIC)):
        p, q = f(a, 0)[0], f(b, 0)[0]
        c.segment((p, 0.75), (q, 0.75), color=colour, width=1.2)
        c.text(((p + q) / 2, 0.4), STRUT + words, color=colour)
