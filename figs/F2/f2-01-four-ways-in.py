"""F2, Chapter 1, fig:rsk-four-ways-in. Eye, breath, mouth and skin, on the outline of a person."""

from _f2_01 import CLOTH, HOT, SKIN, tint, words

from chb.figlib import FULL, figure

WAYS = (("the eye", "a splash, a splinter, a finger that rubs", (1.32, 5.1), 6.1), ("the breath", "a gas, a vapour, a fine dust", (1.95, 4.42), 4.7),
        ("the mouth", "a dirty hand that holds a sandwich", (1.72, 3.98), 3.3), ("the skin", "a drop, a cut, a hot or a cold thing", (2.32, 1.15), 1.9))


@figure("f2-01-four-ways-in", size=(FULL, 2.75), kind="drawing",
        alt="The head and the chest of a person from the side, with a raised hand. Four lines lead to the ways into the body. The eye: a splash, a splinter, a finger that "
            "rubs. The breath: a gas, a vapour, a fine dust. The mouth: a dirty hand that holds a sandwich. The skin: a drop, a cut, a hot or a cold thing.")
def four_ways(c):
    c.view(-2.6, 10.8, 0, 7.0)
    c.path([(-2.0, 0.05), (-1.9, 1.7), (-1.25, 2.5), (-0.55, 2.9), (0.75, 2.8), (1.15, 2.2), (1.35, 1.2), (1.35, 0.05)], closed=True, fill=tint(CLOTH[0], 0.5),
           color=CLOTH[0], width=1.0)
    c.path([(-0.55, 2.7), (-0.62, 3.6), (-1.05, 4.3), (-1.15, 5.2), (-0.75, 6.2), (0.2, 6.65), (1.0, 6.4), (1.42, 5.75), (1.4, 5.3), (1.5, 5.0), (1.9, 4.42), (1.55, 4.22),
            (1.62, 4.02), (1.5, 3.9), (1.58, 3.7), (1.35, 3.3), (0.75, 3.2), (0.72, 2.75)], closed=True, smooth=False, fill=tint(SKIN, 0.55), color=SKIN, width=1.0)
    c.path([(1.0, 6.4), (0.2, 6.65), (-0.75, 6.2), (-1.15, 5.2), (-1.05, 4.3), (-0.6, 4.4), (-0.3, 5.2), (0.3, 5.8), (1.3, 5.95)], closed=True, fill="#3D2B1F", color=None)
    c.path([(0.9, 5.1), (1.15, 5.24), (1.36, 5.12), (1.15, 5.02)], closed=True, fill="white", width=0.7)
    c.circle((1.2, 5.12), 0.075, fill="ink", color=None)
    c.segment((1.28, 4.0), (1.55, 4.02), width=1.0)
    c.path([(-1.0, 0.05), (1.0, 0.75), (1.75, 1.05), (2.25, 1.35), (2.5, 1.32), (2.3, 1.08), (2.75, 1.1), (2.95, 0.98), (2.35, 0.7), (1.9, 0.5), (1.2, 0.05)], closed=True,
           fill=tint(SKIN, 0.5), color=SKIN, width=1.0)
    c.path([(-1.6, 0.05), (0.7, 0.98), (1.2, 0.05)], closed=True, fill=tint(CLOTH[0], 0.35), color=CLOTH[0], width=0.9)
    for name, line, p, y in WAYS:
        c.path([(3.55, y), (3.2, y), p], color=HOT, width=1.4, arrow="->")
        words(c, 3.7, y + 0.2, name, size="normalsize", color=HOT, pos="right")
        words(c, 3.7, y - 0.33, line, size="small", pos="right")
