"""B3, Chapter 5, fig:dmg-two-t. The two formulas are counted and are equal."""

from _b3 import page, tint
from _b3_05 import block, sugar_ring, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-05-two-t-joined", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="On the left two T stand face to face, each with a double bond between carbon 5 and carbon 6 drawn in red. An arrow with the word light leads to the right, where two red single bonds join carbon 5 to carbon 5 and carbon 6 to carbon 6 and make a ring of four.")
def two_t_joined(c):
    page(c, FULL, 2.0)
    s = 0.72
    one = block(3.2, 2.0, s, gap=2.0, joined=())
    two = block(10.6, 2.0, s)
    if one.formula(("C1'", "C1'b")) != two.formula(("C1'", "C1'b")):
        raise ValueError("something came or left")
    for m, hot in ((one, {("C5", "C6"), ("C5b", "C6b")}), (two, {("C5", "C5b"), ("C6", "C6b")})):
        m.draw(c, hot=hot, fill=tint(FILL["T"], 0.82), hide=("C1'", "C1'b"), side={"C7": "left", "C7b": "right"})
        for b in ("", "b"):
            p = m.at["N1" + b]
            c.segment((p[0], p[1] - 0.18), (p[0], p[1] - 0.6), color="ink", width=1.0)
            sugar_ring(c, p[0], p[1] - 0.6, (p[0], p[1]))
    c.arrow((6.3, 2.3), (7.5, 2.3), color="#6D28D9", width=1.8)
    words(c, 6.9, 2.65, "light", colour="#6D28D9")
    for m, names in ((one, ("C5", "C6", "C5b", "C6b")), (two, ("C5", "C6", "C5b", "C6b"))):
        for a in names:
            p = m.at[a]
            inside = -1 if a.endswith("b") else 1
            d = (inside * 0.2, 0.0) if m is one else (-inside * 0.2, -0.2 if "5" in a else 0.2)
            words(c, p[0] + d[0], p[1] + d[1], a[1], colour="mutedtext")
