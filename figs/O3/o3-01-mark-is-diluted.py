"""O3, Chapter 1: mark is diluted."""

from _o3_01 import MODELS, RULED_OUT, axes, computed, lines, page

from chb.figlib import FULL, figure


@figure("o3-01-mark-is-diluted", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="The share of heavy oxygen in the oxygen of the acid against its share in the water. For way A it is a solid line "
            "through zero with half the height: 10 percent in the water give 5 percent. The dashed line for an acid that trades "
            "both oxygen atoms with the water has equal shares: 10 percent give 10.")
def mark_is_diluted(c):
    page(c, FULL, 2.35)
    at = axes(c, (1.6, 8.6, 1.15, 5.15), (0, 20), (0, 20), [0, 5, 10, 15, 20], [0, 5, 10, 15, 20], "heavy share of the oxygen in the water, in percent", "heavy share of the oxygen in the acid, in percent")
    c.segment(at(0, 0), at(20, 20), color=RULED_OUT, width=1.3, dash="dashed")
    c.segment(at(0, 0), at(20, 10), color=MODELS["A"], width=1.7)
    c.path([at(10, 0), at(10, 10)], color="muted", width=0.6, dash="dotted")
    for v in (5, 10):
        c.path([at(10, v), at(0, v)], color="muted", width=0.6, dash="dotted")
        computed(c, *at(10, v))
    lines(c, 8.95, at(20, 19)[1], ["the acid trades both", "with the water"], RULED_OUT, pos="right")
    lines(c, 8.95, at(20, 10)[1], ["way A, and the acid", "stays quiet"], MODELS["A"], pos="right")
    lines(c, 8.95, at(20, 2.5)[1], ["open points: computed", "for 10 percent"], "mutedtext", pos="right")
