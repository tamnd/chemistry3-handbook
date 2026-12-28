"""Q2, Chapter 11, fig:chg-twenty. The charge of oxygen in one computed water molecule by twenty published rules."""

from _q2_11 import BACK, FULL, GREY, HYBRID, MARK, SMALL, graph, page, tint, true_minus, words

from chb.figlib import figure


@figure("q2-11-twenty-answers-for-water", size=(FULL, 3.3), kind="graph",
        alt="Twenty rules in a column of names, with triangles over one scale from 0 to minus 1.3. They begin with VDD at minus 0.29 and end with QTAIM at minus 1.21. A dashed line "
            "stands at minus 0.69.")
def fig(c):
    page(c, FULL, 3.3)
    q = {"VDD": 0.286, "Hirshfeld": 0.306, "EQeq": 0.368, "APT": 0.513, "ACP": 0.522, "CM5": 0.642, "Becke": 0.645, "MBSMulliken": 0.663, "ADCH": 0.693, "RESP": 0.704, "MK": 0.705,
         "CHELPG": 0.710, "HLY": 0.715, "i-ACP": 0.720, "IBO": 0.734, "DDEC6": 0.802, "ISA": 0.841, "MBIS": 0.876, "Hirshfeld-I": 0.900, "QTAIM": 1.212}
    assert len(q) == 20 and list(q.values()) == sorted(q.values())
    f = graph(c, (2.3, 1.2, 12.4, 7.9), (0, -1.3), (0, 20), [0, -0.2, -0.4, -0.6, -0.8, -1, -1.2], [], "charge of oxygen, $e$", "")
    c.segment(f(-0.69, 0), f(-0.69, 20), color=GREY, width=1.0, dash="dashed", layer=BACK)
    for i, (n, v) in enumerate(q.items()):
        x, y = f(-v, 19.5 - i)
        c.path([(x, y + 0.1), (x - 0.1, y - 0.08), (x + 0.1, y - 0.08)], closed=True, color=HYBRID, width=1.0, fill=tint(HYBRID, 0.4), layer=MARK)
        words(c, 0.1, y, n, pos="right", gap=0, size=SMALL)
        words(c, 13.35, y, true_minus(-v, 3), pos="left", gap=0, size=SMALL)
        c.segment((2.3, y), (12.4, y), color="#E5E7EB", width=0.5, layer=BACK)
