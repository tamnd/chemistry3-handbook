"""B2, Chapter 13, levels tell the gate."""

from _b2_13 import CLOSED, GATE, GREY, graph, levels, lines, page, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-13-levels-tell-the-gate", size=(FULL, H), kind="graph",
        alt="The amounts in four rooms between three gates. Before: 180, 60, 30 and 0. After gate 2 has closed to a quarter: 180, 100, 20 and 0. An arrow points up in the room in front of gate 2 and down in the room behind it.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 4), (0, 200), (1.4, 1.3, 12.9, 5.8), (), range(0, 201, 50), "", "amount")
    a, b = levels(12, 3, 3), levels(12, 12, 3)
    assert (a, b) == ([180, 60, 30, 0], [180, 100, 20, 0])
    for k in (1, 2, 3):
        c.segment(f(k, 0), f(k, 200), color=GATE, width=2.4, dash="solid" if k != 2 else "dashed")
        words(c, f(k, 0)[0], 0.9, f"gate {k}", GATE)
    words(c, f(2, 0)[0], 0.45, "closes", CLOSED)
    for v, ink, wide in ((a, GREY, 1.8), (b, CLOSED, 2.4)):
        for k, h in enumerate(v):
            c.segment(f(k + 0.04, h), f(k + 0.96, h), color=ink, width=wide)
    c.arrow(f(1.5, 64), f(1.5, 98), color=CLOSED, width=1.6)
    c.arrow(f(2.3, 56), f(2.3, 33), color=CLOSED, width=1.6)
    for k, up in ((1, 1), (2, -1)):
        words(c, f(k + 0.75, 0)[0], f(0, a[k] - 11 * up)[1], f"{a[k]:.0f}", GREY)
        words(c, f(k + 0.75, 0)[0], f(0, b[k] + 11 * up if up > 0 else b[k] - 10)[1], f"{b[k]:.0f}", CLOSED)
    words(c, f(0.5, 0)[0], f(0, 191)[1], "180 stays")
    c.polygon([f(3.12, 128), f(3.9, 128), f(3.9, 155), f(3.12, 155)], fill="white", color=None)
    lines(c, f(3.5, 0)[0], f(0, 140)[1], ["flux 10 before", "flux 6.7 after"])
