"""F4, Chapter 8, fig:chn-lab-build. An arm, the arm above a second ball, and a model with four toothpicks in one ball, to scale."""

from _f4_chain import COUNT, MARK, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
WOOD, CLAY = "#D9B26F", "#8C5A3C"
K = 0.031                                           # cm of the drawing for one mm
PICK, BALL, DEEP = 65, 14, 5                        # mm: a toothpick, a ball, how far it goes in
REACH = PICK - 2 * DEEP + BALL                      # from the middle of a ball to the middle of the next
assert REACH == 69 and DEEP < BALL / 2


def ball(c, x, y):
    c.circle((x, y), BALL / 2 * K, fill=tint(CLAY, 0.45), color="ink", width=0.9)


def stick(c, x, low, ends=(True, False)):
    """An upright toothpick from the height low; ends: is the lower and the upper point free to see?"""
    top, w = low + PICK * K, 0.05
    c.polygon([(x, low), (x + w, low + 0.24), (x + w, top - 0.24), (x, top), (x - w, top - 0.24), (x - w, low + 0.24)], fill=WOOD, color=WOOD,
              width=0.5)
    return low + PICK * K / 2


def fingers(c, x, y, gap, name=""):
    for s in (-1, 1):
        c.segment((x + s * (gap + 0.5), y), (x + s * gap, y), color=MARK, width=1.4, arrow="->")
    if name:
        c.text((x + gap + 0.55, y), name, pos="right", gap=0, color=MARK, size="footnotesize")


@figure("f4-08-lab-build", size=(FULL, 2.3), aspect="auto", kind="apparatus",
        alt="Three drawings. (a) A ball of clay lies on a mat with a toothpick upright in it, and fingers hold the toothpick at its middle. "
            "(b) The toothpick, with its ball on top, stands above a second ball on the mat. Fingers hold the toothpick at its middle and "
            "the lower ball at its sides, and an arrow points down. (c) Six balls and five toothpicks: one ball in the middle has four.")
def lab_build(c):
    page(c, FULL, 2.3)
    r, mat = BALL / 2 * K, 1.35
    # (a) the arm on the mat
    x = 1.35
    c.segment((x - 1.0, mat), (x + 1.7, mat), color="muted", width=2.2)
    mid = stick(c, x, mat + (BALL - DEEP) * K)
    ball(c, x, mat + r)
    fingers(c, x, mid, 0.12, "fingers")
    c.text((x + 0.35, mat + r + 0.1), "5 mm deep", pos="right", gap=0, color="mutedtext", size="footnotesize")
    # (b) from above into the second ball
    x = 5.9
    c.segment((x - 1.1, mat), (x + 1.7, mat), color="muted", width=2.2)
    foot = mat + BALL * K + 0.35
    mid = stick(c, x, foot)
    ball(c, x, foot + (PICK - DEEP) * K + r)
    ball(c, x, mat + r)
    fingers(c, x, mid, 0.12)
    fingers(c, x, mat + r, r + 0.05)
    c.segment((x + 0.95, mid + 0.55), (x + 0.95, mid - 0.75), color=COUNT, width=1.6, arrow="->")
    c.text((x + 1.1, mid - 0.1), "down", pos="right", gap=0, color=COUNT, size="footnotesize")
    # (c) 2,2-dimethylbutane from above, smaller
    s = 0.62
    d = REACH * K * s
    x, y = 9.7, 3.25
    at = [(x - d, y), (x, y), (x + d, y), (x + 2 * d, y), (x, y + d), (x, y - d)]
    for a, b in ((0, 1), (1, 2), (2, 3), (1, 4), (1, 5)):
        c.segment(at[a], at[b], color=WOOD, width=2.6)
    for p in at:
        c.circle(p, BALL / 2 * K * s, fill=tint(CLAY, 0.45), color="ink", width=0.9)
    for x, name in ((1.35, "(a)"), (5.9, "(b)"), (10.3, "(c)")):
        c.text((x, 0.45), name)
