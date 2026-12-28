"""Q2, Chapter 9, fig:spr-fit. The seven points of GFN2-xTB and the three cosines through them."""

from _q2_09 import BY_XTB, FIELD, FULL, GREY, HEIGHTS, REST, SMALL, TURN, XTB, computed, graph, page, through, twist, words

from chb.figlib import figure


@figure("q2-09-fit-the-twist", size=(FULL, 2.9), kind="graph",
        alt="Energy of butane against the angle of twist from 0 to 180 degrees. Seven open rings at 20.7, 12.0, 2.9, 5.4, 10.7, 5.3 and "
            "0 kilojoules per mole, and a curve of three cosines through them. The heights are 8.21, minus 4.72 and 12.17, and the rest "
            "is 0.26 kilojoules per mole.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.2, 1.35, 8.9, 6.5), (0, 180), (0, 22), range(0, 181, 30), (0, 5, 10, 15, 20), "angle of twist / degree", "energy above the anti shape / (kJ/mol)")
    through(c, f, [(a, twist(a, HEIGHTS)) for a in range(0, 181, 2)], width=1.8)
    computed(c, [f(a, e) for a, e in zip(TURN[::2], BY_XTB[::2])], color=XTB, r=0.1)
    assert [round(e, 1) for e in BY_XTB[::2]] == [20.7, 12.0, 2.9, 5.4, 10.7, 5.3, 0.0]
    for i, (v, s) in enumerate(zip(HEIGHTS, ("one hill", "two hills", "three hills"))):
        y = 5.35 - 0.95 * i
        words(c, 9.4, y, f"$V_{i + 1}$", pos="right", color=FIELD)
        words(c, 11.35, y, (f"{v:.2f}" if v > 0 else f"$-${-v:.2f}"), pos="left")
        words(c, 11.5, y, "kJ/mol", pos="right")
        words(c, 9.4, y - 0.42, s, pos="right", color=GREY, size=SMALL)
    words(c, 9.4, 2.1, f"rest {REST:.2f} kJ/mol", pos="right")
