"""F4, Chapter 6, fig:dep-two. Two exchanges bring the molecule back. What stands at the end is the start, seen from behind."""

from _f4_06 import GOOD, hand, page

from chb.figlib import FULL, figure

STEPS = (({"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}, "L", ("NH2", "H"), "0"),
         ({"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (298, "h"), "H": (242, "w")}, "D", ("CH3", "COOH"), "1"),
         ({"CH3": (30, "-"), "COOH": (150, "-"), "NH2": (298, "h"), "H": (242, "w")}, "L", (), "2"))
WORDS = {"0": ("L-alanine", "0 exchanges"), "1": ("mirror image", "1 exchange"), "2": ("L-alanine again", "2 exchanges")}


@figure("f4-06-two-exchanges", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Three drawings in a row. L-alanine. After an exchange of NH2 and H, its mirror image. After an exchange of CH3 and "
            "COOH too, L-alanine again, seen from behind.")
def two_exchanges(c):
    page(c, FULL, 1.95)
    for k, (groups, want, stress, n) in enumerate(STEPS):
        x = 1.9 + 4.8 * k
        hand(c, (x, 3.15), groups, want=want, size=1.0, stress=stress)
        c.text((x, 1.3), WORDS[n][0], color=GOOD if want == "L" else "ink")
        c.text((x, 0.8), WORDS[n][1], color="mutedtext")
        if k < 2:
            c.arrow((x + 2.0, 3.05), (x + 2.8, 3.05), color="accent")
