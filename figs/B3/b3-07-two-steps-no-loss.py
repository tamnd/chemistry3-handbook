"""B3, Chapter 7, fig:rnp-two-steps. A chain of twelve letters with an intron of six, before, after the first and after the second step. A disc is a phosphate that holds two sugars. There are eleven in each state. The moving figure is interactive/two-steps-no-loss."""

from _b3 import GREY, page
from _b3_01 import panel, words
from _b3_07 import BRANCH, EDGE, INKS, INTRON
from _b3 import tint
from chb.figlib import FULL, figure

INK = [INKS["exon 1"]] * 3 + [INTRON] * 6 + [INKS["exon 2"]] * 3


def places(state):
    """The places of the twelve sugars and the pairs that a phosphate joins."""
    x, y, d = 1.2, 0.0, 1.0
    line = {k: (x + d * k, y) for k in range(12)}
    pairs = [(k, k + 1) for k in range(11)]
    if state:
        noose = {3: (6.55, 0.95), 4: (5.7, 1.45), 5: (4.75, 1.45), 6: (4.5, 0.55), 7: (5.55, 0.05), 8: (6.75, 0.0)}
        line.update({k: (0.8 + d * k, 0.0) for k in range(3)})
        line.update(noose)
        line.update({k: (6.75 + d * (k - 8), 0.0) for k in range(9, 12)})
        pairs = [q for q in pairs if q != (2, 3)] + [(7, 3)]
    if state == 2:
        line.update({k: (0.8 + d * k, 0.0) for k in range(3)})
        line.update({k: (0.8 + d * (k - 6), 0.0) for k in (9, 10, 11)})
        line.update({k: (p[0] + 2.6, p[1]) for k, p in noose.items()})
        pairs = [q for q in pairs if q != (8, 9)] + [(2, 9)]
    return line, pairs


def draw(c, x, y, state):
    line, pairs = places(state)
    new = {1: {(7, 3)}, 2: {(2, 9)}}.get(state, set())
    for a, b in pairs:
        p, q = line[a], line[b]
        ink = BRANCH if (a, b) in new or (a, b) == (7, 3) else EDGE
        c.segment((x + p[0], y + p[1]), (x + q[0], y + q[1]), color=ink, width=1.6)
        c.circle((x + (p[0] + q[0]) / 2, y + (p[1] + q[1]) / 2), 0.15, fill="#F3C9B4" if ink == EDGE else BRANCH, color="#C2410C" if ink == EDGE else BRANCH, width=0.9)
    for k, (u, v) in line.items():
        c.rounded_rect(x + u - 0.25, y + v - 0.25, x + u + 0.25, y + v + 0.25, 0.06, fill=tint(INK[k], 0.6), color=INK[k], width=1.0)
        if k == 7:
            words(c, x + u, y + v, "A")
    ends = [11] if state == 0 else [2, 11] if state == 1 else [8, 11]
    for k in ends:
        words(c, x + line[k][0] + 0.32, y + line[k][1], "OH", "right", "mutedtext")
    return len(pairs)


@figure("b3-07-two-steps-no-loss", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Three rows with twelve small squares each: three green, six brown, three blue. Before, they make one chain with eleven discs. After step 1 the brown ones make a noose at a letter A. After step 2 the green and blue ones make one chain and the noose is loose. Each row has eleven discs.")
def two_steps_no_loss(c):
    page(c, FULL, 3.55)
    for k, title in enumerate(("before", "after step 1", "after step 2")):
        y = 6.05 - 2.95 * k
        panel(c, 0.06, y, 13.4, y + 2.8, GREY, 0.98)
        words(c, 0.3, y + 2.45, title, "right")
        n = draw(c, 0.0, y + (1.1 if k == 0 else 0.55), k)
        if n != 11:
            raise ValueError("a phosphate was lost")
        words(c, 13.1, y + 2.45, "discs: 11", "left")
