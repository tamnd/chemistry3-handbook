"""E1, Chapter 14, fig:day-last-one. Vitamin C, iodine and starch at three moments of the count."""

from _e1 import page
from _e1_14 import CLEAR, IODINE, box, say

from chb.figlib import FULL, figure

V = ((0.65, 3.9), (2.0, 4.32), (3.3, 3.8), (1.2, 2.9), (2.75, 2.8), (0.75, 1.9), (2.1, 1.75), (3.4, 1.95))
FREE = ((0.4, 3.3), (1.35, 3.5), (2.65, 3.45), (3.55, 3.2), (2.0, 2.4), (0.45, 2.45), (1.45, 2.2), (2.75, 2.1), (3.6, 2.6), (1.4, 1.35), (2.75, 1.35), (0.45, 1.3), (3.75, 1.4), (2.0, 3.25), (1.35, 4.35), (2.65, 4.35))


@figure("e1-14-colour-waits-for-the-last", size=(FULL, 2.4), kind="particles",
        alt="Three boxes with eight vitamin C molecules each. In the first, two of them have given their electrons away, four iodide ions swim beside them, and the "
            "box has no colour. In the second, one is left. In the third none is left, sixteen iodide ions are there, and one iodine pair stays: the box is blue.")
def colour_waits(c):
    page(c, FULL, 2.4)
    for k, (used, words, more) in enumerate(((2, "after a few drops", "no colour stays"), (7, "one V is left", "the blue comes and goes"), (8, "no V is left", "the blue stays"))):
        x0 = 0.2 + 4.5 * k
        box(c, x0, 1.0, x0 + 4.05, 4.75, fill=CLEAR if k < 2 else "#A9B8E8", width=0.9)
        for j, (x, y) in enumerate(V):
            gone = j < used
            c.circle((x0 + x, y), 0.27, color="ink", width=0.8, fill="white" if gone else "#FDE7A8")
            c.label((x0 + x, y), r"\mathrm{V}" + ("'" if gone else ""), pos="center")
        for x, y in FREE[:2 * used]:
            c.circle((x0 + x, y), 0.12, color="ink", width=0.5, fill="#EADCF5")
        if k == 2:
            for d in (-0.13, 0.13):
                c.circle((x0 + 2.0 + d, 3.74), 0.17, color="ink", width=0.7, fill=IODINE)
        say(c, x0 + 2.02, 0.65, words)
        say(c, x0 + 2.02, 0.22, more, "mutedtext")
    for x, words in ((1.4, "V: vitamin C"), (4.75, "V\u2032: the changed form"), (8.35, "brown pair: iodine"), (11.75, "small ball: iodide")):
        say(c, x, 5.45, words)
