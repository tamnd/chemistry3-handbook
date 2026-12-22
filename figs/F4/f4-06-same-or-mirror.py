"""F4, Chapter 6, fig:dep-same-or-mirror. Five pairs of drawings for the check questions: same molecule or mirror image?"""

from _f4_06 import hand, page

from chb.figlib import FULL, figure

FIRST = {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}
PAIRS = (("A", {"CH3": (150, "-"), "COOH": (30, "-"), "H": (242, "h"), "NH2": (298, "w")}, "L"),
         ("B", {"NH2": (150, "-"), "COOH": (30, "-"), "CH3": (242, "w"), "H": (298, "h")}, "D"),
         ("C", {"NH2": (150, "-"), "CH3": (30, "-"), "COOH": (242, "w"), "H": (298, "h")}, "L"),
         ("D", {"COOH": (150, "-"), "CH3": (30, "-"), "H": (242, "w"), "NH2": (298, "h")}, "L"),
         ("E", {"H": (150, "-"), "CH3": (30, "-"), "COOH": (242, "w"), "NH2": (298, "h")}, "D"))


@figure("f4-06-same-or-mirror", size=(FULL, 3.05), aspect="auto", kind="structure",
        alt="Six drawings of a carbon with CH3, COOH, NH2 and H. The first is L-alanine, in a frame. The five others have the "
            "letters A to E and the same groups at other places: A has NH2 and H exchanged with their wedges; B has NH2 and "
            "COOH on the plain lines; C has NH2 and CH3; D has COOH and CH3 with H toward you; E has H and CH3, with COOH toward you.")
def same_or_mirror(c):
    page(c, FULL, 3.05)
    c.rounded_rect(0.25, 4.0, 4.15, 7.55, 0.12, color="accent", width=1.0)
    hand(c, (2.2, 6.1), FIRST, want="L", size=0.95)
    c.text((2.2, 4.35), "L-alanine", color="accent")
    for k, (name, groups, want) in enumerate(PAIRS, start=1):
        x, y = 2.2 + 4.55 * (k % 3), 6.1 - 3.75 * (k // 3)
        hand(c, (x, y), groups, want=want, size=0.95)
        c.text((x - 1.75, y + 0.95), name)
