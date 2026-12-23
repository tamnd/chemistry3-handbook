"""A2, Chapter 7, fig:shi-inside-and-outside. [18]Annulene and its two signals at -60 degrees."""

from _a2_07 import ALIEN, FULL, PROTON, STRUT, Sheet, annulene, figure, page


@figure("a2-07-inside-and-outside", size=(FULL, 2.85), aspect="auto", kind="structure",
        alt="On the left the large ring of eighteen carbon atoms, with twelve hydrogens outside in blue and six inside in red. On the right "
            "a sheet from 10 to minus 4 ppm: a tall signal of the twelve outer hydrogens at 9.25 and one of the six inner ones at minus 2.9.")
def inside(c):
    page(c, FULL, 2.85)
    annulene(c, 3.35, 3.6, 0.82)
    s = Sheet(c, (7.2, 13.2, 1.15, 5.6), 10, -4, "proton", (10, 8, 6, 4, 2, 0, -2, -4), "shift in ppm", mark=False)
    for v, h, words, ink, dx in ((9.25, 0.8, "12 H outside", PROTON, 0.95), (-2.9, 0.4, "6 H inside", ALIEN, -0.25)):
        s.bar(v, h, colour=ink, width=2.4)
        s.name(v, h, words, colour=ink, dx=dx, dy=0.65)
        s.name(v, h, f"{v:g}".replace("-", "$-$"), colour=ink)
    c.segment((s.x(0), s.y(0)), (s.x(0), s.y(0.42)), color="muted", width=0.8, dash="dashed")
    c.text((s.x(0), s.y(0.49)), STRUT + "zero", color="mutedtext")
