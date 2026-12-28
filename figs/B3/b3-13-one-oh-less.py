"""B3, Chapter 13, fig:sqc-one-oh-less. The last unit of a growing strand and the next letter: with the OH at carbon 3' a bond, with an H none."""

from _b3 import EDGE, RIGHT, WRONG, cross, hook
from _b3_01 import panel, words
from _b3_12 import page
from _b3_strand import FILL, SIGN
from chb.figlib import FULL, figure

RING = {"O": (0.0, 0.55), "1": (0.68, 0.1), "2": (0.42, -0.62), "3": (-0.42, -0.62), "4": (-0.68, 0.1)}


def unit(c, x, y, letter, name, last):
    """A sugar with its base at carbon 1', the chain at carbon 5' and the group last at carbon 3'."""
    at = {k: (x + a, y + b) for k, (a, b) in RING.items()}
    c.polygon([at[k] for k in ("O", "1", "2", "3", "4")], fill="#EEF2F7", color="ink", width=1.3)
    c.circle(at["O"], 0.17, fill="white", color=None)
    words(c, *at["O"], "O", colour="#C30503")
    b = at["1"]
    c.segment(b, (b[0] + 0.45, b[1] + 0.35), width=1.3)
    c.rounded_rect(b[0] + 0.45, b[1] + 0.1, b[0] + 1.75, b[1] + 0.75, 0.08, fill=FILL[letter], color=EDGE, width=0.8)
    words(c, b[0] + 1.1, b[1] + 0.42, name, colour=SIGN[letter])
    c.path([at["4"], (at["4"][0] - 0.4, at["4"][1] + 0.5)], width=1.3)
    for k, (u, v) in {"1": (-0.24, -0.04), "2": (-0.16, 0.2), "3": (0.16, 0.2), "4": (0.24, -0.04)}.items():
        words(c, at[k][0] + u, at[k][1] + v, rf"${k}^\prime$", colour="mutedtext")
    if last:
        c.segment(at["3"], (at["3"][0], at["3"][1] - 0.5), width=1.3)
        words(c, at["3"][0], at["3"][1] - 0.74, last, colour="#C30503" if last == "OH" else WRONG)
    c.segment(at["2"], (at["2"][0], at["2"][1] - 0.5), width=1.3)
    words(c, at["2"][0], at["2"][1] - 0.74, "H")
    return at


def balls(c, x, y, n):
    """n phosphates in a row to the left of (x, y)."""
    for k in range(n):
        c.circle((x - 0.55 * k, y), 0.24, fill="#FFD699", color="#A16207", width=0.9)
        words(c, x - 0.55 * k, y, "P")
        if k < n - 1:
            c.segment((x - 0.55 * k - 0.24, y), (x - 0.55 * k - 0.31, y), width=1.3)


@figure("b3-13-one-oh-less", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="Two panels. On the left the last sugar of a strand has an OH at carbon 3 prime. An arrow goes from it to the first of three phosphorus atoms of the next letter, with a green hook. On the right the same sugar has an H there. The next letter lies below as before, but there is no arrow, and a red cross stands between them.")
def one_oh_less(c):
    page(c, FULL, 3.4)
    for x, ink, last, title in ((0.1, RIGHT, "OH", "the usual unit"), (6.95, WRONG, "H", "the stopper")):
        panel(c, x, 0.1, x + 6.55, 8.5, ink, 0.97)
        words(c, x + 3.4, 8.1, title)
        at = unit(c, x + 2.6, 6.4, "G", "guanine", last)
        p = (at["4"][0] - 0.4, at["4"][1] + 0.5)
        balls(c, p[0] - 0.24, p[1], 1)
        c.segment((p[0] - 0.48, p[1]), (p[0] - 0.95, p[1]), color=EDGE, width=1.3, dash="dashed")
        words(c, x + 0.15, 7.5, "strand", "right", "mutedtext")
        below = unit(c, x + 3.9, 2.0, "C", "cytosine", "OH")
        q = (below["4"][0] - 0.4, below["4"][1] + 0.5)
        balls(c, q[0] - 0.24, q[1], 3)
        words(c, x + 0.4, 0.65, "next letter", "right", "mutedtext")
        a, b = (at["3"][0], at["3"][1] - 1.02), (q[0] - 0.24, q[1] + 0.3)
        if last == "OH":
            m = (b[0], a[1] - 0.5)
            curve = [tuple((1 - t) ** 2 * a[i] + 2 * t * (1 - t) * m[i] + t * t * b[i] for i in (0, 1)) for t in (k / 12 for k in range(10))]
            c.path(curve, color=RIGHT, width=1.6)
            c.arrow(curve[-1], b, color=RIGHT, width=1.6)
            hook(c, x + 4.0, 3.75, 0.24)
            words(c, x + 4.35, 3.75, "a new bond", "right", RIGHT)
        else:
            cross(c, x + 4.0, 3.75, 0.2)
            words(c, x + 4.35, 3.75, "no bond", "right", WRONG)
