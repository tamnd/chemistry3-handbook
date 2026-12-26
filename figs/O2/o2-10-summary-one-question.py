"""O2, Chapter 10, fig:dir-summary. One question about the guest and its three answers."""

from _o2 import page
from _o2_10 import CENTRE, GREY, IN, OUT, Ring, heading, say, tint

from chb.figlib import FULL, figure

H = 3.4
COLUMNS = (("it helps", CENTRE, ("NH$_2$, OH, OCH$_3$", "CH$_3$, C(CH$_3$)$_3$"), "faster than benzene", (2, 4, 6), r"\textit{ortho} and \textit{para}"),
           ("it helps, but it pulls more", IN, ("Cl, Br, I", "a halogen"), "slower than benzene", (2, 4, 6), r"\textit{ortho} and \textit{para}"),
           ("it harms", OUT, ("CO$_2$CH$_3$, SO$_3$H", r"N(CH$_3$)$_3^+$"), "slower than benzene", (3, 5), r"\textit{meta}"))


@figure("o2-10-summary-one-question", size=(FULL, H), aspect="auto", kind="drawing",
        alt="At the top the question: the plus stands under the guest, what does the guest do? Three ways lead down. It helps: OCH3 or CH3, faster than benzene, ortho and para. It helps, but it pulls more: a halogen, slower than benzene, ortho and para. It harms: CO2CH3, SO3H or N(CH3)3 with a plus, slower than benzene, meta.")
def question(c):
    page(c, FULL, H)
    c.rounded_rect(1.9, 7.65, 11.56, 8.4, 0.15, color="ink", width=1.0, fill="white")
    say(c, 6.73, 8.02, "The plus stands under the guest. What does the guest do?")
    for k, (answer, colour, guests, fast, places, where) in enumerate(COLUMNS):
        x = 2.25 + 4.48 * k
        c.path([(6.73 + 2.6 * (k - 1), 7.6), (x, 6.75)], color=colour, width=1.4, arrow="->")
        c.rounded_rect(x - 2.15, 0.15, x + 2.15, 6.65, 0.15, color=colour, width=1.1, fill=tint(colour, 0.95), layer=0)
        heading(c, x, 6.2, answer, colour)
        for n, words in enumerate(guests):
            say(c, x, 5.55 - 0.48 * n, words)
        r = Ring(c, x, 3.15, 0.6)
        c.segment(r[1], r.out(1, 0.7), color="ink", width=0.9)
        c.circle(r.out(1, 0.95), 0.15, color=GREY, width=0.8, fill="white")
        for n in places:
            c.circle(r.out(n, 0.33), 0.17, color="ink", width=0.7, fill=colour)
        say(c, x, 1.35, where)
        say(c, x, 0.7, fast)
