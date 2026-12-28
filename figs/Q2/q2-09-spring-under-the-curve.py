"""Q2, Chapter 9, fig:spr-spring-under. The computed curve of the bond of ethane and its best spring."""

from _q2_09 import BACK, ETHANE, FIELD, FULL, SPRING, XTB, computed, graph, page, through, tint, words

from chb.figlib import figure


@figure("q2-09-spring-under-the-curve", size=(FULL, 2.8), kind="graph",
        alt="Energy against the length of the bond between the two carbon atoms of ethane, from 133 to 183 picometres. Open rings of "
            "GFN2-xTB and a parabola lie on each other between 146 and 158. To the right of 160 the parabola climbs above the rings: "
            "at 183 picometres it is at 123 and the ring at 82 kilojoules per mole. To the left the rings are above the parabola.")
def fig(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.2, 1.35, 12.6, 6.3), (130, 185), (0, 130), range(130, 190, 10), (0, 40, 80, 120), "length of the CC bond / pm", "energy above the lowest point / (kJ/mol)")
    k, a = SPRING
    c.path([f(146, 0), f(158, 0), f(158, 130), f(146, 130)], closed=True, color=None, fill=tint(FIELD, 0.88), layer=BACK)
    words(c, f(152, 0)[0], 5.85, "fitted here", color=FIELD)
    through(c, f, [(130 + 0.25 * i, k * (130 + 0.25 * i - a) ** 2) for i in range(221)], width=1.7)
    computed(c, [f(*q) for q in ETHANE if q[0] <= 184], color=XTB)
    at = [q for q in ETHANE if 182 < q[0] < 184][0]
    assert (round(at[1]), round(k * (at[0] - a) ** 2)) == (82, 123), (at, k * (at[0] - a) ** 2)
    words(c, f(172, 0)[0] - 0.1, f(0, 92)[1], "the spring", pos="left", color=FIELD)
    words(c, f(177, 0)[0], f(0, 48)[1], "the program", pos="right", color=XTB)
