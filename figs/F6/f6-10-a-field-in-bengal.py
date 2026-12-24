"""F6, Chapter 10, fig:dye-beegah. One beegah in one year, in rupees, from the answer to question 3646."""

from _f6_10 import BLUE, FULL, GREY, INK, RICE, SLIP, Graph, bold, figure, page, rect, say, tint

ANNA = 1 / 16
COST, PAID = 13 + 6 * ANNA, 4.0
INDIGO, GRAIN = -(1 + 14 * ANNA), 10 + 7 * ANNA
assert (COST - PAID, GRAIN - INDIGO) == (9 + 6 * ANNA, 12 + 5 * ANNA)


@figure("f6-10-a-field-in-bengal", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left: two bars for indigo on good land. Cost 13 rupees 6 annas, payment 4 rupees; the gap is a loss of 9 rupees 6 annas. Right: two bars for one and the same field. Indigo goes below zero, a loss of 1 rupee 14 annas. Rice stands at "
            "10 rupees 7 annas. The step between them is 12 rupees 5 annas.")
def beegah(c):
    page(c, FULL, 2.9)
    g = Graph(c, (1.1, 0.95, 6.3, 6.35), (0, 3), (0, 15))
    g.frame(range(0, 15, 2))
    say(c, 3.7, 6.85, bold("good land, with indigo"), size="small")
    g.bar(0.35, 1.05, COST, GREY, 0.5)
    g.bar(1.35, 2.05, PAID, BLUE, 0.3)
    for u, v, words in ((0.7, COST, "13-6"), (1.7, PAID, "4-0")):
        say(c, g.x(u), g.y(v) + 0.25, words)
    for u, words in ((0.7, "cost"), (1.7, "payment")):
        say(c, g.x(u), 0.6, words)
    c.path([(g.x(1.15), g.y(COST)), (g.x(2.35), g.y(COST))], color=SLIP, width=1.0, dash="dashed")
    c.arrow((g.x(2.3), g.y(COST)), (g.x(2.3), g.y(PAID)), color=SLIP, width=1.6)
    c.path([(g.x(2.1), g.y(PAID)), (g.x(2.45), g.y(PAID))], color=SLIP, width=1.0, dash="dashed")
    say(c, g.x(2.4), g.y(9), ["loss", "9-6"], color=SLIP, pos="right", size="small")
    h = Graph(c, (8.1, 0.95, 13.3, 6.35), (0, 3), (-3, 12))
    h.frame([(v, f"$-${-v}" if v < 0 else str(v)) for v in range(-2, 13, 2)])
    say(c, 10.7, 6.85, bold("one field, two plants"), size="small")
    rect(c, h.x(0.35), h.y(INDIGO), h.x(1.05), h.y(0), BLUE, tint(BLUE, 0.3), 0.8)
    rect(c, h.x(1.35), h.y(0), h.x(2.05), h.y(GRAIN), RICE, tint(RICE, 0.35), 0.8)
    c.segment((8.1, h.y(0)), (13.3, h.y(0)), color=INK, width=1.2)
    say(c, h.x(0.7), h.y(0) + 0.27, "indigo")
    say(c, h.x(0.7), h.y(INDIGO) - 0.25, "loss 1-14", color=SLIP)
    say(c, h.x(1.7), h.y(GRAIN) + 0.25, "10-7")
    say(c, h.x(1.7), h.y(0) - 0.27, "rice")
    c.path([(h.x(1.1), h.y(INDIGO)), (h.x(2.4), h.y(INDIGO))], color=GREY, width=0.9, dash="dashed")
    c.arrow((h.x(2.3), h.y(INDIGO)), (h.x(2.3), h.y(GRAIN)), color=INK, width=1.6, both=True)
    say(c, h.x(2.4), h.y(5), ["12-5"], pos="right", size="small")
    say(c, 6.7, 0.18, "rupees for one beegah in one year; 13-6 means 13 rupees and 6 annas, and 16 annas are one rupee", color=GREY)
