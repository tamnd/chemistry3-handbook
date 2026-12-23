"""O1, Chapter 6, fig:mir-letter-light. The letter comes from a list of ranks and a drawing, the sign from a tube with light."""

from _o1_06 import IN, OUT, cross, dial, grey, lamp, mid, named, page, side_film, sweep, tint, tube, words

from chb.figlib import FULL, figure, molecules

COLOURS = "real"


@figure("o1-06-error-r-is-right", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="At the left a drawing of a molecule with a list of ranks leads to a letter, R or S. At the right a lamp, a tube and a dial lead to a sign, "
            "plus or minus. Between the letter and the sign stands a cross. Below, limonene R and plus, ibuprofen S and plus.")
def letter_and_sign(c):
    page(c, FULL, 2.7)
    for x0, x1, colour in ((0.15, 5.45, IN), (8.0, 13.3, OUT)):
        c.rounded_rect(x0, 2.5, x1, 6.7, 0.12, fill=tint(colour, 0.94), color=colour, width=0.8, layer=0)
    words(c, 2.8, 6.3, "a drawing and a list of ranks", IN)
    mid(c, molecules.structure("structures/2-bromobutane-r.yaml"), 1.75, 4.6, 0.75)
    c.fixed = 0
    for k, t in enumerate(("1\\quad Br", r"2\quad $\mathrm{CH_2CH_3}$", r"3\quad $\mathrm{CH_3}$", "4\\quad H")):
        words(c, 3.6, 5.45 - 0.5 * k, t, pos="right")
    words(c, 2.8, 2.95, "the letter: " + named("R") + " or " + named("S"), IN)
    words(c, 10.65, 6.3, "a tube and a lamp", OUT)
    lamp(c, 8.75, 4.7, 0.24)
    side_film(c, 9.5, 4.7, 0.5)
    c.segment((9.0, 4.7), (11.9, 4.7), color=tint(OUT, 0.45), width=2.2, layer=0)
    tube(c, 9.95, 11.5, 4.7, 0.3)
    dial(c, 12.4, 4.7, 30, 0.5, ghost=0)
    sweep(c, 12.4, 4.7, 0.64, 0, 30)
    words(c, 10.65, 2.95, "the sign: $(+)$ or $(-)$", OUT)
    c.segment((5.65, 4.7), (7.8, 4.7), color="muted", width=1.2, dash="dashed")
    cross(c, 6.73, 4.7, 0.3, width=2.6)
    grey(c, 6.73, 3.95, "no way across")
    for x, text in ((3.6, named("R") + r"-limonene is $(+)$"), (9.85, named("S") + r"-ibuprofen is $(+)$")):
        words(c, x, 1.5, text)
    grey(c, 6.73, 0.6, "two letters, one sign")
