"""F4, Chapter 6, fig:dep-flip. A look from behind changes two things at once. With only one of them you have the other hand."""

from _f4_06 import BAD, GOOD, hand, page

from chb.figlib import FULL, figure

CASES = (({"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (270, "w")}, "L", "the start", "", "ink"),
         ({"CH3": (30, "-"), "COOH": (150, "-"), "NH2": (270, "h")}, "L", "sides and wedge changed", "the same molecule", GOOD),
         ({"CH3": (30, "-"), "COOH": (150, "-"), "NH2": (270, "w")}, "D", "only the sides", "the mirror image", BAD),
         ({"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (270, "h")}, "D", "only the wedge", "the mirror image", BAD))


@figure("f4-06-flip-the-page", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="Four drawings of alanine. The start, with CH3 at the left and a full wedge to NH2. With the sides exchanged and a "
            "broken wedge: the same molecule from behind. With only the sides exchanged: the mirror image. With only the "
            "wedge changed: the mirror image.")
def flip_the_page(c):
    page(c, FULL, 1.9)
    for k, (groups, want, words, says, color) in enumerate(CASES):
        x = 1.68 + 3.37 * k
        hand(c, (x, 3.05), groups, want=want, size=0.86)
        c.text((x, 1.45), words, color="mutedtext")
        if says:
            c.text((x, 0.95), says, color=color)
