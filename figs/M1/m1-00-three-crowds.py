"""M1, Preface, fig:m1-three-crowds. Three flasks with 64 units each. In each of them half of the way is done, and the chains are not the same."""

from _m1_00 import GREY, STRUT, W, bead, chain, crowd, page

from chb.figlib import FULL, figure

STEPS = [6, 5] + [4] * 2 + [3] * 4 + [2] * 8 + [1] * 17                # half of the links are made, and the shares are those of Flory with p = 1/2
RADICALS = [19, 13] + [1] * 32
CONTROL = [8] * 4 + [1] * 32
assert sum(STEPS) == sum(RADICALS) == sum(CONTROL) == 64 and len(STEPS) == 33


@figure("m1-00-three-crowds", size=(FULL, 2.5), kind="particles",
        alt="Three boxes with 64 beads each. In the first, all beads are in short pieces of one to six. In the second, two long chains of 19 and 13 beads lie among 32 single beads. "
            "In the third, four chains of 8 beads each lie among 32 single beads, and each of these chains has a cap at one end.")
def crowds(c):
    page(c, FULL, 2.5)
    wide, gap = 4.2, 0.43
    for k, (sizes, one, two, seed) in enumerate(((STEPS, "each end can join", "Chapters 4 to 6", 3), (RADICALS, "a few start, and soon end", "Chapters 7 to 9", 5), (CONTROL, "all start, and none ends", "Chapter 10", 11))):
        x = k * (wide + gap)
        c.rounded_rect(x, 1.35, x + wide, 6.25, 0.12, color=GREY, width=0.8)
        for points in crowd(sizes, (x + 0.22, 1.57, x + wide - 0.22, 6.03), seed=seed):
            if len(points) == 1:
                bead(c, points[0], "b")
            else:
                chain(c, points)
        c.text((x + wide / 2, 0.88), STRUT + one, gap=0)
        c.text((x + wide / 2, 0.35), STRUT + two, color="mutedtext", gap=0)
    assert x + wide <= W
