"""A2, Chapter 9, fig:exh-acid-edge. The left part of the measured sheet of 4-hydroxybenzoic acid in DMSO, at two scales."""

from _a2_09 import AXIS, FULL, GREY, PROTON, STRUT, WIDE, WRONG, Sheet, draw, figure, page, points, tint, trace

EDGE = points(583)[0].max()
assert 11.4 < EDGE < 11.8


@figure("a2-09-acid-behind-the-edge", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="Two strips of one proton spectrum from 13.5 to 6 ppm. Above, two tall signals at 7.8 and 6.8 with 2 H each. Below, at six times the scale, a low and wide "
            "hill at 10.2 with 1 H. To the left of 11.6 ppm both strips are grey, with the words: never asked. The skeleton of the molecule has an OH and an acid group.")
def acid(c):
    page(c, FULL, 3.4)
    for k, (y0, high, cut) in enumerate(((5.1, 3.0, 1.0), (1.25, 2.8, 1.0 / 6))):
        s = Sheet(c, (0.3, WIDE - 0.3, y0, y0 + high), 13.5, 6, "proton", range(6, 14) if k else (), AXIS if k else "", mark=False)
        c.polygon([(s.x(13.5), y0), (s.x(EDGE), y0), (s.x(EDGE), y0 + high), (s.x(13.5), y0 + high)], color=GREY, fill=tint(GREY, 0.8), width=0.5)
        c.text((s.x((13.5 + EDGE) / 2), y0 + high / 2), STRUT + "never asked", color="ink")
        trace(c, s, 583, cut=cut, top=0.72, width=1.1)
        c.text((s.x(11.4), y0 + high - 0.3), STRUT + ("the same, six times as high" if k else "as measured"), pos="right", gap=0, color="mutedtext")
        if k:
            s.name(10.2, 0.2, "10.2, one H", colour=WRONG)
        else:
            s.name(7.79, 0.74, "two H", colour=PROTON)
            s.name(6.82, 0.74, "two H", colour=PROTON)
            draw(c, "4-hydroxybenzoic-acid", s.x(9.55), y0 + 1.25, bond=0.62)
