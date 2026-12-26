"""O3, Chapter 5, fig:hid-four-proofs. Four kinds of evidence, each with its open question."""

from _o3 import GREY, STRUT
from _o3_05 import INKS, page
from _o3_ideas import box, card

from chb.figlib import FULL, figure


@figure("o3-05-four-proofs-of-a-hidden-one", size=(FULL, 2.25), kind="map",
        alt="Four cards in a row, from light to heavy: a bend or a brake, a colour or a band, a trap, an independent start. Under each card stands the question that it leaves open.")
def views(c):
    page(c, FULL, 2.25)
    cards = (("a trace", ("a bend or a brake", "in the rate"), ("What is it, and is", "it on the way?")), ("a sight", ("a colour or a band", "that comes and goes"), ("Is it on the way?",)),
             ("a trap", ("the same rate and", "a new product"), ("Was the free", "one caught?")), ("another start", ("the same products,", "constants that fit"), ("Does a second way", "run beside it?")))
    for k, (title, lines, ask) in enumerate(cards):
        x0 = 0.2 + 3.3 * k
        card(c, x0, 5.2, 3.16, 1.85, title, lines, INKS[k], number=str(k + 1))
        c.arrow((x0 + 1.58, 3.25), (x0 + 1.58, 2.75), color=GREY, width=1.0)
        box(c, x0 + 1.58, 2.05, 3.16, 1.25, ask, GREY)
    c.arrow((0.4, 0.95), (13.0, 0.95), color="ink", width=1.4)
    c.text((0.4, 0.5), STRUT + "light", pos="right", gap=0)
    c.text((13.0, 0.5), STRUT + "heavy", pos="left", gap=0)
