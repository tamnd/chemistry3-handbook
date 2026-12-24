"""B1, Chapter 4, fig:pep-lab-strip. The two strips of paper before the folding, and one card at its full size."""

import math

from _b1 import STRUT, page
from _b1_04 import RED
from chb.figlib import FULL, figure

STEP, WIDE_, LONG = 3.8, 4.0, 29.0
CARD = {"C": (1.43, 0.52), "O": (1.64, 1.74), "N": (2.39, -0.39), "H": (2.15, -1.37)}
LINES = (("a", "C"), ("C", "O"), ("C", "N"), ("N", "H"), ("N", "b"))
INK = {"C": "ink", "O": RED, "N": "#0353C9", "H": "#4B5563"}


def card(c, x, y, s, down=False, letters=True):
    """The atoms of a card from the left dot at (x, y), with s cm for one cm of the strip. down turns up and down round."""
    k = -1 if down else 1
    at = {n: (x + s * a, y + k * s * b) for n, (a, b) in CARD.items()} | {"a": (x, y), "b": (x + s * STEP, y)}
    for p, q in LINES:
        c.segment(at[p], at[q], color="ink", width=1.5 if letters else 0.8)
        if (p, q) == ("C", "O") and letters:
            c.segment((at[p][0] + 0.13, at[p][1]), (at[q][0] + 0.13, at[q][1]), color="ink", width=1.5)
    for n, colour in INK.items():
        if letters:
            c.circle(at[n], 0.2, n=36, fill="white", color=None)
            c.label(at[n], rf"\mathrm{{{n}}}", pos="center", color=colour)
        else:
            c.circle(at[n], 0.075, n=24, fill=colour, color=None)
    return at


@figure("b1-04-lab-strip-and-folds", size=(FULL, 3.6), kind="apparatus",
        alt="Above, a long strip with eight dots on its middle line and six broken lines that lean to the right. It has seven cards, and on each the C and the O lie "
            "above the line and the N and the H below. Below it, a second strip with upright broken lines, where the atoms of cards 2, 4 and 6 are upside "
            "down. At the bottom, one card at full size with the distances: C 1.4 along and 0.5 up, O 1.6 and 1.7 up, N 2.4 and 0.4 down, H 2.2 and "
            "1.4 down, 3.8 centimetres from dot to dot, and creases at 66 degrees.")
def draw(c):
    page(c, FULL, 3.6)
    s = 0.43
    x = (FULL * 2.54 - LONG * s) / 2
    for y, lean, word in ((7.7, 66, "helix strip"), (5.35, 90, "strand strip")):
        c.polygon([(x, y - 2 * s), (x + LONG * s, y - 2 * s), (x + LONG * s, y + 2 * s), (x, y + 2 * s)], fill="#FFFDF5", color="ink", width=0.9)
        c.segment((x, y), (x + LONG * s, y), color="muted", width=0.6)
        for k in range(7):
            card(c, x + s * (1 + STEP * k), y, s, lean == 90 and k % 2 == 1, False)
            c.text((x + s * (1 + STEP * k + 0.75), y - s * 1.35), str(k + 1), color="mutedtext")
        for k in range(8):
            u = x + s * (1 + STEP * k)
            c.circle((u, y), 0.085, n=24, fill="ink", color=None)
            if 0 < k < 7:
                t = 2 * s / math.tan(math.radians(lean))
                c.segment((u - t, y - 2 * s), (u + t, y + 2 * s), color="ink", width=1.0, dash="dashed")
        c.text((x, y - 2 * s - 0.22), STRUT + word, pos="right", color="mutedtext", gap=0)
    x, y = 4.8, 2.05
    at = card(c, x, y, 1.0)
    c.segment((x, y), (x + STEP, y), color="muted", width=0.6, dash="dashed")
    lean = math.radians(66)
    for u in (x, x + STEP):
        c.segment((u, y), (u + 1.95 / math.tan(lean), y + 1.95), color="ink", width=1.0, dash="dashed")
    c.arc((x + STEP, y), 0.75, 0, 66, color="ink", width=0.8)
    c.segment((x + STEP, y), (x + STEP + 1.1, y), color="muted", width=0.6, dash="dashed")
    c.text((x + STEP + 0.98 * math.cos(lean / 2), y + 0.98 * math.sin(lean / 2)), r"66°", pos="right", gap=0)
    for n, pos in (("a", "left"), ("b", 125)):
        c.circle(at[n], 0.11, n=30, fill="ink", color=None)
        c.label(at[n], r"\mathrm{C}_\alpha", pos=pos, gap=6)
    c.segment((x + 0.4, y + 1.15), (at["C"][0] - 0.2, at["C"][1] + 0.12), color="muted", width=0.6)
    for p, words, pos in (((x + 0.4, y + 1.15), "1.4 along, 0.5 up", "left"), ((at["O"][0] + 0.35, at["O"][1]), "1.6 along, 1.7 up", "right"),
                          ((at["N"][0] + 0.25, at["N"][1] - 0.13), "2.4 along, 0.4 down", "right"), ((at["H"][0] - 0.3, at["H"][1]), "2.2 along, 1.4 down", "left")):
        c.text(p, words, pos=pos, color="mutedtext", gap=1)
    c.path([(x, 0.4), (x + STEP, 0.4)], color="ink", width=0.9, arrow="<->")
    for u in (x, x + STEP):
        c.segment((u, 0.25), (u, 0.55), color="ink", width=0.9)
    c.text((x + STEP + 0.1, 0.4), STRUT + "3.8 cm", pos="right")
