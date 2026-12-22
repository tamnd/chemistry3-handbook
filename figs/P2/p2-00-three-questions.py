"""P2, preface, fig:p2-three-questions. Will it go, how far, how fast: three questions with three separate answers."""

import math

from chb.figlib import FULL, figure, tint

ALT = ("Three panels. Will it go: a slope that falls from reactants to products, with a minus sign for the change of the Gibbs "
       "energy, Chapters 3 and 4. How far: three bars filled a little, by half and nearly to the end, for a small, a middle and "
       "a large equilibrium constant, Chapter 5. How fast: two curves that reach the same height, one soon and one late, "
       "Chapters 6 and 7.")


@figure("p2-00-three-questions", size=(FULL, 2.7), panels=3, kind="drawing", alt=ALT)
def questions(go, far, fast):
    for c, words, chapters in ((go, "Will it go?", "Chapters 3 and 4"), (far, "How far?", "Chapter 5"),
                               (fast, "How fast?", "Chapters 6 and 7")):
        c.view(0, 10, -1.6, 10.6)
        c.text((5, 9.8), words, color="accent")
        c.text((5, -1.0), chapters, color="muted")

    go.path([(1.0, 7.4), (3.6, 7.4)], width=1.2)
    go.path([(6.4, 2.6), (9.0, 2.6)], width=1.2)
    go.arrow((3.9, 7.0), (6.1, 3.0), color="accent", width=1.2)
    go.text((2.3, 8.2), "before", size="small")
    go.text((7.7, 1.8), "after", size="small")
    go.label((7.4, 5.6), r"\Delta G < 0", pos="center")
    go.text((2.9, 3.9), "a sign", size="small", color="muted")

    for x, part, name in ((1.4, 0.05, "small"), (4.1, 0.5, "near 1"), (6.8, 0.96, "large")):
        far.polygon([(x, 2.4), (x + 1.8, 2.4), (x + 1.8, 2.4 + 5 * part), (x, 2.4 + 5 * part)],
                    fill=tint("accent", 0.45), color=None)
        far.polygon([(x, 2.4), (x + 1.8, 2.4), (x + 1.8, 7.4), (x, 7.4)], width=0.8)
        far.text((x + 0.9, 1.6), name, size="small")
    far.label((5, 8.3), "K", pos="center")

    fast.path([(1.2, 7.8), (1.2, 2.2), (9.2, 2.2)], width=0.5)
    fast.text((5.2, 1.5), "time", size="small")
    fast.text((1.4, 8.3), "product", pos="right", size="small", gap=0)
    for k, width, color in ((1.6, 1.2, "accent"), (0.16, 1.0, "ink")):
        fast.path([(1.2 + 8 * t / 60, 2.2 + 4.8 * (1 - math.exp(-k * 8 * t / 60))) for t in range(61)], color=color, width=width)
    fast.segment((1.2, 7.0), (9.2, 7.0), color="muted", width=0.5, dash="dashed")
    fast.label((3.1, 5.6), "r", pos="right", color="accent")
