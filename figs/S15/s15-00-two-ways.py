"""S15, How to use this book, fig:s15-two-ways. The parts of one chapter, and which of them each way takes."""

from _s15 import GREY, MARK, STRUT, TWO, page

from chb.figlib import FULL, figure, tint

#        the words, and whether the short way takes the part
BLOCKS = [(["opening"], True), (["section", "1"], True), (["one step", "further"], False), (["section", "2"], True), (["one step", "further"], False),
          (["home", "lab"], True), (["summary"], True), (["problems", r"$\star$"], True), (["problems", r"$\star\star$", r"$\star\star\star$"], False)]
W, X0 = 1.47, 0.1
MID = [X0 + W * (k + 0.5) for k in range(len(BLOCKS))]


@figure("s15-00-two-ways", size=(FULL, 1.75), kind="map",
        alt="The parts of one chapter in a row: opening, section 1, one step further, section 2, one step further, home lab, summary, problems with one star, problems with two and three "
            "stars. The line of the short way runs above and jumps over both parts one step further, and it ends at the problems with one star. The line of the long way runs below and stops at every part.")
def f(c):
    page(c, FULL, 1.75)
    lo, hi = 1.45, 2.95
    for x, (lines, short) in zip(MID, BLOCKS, strict=True):
        colour = MARK if short else GREY
        c.rounded_rect(x - W / 2 + 0.05, lo, x + W / 2 - 0.05, hi, 0.08, color=colour, width=1.1 if short else 0.9, dash="solid" if short else "dashed",
                       fill=tint(colour, 0.88 if short else 0.97))
        for k, t in enumerate(lines):
            c.text((x, (lo + hi) / 2 + 0.4 * ((len(lines) - 1) / 2 - k)), STRUT + t, size="small")
    up, down = 3.45, 0.95
    taken = [x for x, (_, short) in zip(MID, BLOCKS, strict=True) if short]
    for a, b in zip(taken, taken[1:], strict=False):
        if b - a > 1.5 * W:                                       # a jump over the part that the short way leaves out
            c.path([(a, up), (a + 0.35, up + 0.42), (b - 0.35, up + 0.42), (b, up)], color=MARK, width=1.6)
        else:
            c.segment((a, up), (b, up), color=MARK, width=1.6)
    c.segment((MID[0], down), (MID[-1], down), color=TWO, width=1.6)
    for x in taken:
        c.circle((x, up), 0.09, color=MARK, fill=MARK, width=0.4)
    for x in MID:
        c.circle((x, down), 0.09, color=TWO, fill=TWO, width=0.4)
    c.text((MID[0] - 0.1, up + 0.42), STRUT + "short way", pos="right", gap=0, color=MARK)
    c.text((MID[0] - 0.1, down - 0.42), STRUT + "long way", pos="right", gap=0, color=TWO)
