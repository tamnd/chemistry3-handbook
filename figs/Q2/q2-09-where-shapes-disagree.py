"""Q2, Chapter 9, fig:spr-disagree. Butane by a force field, by GFN2-xTB and from light."""

from _q2_09 import BUTANE_MEASURED, BY_FIELD, BY_XTB, FIELD, FULL, MEASURED, TURN, XTB, computed, graph, page, words

from chb.figlib import figure


@figure("q2-09-where-shapes-disagree", size=(FULL, 3.0), kind="graph",
        alt="Three curves of butane against the angle of twist. Near 65 degrees all three are between 2.5 and 3.5 kilojoules per mole. At 120 degrees MMFF94 has 16.6, the curve from "
            "measured light 15.2 and GFN2-xTB 10.7. At 0 degrees they have 21.8, 16.6 and 20.7.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.2, 1.35, 9.4, 6.75), (0, 180), (0, 23), range(0, 181, 30), (0, 5, 10, 15, 20), "angle of twist / degree", "energy above the anti shape / (kJ/mol)")
    c.path([f(a, e) for a, e in zip(TURN, BY_FIELD)], color=FIELD, width=1.7, smooth=True)
    computed(c, [f(a, e) for a, e in zip(TURN, BY_FIELD)], color=FIELD, square=True)
    c.path([f(a, e) for a, e in zip(TURN, BY_XTB)], color=XTB, width=1.4, dash="dashed", smooth=True)
    computed(c, [f(a, e) for a, e in zip(TURN, BY_XTB)], color=XTB)
    old = [q for q in BUTANE_MEASURED if q[0] <= 180]
    c.path([f(*q) for q in old], color=MEASURED, width=1.7)
    assert abs(min(old, key=lambda q: abs(q[0] - 120))[1] - 15.2) < 0.1 and round(old[0][1], 1) == 16.6, old[0]
    words(c, 9.75, 5.6, "MMFF94", pos="right", color=FIELD)
    words(c, 9.75, 4.75, "from measured light", pos="right", color=MEASURED)
    words(c, 9.75, 3.9, "GFN2-xTB", pos="right", color=XTB)
