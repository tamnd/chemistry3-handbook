"""E3, Chapter 6, the molecules: the two copper ions, the step from the phenol to the quinone, and the wheel that vitamin C keeps turning."""

from _e3_06 import (
    BACK,
    FULL,
    GREY,
    INK,
    NITRO,
    OXY,
    PALE,
    PROTEIN,
    RIGHT,
    SUGAR,
    WATER,
    YELLOW,
    bent,
    draw,
    figure,
    math,
    page,
    ring,
    tint,
    words,
)

COPPER = "#B45309"
A = {k: (math.cos(math.radians(a)), math.sin(math.radians(a))) for k, a in ((1, 30), (2, -30), (3, -90), (4, -150), (5, 150), (6, 90))}
TOP, LOW = (1.732, 1.0), (1.732, -1.0)
PHENOL = {**A, 7: TOP, 8: LOW, 17: (2.6, 0.62), 18: (2.6, -0.62), 9: (-1.732, 1.0)}
QUINONE = {**A, 7: TOP, 8: LOW, 9: (-1.732, 1.0)}


def phenol(c, x, y, bond=0.72, marked=True, **kw):
    """The diphenol with R on its ring and the two hydrogen atoms that leave."""
    if marked:
        return draw(c, "[C:1]1([O:7][H:17])=[C:2]([O:8][H:18])[CH:3]=[CH:4][C:5]([CH3:9])=[CH:6]1", PHENOL, x, y, {9: "R"}, {17: WATER, 18: WATER}, bond=bond, **kw)
    return draw(c, "[C:1]1([OH:7])=[C:2]([OH:8])[CH:3]=[CH:4][C:5]([CH3:9])=[CH:6]1", QUINONE, x, y, {9: "R"}, bond=bond, h={7: "right", 8: "right"}, **kw)


def quinone(c, x, y, bond=0.72, **kw):
    return draw(c, "[C:1]1(=[O:7])[C:2](=[O:8])[CH:3]=[CH:4][C:5]([CH3:9])=[CH:6]1", QUINONE, x, y, {9: "R"}, bond=bond, **kw)


@figure("e3-06-two-copper-atoms", size=(FULL * 0.9, 2.5), aspect="auto", kind="structure",
        alt="Two copper ions side by side. Three lines go from each of them to letters N, the nitrogen atoms of histidine. Two oxygen atoms with a bond between them lie between the copper "
            "ions. Below, a diphenol with its two OH groups comes near.")
def copper(c):
    """E3, Chapter 6, fig:cut-copper."""
    page(c, FULL * 0.9, 2.5)
    x, y = 5.9, 4.3
    c.polygon([(x + 4.3 * math.cos(t), y - 0.1 + 2.1 * math.sin(t)) for t in (math.radians(a) for a in range(-32, 213, 5))], fill=tint(PROTEIN, 0.9), color=PROTEIN, width=1.0, layer=BACK)
    for s in (-1, 1):
        for a in (125, 180, 235):
            t = math.radians(a)
            p = (x + s * (1.45 - 1.35 * math.cos(t)), y + 1.2 * math.sin(t))
            c.segment((x + s * 1.45, y), p, color=NITRO, width=1.2, dash="dashed")
            c.circle(p, 0.21, fill=tint(PROTEIN, 0.9), color=None)
            words(c, p[0], p[1], "N", color=NITRO)
        for v in (-1, 1):
            c.segment((x + s * 1.45, y), (x, y + 0.42 * v), color=GREY, width=1.1, dash="dashed")
    c.segment((x - 0.05, y - 0.4), (x - 0.05, y + 0.4), color=OXY, width=1.3)
    for v in (-1, 1):
        c.circle((x, y + 0.45 * v), 0.24, fill="white", color=OXY, width=1.2)
        words(c, x, y + 0.45 * v, "O", color=OXY)
    for s in (-1, 1):
        c.circle((x + s * 1.45, y), 0.4, fill=tint(COPPER, 0.5), color=COPPER, width=1.4)
        words(c, x + s * 1.45, y, "Cu")
    turned = {k: (-v, u) for k, (u, v) in QUINONE.items()}
    draw(c, "[C:1]1([OH:7])=[C:2]([OH:8])[CH:3]=[CH:4][C:5]([CH3:9])=[CH:6]1", turned, x, 1.15, {9: "R"}, bond=0.56, h={7: "left", 8: "right"})
    c.arrow((x + 2.1, 1.15), (x + 2.1, 2.2), color=INK, width=1.2)
    words(c, x + 2.35, 1.6, "comes in", pos="right", color=PALE)
    words(c, 0.1, 5.9, "histidine", pos="right", color=NITRO)
    words(c, 9.4, 5.9, "enzyme", pos="right", color=PROTEIN)


