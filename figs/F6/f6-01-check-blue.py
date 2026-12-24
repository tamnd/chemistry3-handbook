"""F6, Chapter 1, fig:fcm-check-blue. The oxides in three pieces of a blue, in percent of the mass, for a check."""

from _f6_01 import BLUE, ch, FULL, GREY, STONE, figure, page, say, tint

PIECES = (("A", 14.9, 21.2), ("B", 14.0, 12.0), ("C", 7.0, 19.0))
X0, X1 = 1.0, 13.0
LIME = "#B45309"


@figure("f6-01-check-blue", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Three bars in percent of the mass. Piece A: calcium oxide 14.9, copper oxide 21.2, silicon dioxide 63.9. Piece B: 14, 12 and 74. Piece C: 7, 19 and 74.")
def blue(c):
    page(c, FULL, 2.0)
    at = lambda v: X0 + v / 100 * (X1 - X0)
    for x, words, colour in ((1.0, ch("CaO"), LIME), (2.9, ch("CuO"), BLUE), (4.9, ch("SiO2"), GREY)):
        c.polygon([(x, 4.45), (x + 0.35, 4.45), (x + 0.35, 4.75), (x, 4.75)], color=colour, fill=tint(colour, 0.5), width=0.8)
        say(c, x + 0.5, 4.6, words, pos="right")
    for k, (name, ca, cu) in enumerate(PIECES):
        y, a = 3.55 - 1.05 * k, 0
        si = round(100 - ca - cu, 1)
        say(c, 0.5, y, rf"\textbf{{{name}}}")
        for v, colour in ((ca, LIME), (cu, BLUE), (si, STONE)):
            c.polygon([(at(a), y - 0.32), (at(a + v), y - 0.32), (at(a + v), y + 0.32), (at(a), y + 0.32)], color=colour if colour != STONE else GREY, fill=tint(colour, 0.6), width=0.9)
            say(c, at(a + v / 2), y, f"{v:g}")
            a += v
    say(c, 7.0, 0.4, "percent of the mass", color=GREY)
