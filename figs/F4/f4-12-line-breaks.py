"""F4, Chapter 12, fig:smi-breaks. Six lines with a mistake that a program finds, and the reason."""

from _f4_12 import MINUS, line, page

from chb.figlib import FULL, figure

SIX = (("C1CCCCC", {1}, "a cut with one end"), ("CC(=O", {2}, "a bracket without an end"), ("CC(C)(C)(C)C", {1}, "a carbon with five bonds"),
       ("CC=(O)O", {2}, "the bond sign is outside"), ("Na+", {0, 1, 2}, "square brackets are missing"), ("c1cccc1", {0, 2, 3, 4, 5}, "a ring of five in small letters"))


@figure("f4-12-line-breaks", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="Six lines, each with a mark on its fault. C 1 C C C C C: the digit has no partner. C C, open, equals, O: the bracket is not closed. C C with "
            "three single carbons in brackets and one more: the second carbon has five bonds. C C, equals, O in brackets, O: the bond sign must "
            "stand inside the bracket. N, a, plus: an ion needs square brackets. Five small letters c in a ring: such a ring cannot be a benzene ring.")
def line_breaks(c):
    page(c, FULL, 1.65)
    for k, (smi, bad, why) in enumerate(SIX):
        x, y = 0.25 + 4.5 * (k % 3), 3.3 - 1.95 * (k // 3)
        at = line(c, x, y, smi, pitch=0.3, size="large", shade=lambda t: "ink")
        for i in bad:
            c.segment((at[i] - 0.13, y - 0.3), (at[i] + 0.13, y - 0.3), color=MINUS, width=2.2)
        c.label((x, y - 0.75), rf"\strut {why}", pos="right", math=False, gap=0, color="mutedtext")