@figure("e3-06-phenol-to-quinone", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Left, a six-membered ring with R and two OH groups side by side, whose hydrogen atoms are blue and ringed. An arrow with the letters PPO, half an O2 goes in and H2O comes out. Right, the ring "
            "with R and two C=O groups side by side.")
def step(c):
    """E3, Chapter 6, fig:cut-quinone."""
    page(c, FULL, 2.2)
    a = phenol(c, 2.6, 3.4, 0.85)
    for n in (17, 18):
        ring(c, a(n), WATER, 0.24, 1.0)
    quinone(c, 10.9, 3.4, 0.85)
    c.arrow((4.9, 3.4), (8.5, 3.4), color=INK, width=1.3)
    words(c, 6.7, 3.0, "PPO", color=PROTEIN)
    bent(c, (5.5, 4.65), (7.9, 4.65), -0.95, OXY)
    words(c, 5.4, 4.95, r"$\frac{1}{2}$ O\textsubscript{2}", color=OXY)
    words(c, 8.0, 4.95, r"H\textsubscript{2}O", color=WATER)
    words(c, 2.6, 0.95, "diphenol")
    words(c, 2.6, 0.5, "no colour", color=PALE)
    words(c, 10.9, 0.95, "o-quinone")
    words(c, 10.9, 0.5, "yellow to orange", color=PALE)


@figure("e3-06-vitamin-c-pays-back", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="A wheel of two arrows. The upper one goes from the diphenol on the left to the o-quinone on the right, with PPO beside it; oxygen goes in and water comes out. The lower one goes back; vitamin C "
            "goes in and used vitamin C comes out. A side arrow with the words no vitamin C left goes from the quinone to brown.")
def wheel(c):
    """E3, Chapter 6, fig:cut-pays-back."""
    page(c, FULL, 2.9)
    phenol(c, 1.75, 3.65, 0.62, marked=False)
    quinone(c, 8.45, 3.65, 0.62)
    bent(c, (2.3, 4.85), (8.0, 4.85), 0.35, PROTEIN, 1.8)
    bent(c, (8.0, 2.45), (2.3, 2.45), 0.35, RIGHT, 1.8)
    words(c, 5.3, 4.75, "PPO", color=PROTEIN)
    words(c, 5.3, 2.6, "pays back", color=RIGHT)
    bent(c, (3.6, 6.35), (7.0, 6.35), -0.45, OXY)
    words(c, 3.45, 6.7, r"$\frac{1}{2}$ O\textsubscript{2}", color=OXY)
    words(c, 7.15, 6.7, r"H\textsubscript{2}O", color=WATER)
    bent(c, (7.0, 0.95), (3.6, 0.95), -0.45, YELLOW)
    words(c, 7.15, 0.5, "vitamin C", color="#A16207")
    words(c, 3.3, 0.5, "used vitamin C", color="#A16207")
    c.arrow((10.1, 3.65), (12.0, 3.65), color=INK, width=1.3, dash="dashed")
    words(c, 11.55, 4.95, "when no")
    words(c, 11.55, 4.5, "vitamin C is left")
    words(c, 12.2, 3.65, "brown", pos="right", color=SUGAR)
