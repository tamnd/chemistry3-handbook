"""F6, Chapter 11, fig:irb-absurd. Sodium and chlorine as a chemist of 1887 knew them, and the particles that Arrhenius wrote about."""

from _f6_11 import FULL, GREEN, GREY, INK, VIOLET, ball, beaker, bold, box, figure, page, rect, say, spots, tint


@figure("f6-11-why-it-was-absurd", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Left: a lump of grey metal with a flame on water, and a jar with green gas: sodium that burns on water, and chlorine that bites the lungs. Right: a glass of water with six violet particles with a plus and six green particles with a "
            "minus: sodium with a charge does not burn, chlorine with a charge has no smell.")
def absurd(c):
    page(c, FULL, 2.75)
    box(c, 0.05, 0.05, 6.55, 6.35, GREY, "white")
    box(c, 6.95, 0.05, 13.41, 6.35, GREY, "white")
    say(c, 3.3, 6.65, bold("What every chemist knew"), size="small")
    say(c, 10.18, 6.65, bold("What Arrhenius wrote about"), size="small")
    # sodium metal on water
    rect(c, 0.45, 2.1, 2.95, 3.4, None, "#EAF3FA", 0)
    c.path([(0.45, 4.1), (0.45, 2.1), (2.95, 2.1), (2.95, 4.1)], color=GREY, width=1.5)
    c.polygon([(1.4, 4.05), (1.3, 4.6), (1.55, 5.2), (1.7, 5.75), (1.9, 5.1), (2.12, 4.6), (2.0, 4.05)], color="#D97706", fill="#FCD34D", width=1.0)
    c.polygon([(1.3, 3.3), (2.05, 3.25), (2.2, 3.7), (1.95, 4.1), (1.45, 4.1), (1.2, 3.75)], color=INK, fill="#C5CBD3", width=1.0)
    say(c, 1.7, 1.55, [bold("sodium"), "a metal that burns", "on water"])
    # a jar of chlorine
    rect(c, 3.85, 2.1, 5.95, 4.9, GREY, tint("#84CC16", 0.55), 1.5)
    rect(c, 3.7, 4.9, 6.1, 5.2, GREY, "#F3F4F6", 1.2)
    say(c, 4.9, 1.55, [bold("chlorine"), "a green gas that", "bites the lungs"])
    # the glass with ions
    top = beaker(c, 8.0, 2.1, 12.4, 5.75, 0.9)
    for k, (x, y) in enumerate(spots(8.35, 2.45, 12.05, top - 0.35, 12, 0.72, 11)):
        ball(c, x, y, 0.23, "+" if k % 2 else "-", VIOLET if k % 2 else GREEN)
    ball(c, 7.45, 1.35, 0.2, "+", VIOLET)
    say(c, 7.8, 1.35, "charged sodium: does not burn", pos="right")
    ball(c, 7.45, 0.65, 0.2, "-", GREEN)
    say(c, 7.8, 0.65, "charged chlorine: has no smell", pos="right")
