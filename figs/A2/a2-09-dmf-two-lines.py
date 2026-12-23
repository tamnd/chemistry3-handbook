"""A2, Chapter 9, fig:exh-dmf-two-lines. The measured sheet of N,N-dimethylmethanamide in deuterated benzene."""

from _a2_09 import AXIS, FULL, GREY, PROTON, STRUT, WIDE, Sheet, draw, figure, page, trace


@figure("a2-09-dmf-two-lines", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="A proton spectrum from 8.5 to 0.8 ppm. A small line stands at 7.66 with the name H on C=O, the solvent stands beside it at 7.2, and two tall lines of about "
            "equal height stand at 2.38 and 1.88, each with the name CH3. A small line at 1.19 has a question mark. The skeleton of the molecule stands in the middle.")
def two_lines(c):
    page(c, FULL, 2.7)
    s = Sheet(c, (0.3, WIDE - 0.3, 1.25, 6.6), 8.5, 0.8, "proton", range(1, 9), AXIS, mark=False)
    trace(c, s, 709, cut=0.9, top=0.72)
    for at, up, w, ink, dx in ((7.66, 0.42, "H on C=O", PROTON, -0.1), (2.38, 0.86, "2.38", PROTON, 0), (1.88, 0.86, "1.88", PROTON, 0),
                               (2.13, 0.94, r"CH$_3$ and CH$_3$", PROTON, 0), (1.19, 0.17, "?", GREY, 0), (6.75, 0.3, "solvent", GREY, 0.25)):
        s.name(at, up, w, colour=ink, dx=dx, dy=0.1)
    draw(c, "n-n-dimethylmethanamide", s.x(4.7), s.y(0.5), bond=1.0)
    c.text((s.x(4.7), s.y(0.2)), STRUT + "25 °C", color="mutedtext")
