"""P6, Chapter 4, fig:mon-chairs. Ten million states and one atom."""

from _p6_04 import ENERGY, FULL, GREY, MARK, SMALL, WAY, card, page, rect, states, words

from chb.figlib import figure


@figure("p6-04-states-for-each-atom", size=(FULL, 2.7), kind="drawing",
        alt="A square of 100 times 100 tiny fields. One field is marked and enlarged beside it: it holds 25 rows of 40 dots, "
            "a thousand states, and one of the dots is full. All fields together are ten million states for one atom.")
def f(c):
    page(c, FULL, 2.7)
    assert round(states("Ar") / 1e7, 2) == 1.01
    x0, y0, a = 0.5, 0.6, 0.0575
    for i in range(101):
        w = 0.5 if i % 10 == 0 else 0.15
        c.segment((x0 + a * i, y0), (x0 + a * i, y0 + 100 * a), color=GREY, width=w)
        c.segment((x0, y0 + a * i), (x0 + 100 * a, y0 + a * i), color=GREY, width=w)
    fx, fy = x0 + 63 * a, y0 + 71 * a
    rect(c, fx, fy, fx + a, fy + a, color=ENERGY, fill=ENERGY, k=0.0, width=0.6, layer=MARK)
    c.circle((fx + a / 2, fy + a / 2), 0.22, color=ENERGY, width=1.0)
    words(c, 3.4, 0.25, r"$100\times100$ fields", size=SMALL)
    u0, v0, s = 8.0, 2.75, 0.115
    rect(c, u0, v0, u0 + 41 * s, v0 + 26 * s, color=ENERGY, width=1.0)
    c.segment((fx + 0.17, fy + 0.22), (u0, v0 + 26 * s), color=ENERGY, width=0.6)
    c.segment((fx + 0.17, fy - 0.15), (u0, v0), color=ENERGY, width=0.6)
    for i in range(40):
        for j in range(25):
            here = (i, j) == (27, 15)
            c.circle((u0 + s * (i + 1), v0 + s * (j + 1)), 0.075 if here else 0.028, color=WAY if here else GREY, width=0.4,
                     fill=WAY if here else "white", layer=MARK)
    words(c, u0 + 20.5 * s, v0 + 26 * s + 0.35, "one field: 1000 states", size=SMALL, color=ENERGY)
    card(c, 8.0, 0.7, 12.7, 1.9, ["one atom of argon", "and ten million states"], color=WAY)
