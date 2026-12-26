"""P5, Chapter 4, fig:shk-how-deep. Three answers for the energy that breaks hydrogen chloride from its lowest state."""

from _p5_04 import (
    FULL,
    GREY,
    KJ,
    RIGHT,
    SHAKE,
    Frame,
    across,
    figure,
    page,
    places,
    rung,
    say,
    says,
    tint,
    valley,
)

H = 1.95


@figure("p5-04-how-deep-is-it", size=(FULL, H), kind="graph",
        alt="Three horizontal bars in kilojoule per mole. Four measured steps reach 131. Two lines and the curve of Morse promise 497. The heats give 428.")
def draw(c):
    page(c, FULL, H)
    h = valley("HCl")
    f = Frame(c, (0, 550), (0, 3), (4.6, 1.3, 12.6, 4.6))
    across(c, f, (0, 100, 200, 300, 400, 500), "energy, kJ/mol")
    c.segment(f(0, 0), f(0, 3), width=0.9)
    rows = ((places("HCl")[3] * KJ, "four measured steps", GREY), ((h.depth - rung(h.w, h.x, 0)) * KJ, "two lines and Morse", SHAKE), (427.8, "from heats", RIGHT))
    assert [round(r[0]) for r in rows] == [131, 497, 428]
    for k, (e, words, colour) in enumerate(rows):
        y = 2.5 - k
        c.polygon([f(0, y - 0.3), f(e, y - 0.3), f(e, y + 0.3), f(0, y + 0.3)], color=colour, width=1.0, fill=tint(colour, 0.7), dash="dashed" if k == 1 else "solid")
        say(c, *(f(0, y) - (0.2, 0)), words, pos="left", size="normalsize")
        say(c, *(f(e, y) + (0.15, 0)), str(round(e)), size="normalsize", color=colour)
    says(c, 4.4, 0.3, "measured, but for the middle bar")
