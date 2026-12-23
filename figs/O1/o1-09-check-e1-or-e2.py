"""O1, Chapter 9, fig:eli-check-e1. Four pieces of evidence for the check questions: which way do they speak for?"""

from _o1_09 import CENTRE, GO, IN, OUT, mark, number, page, put_sk, tint, way, words

from chb.figlib import FULL, figure


@figure("o1-09-check-e1-or-e2", size=(FULL, 3.1), kind="graph",
        alt="Four numbered boxes. 1: the rate against the amount of base is a line that starts at zero and rises. 2: two bars of the rate, with H and with D; the bar with H is 1.4 times as high. "
            "3: a chloride with a ring of six in which the only hydrogen atom next door on the more branched side stands on the same side as chlorine still gives the double bond on that side. "
            "4: a bromide and a chloride of the same carbon group give the same share of alkene.")
def check(c):
    page(c, FULL, 3.1)
    boxes = ((0.2, 4.1), (6.85, 4.1), (0.2, 0.25), (6.85, 0.25))
    for k, (x, y) in enumerate(boxes, 1):
        c.rounded_rect(x, y, x + 6.4, y + 3.55, 0.12, fill="white", color="light", width=0.9)
        number(c, x + 0.4, y + 3.15, k)
    x, y = boxes[0]
    o = (x + 2.0, y + 0.85)
    c.segment(o, (o[0] + 3.2, o[1]), color="ink", width=0.8)
    c.segment(o, (o[0], o[1] + 2.2), color="ink", width=0.8)
    c.segment(o, (o[0] + 2.9, o[1] + 2.0), color=IN, width=1.2)
    for n in range(4):
        c.circle((o[0] + n * 2.9 / 3, o[1] + n * 2.0 / 3), 0.09, fill=IN, color=None)
    words(c, o[0] + 1.6, y + 0.4, "amount of base", "mutedtext")
    words(c, o[0] - 0.2, o[1] + 1.9, "rate", "mutedtext", "left")
    x, y = boxes[1]
    for dx, name, value in ((2.3, "H", 1.4), (4.2, "D", 1.0)):
        up = y + 0.95 + 1.2 * value
        c.polygon([(x + dx - 0.5, y + 0.95), (x + dx + 0.5, y + 0.95), (x + dx + 0.5, up), (x + dx - 0.5, up)], fill=tint(GO, 0.6), color="ink", width=0.8)
        words(c, x + dx, y + 0.5, "with " + name, GO)
        words(c, x + dx, up + 0.27, "%.1f" % value)
    c.segment((x + 1.4, y + 0.95), (x + 5.1, y + 0.95), color="ink", width=0.8)
    words(c, x + 1.2, y + 2.55, "rate", "mutedtext", "left")
    x, y = boxes[2]
    put_sk(c, "1-chloro-2-methylcyclohexane-1s2s", x + 0.9, y + 1.8, 0.62)
    way(c, x + 2.95, y + 1.8, 0.9)
    words(c, x + 3.4, y + 1.35, "no base", "mutedtext")
    put_sk(c, "1-methylcyclohexene", x + 4.3, y + 1.8, 0.62)
    x, y = boxes[3]
    for dx, name, colour in ((2.3, "bromide", OUT), (4.2, "chloride", CENTRE)):
        c.polygon([(x + dx - 0.5, y + 0.95), (x + dx + 0.5, y + 0.95), (x + dx + 0.5, y + 2.4), (x + dx - 0.5, y + 2.4)], fill=tint(colour, 0.6), color="ink", width=0.8)
        words(c, x + dx, y + 0.5, "the " + name, colour)
    c.segment((x + 1.2, y + 0.95), (x + 5.3, y + 0.95), color="ink", width=0.8)
    words(c, x + 3.25, y + 2.95, "share of alkene", "mutedtext")
