"""F4, Chapter 6, fig:dep-free. One molecule of L-alanine in four positions. Each drawing is checked: all have one hand."""

from _f4_06 import hand, page

from chb.figlib import FULL, figure

FOUR = (({"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}, "the start"),
        ({"CH3": (60, "-"), "COOH": (300, "-"), "NH2": (152, "w"), "H": (208, "h")}, "turned with the page"),
        ({"CH3": (30, "-"), "COOH": (150, "-"), "NH2": (298, "h"), "H": (242, "w")}, "turned round, seen from behind"),
        ({"H": (150, "-"), "NH2": (30, "-"), "CH3": (242, "h"), "COOH": (298, "w")}, "another pair in the page"))


@figure("f4-06-turns-that-are-free", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="Four drawings of L-alanine with wedges. The start. The same turned by a quarter turn with the page. The same from "
            "behind, where left and right are exchanged and each wedge has the other kind. The same with H and NH2 on the plain "
            "lines and COOH on the full wedge. All four are one molecule.")
def turns_that_are_free(c):
    page(c, FULL, 1.9)
    for k, (groups, words) in enumerate(FOUR):
        x = 1.75 + 3.33 * k
        hand(c, (x, 3.05), groups, want="L", size=0.95)
        parts = words.split(", ") if ", " in words else [words[:words.rfind(" ")], words[words.rfind(" ") + 1:]] if len(words) > 12 else [words]
        for n, w in enumerate(parts):
            c.text((x, 1.25 - 0.45 * n), w, color="mutedtext")
