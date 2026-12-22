"""F4, Chapter 6, fig:dep-bad. Six drawings that do not say what they mean, and a good one for each."""

from _f4_06 import ALANINE, BAD, GOOD, bond, clear, group, hand, page, polar, sign

from chb.figlib import FULL, figure


def loose(c, o, groups):
    """A centre with lines as they stand, for the bad drawings: (name, angle, kind)."""
    for name, a, kind in groups:
        end = polar(a, 0.72) + o
        box = group(c, end, name, "left" if 100 < a < 260 else "right")
        near = end - clear(end, o, box) * polar(a)
        bond(c, near if kind == "back" else o, o if kind == "back" else near, "w" if kind == "back" else kind)


BADS = ((1, [("CH3", 180, "-"), ("COOH", 0, "-"), ("NH2", 270, "w"), ("H", 90, "h")]),
        (2, [("CH3", 150, "-"), ("COOH", 30, "-"), ("NH2", 270, "back")]),
        (3, [("CH3", 150, "-"), ("COOH", 30, "-"), ("NH2", 240, "w"), ("H", 300, "w")]),
        (4, [("CH3", 150, "-"), ("COOH", 30, "-"), ("NH2", 270, "-")]))
GOODS = {1: {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}, 2: {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (270, "w")},
         3: {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}, 4: {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (270, "w")}}
WHY = {1: "plain lines opposite", 2: "wide end at the centre", 3: "two wedges to you", 4: "no wedge: which hand?"}


@figure("f4-06-bad-wedges", size=(FULL, 3.05), aspect="auto", kind="drawing",
        alt="Four pairs of drawings of L-alanine, a bad one and a good one in each. The bad ones: the plain lines are opposite to "
            "each other; the wide end of the wedge is at the centre; two full wedges and no broken one; no wedge at all. The "
            "good ones have two plain lines next to each other and the narrow ends at the centre.")
def bad_wedges(c):
    page(c, FULL, 3.05)
    for n, groups in BADS:
        x, y = 1.75 + 6.55 * ((n - 1) % 2), 6.6 - 3.7 * ((n - 1) // 2)
        loose(c, (x, y), groups)
        c.arrow((x + 1.62, y), (x + 1.98, y), color="muted")
        hand(c, (x + 3.1, y), GOODS[n], want="L")
        c.text((x, y - 1.5), WHY[n], color=BAD)
        c.text((x + 3.1, y - 1.5), "clear", color=GOOD)
    assert sign(ALANINE, {"CH3": (-1, 0, 0), "COOH": (1, 0, 0), "NH2": (0, 1, 0), "H": (0, -1, 0)}) == 0
