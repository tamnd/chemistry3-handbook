"""A2, Chapter 1, fig:clu-open. A case with two suspects at the end: the three clues, the wall, and the verdict in three parts."""

from _a2 import GREY, OUT, RIGHT, page, sign, tint
from _a2_01 import NINE, lines, small, words
from _a2_evidence import file

from chb.figlib import FULL, figure

H = 2.6
CLUES = (("carbon", ("three lines",), {2, 7, 8}), ("infrared", ("no wide", "OH band"), {3, 4, 5, 7}), ("infrared", ("no band", "near 1715"), {1, 2}))
LEFT = set(NINE) - set().union(*(out for _, _, out in CLUES))
assert LEFT == {6, 9}


@figure("a2-01-not-closed", size=(FULL, H), aspect="auto", kind="story",
        alt="Left, a file with three clues: three carbon lines, no wide OH band, no band near 1715. In the middle the wall of nine: only 6, methoxyethene, and 9, 2-methyloxirane, are "
            "not struck out. Right, the verdict: 6 or 9 is left; carbon and infrared struck out the seven others; a clue for C=C would decide.")
def not_closed(c):
    page(c, FULL, H)
    file(c, 0.1, 0.5, 3.3, 4.9, "C$_3$H$_6$O")
    for k, (who, text, _) in enumerate(CLUES):
        y = 4.55 - 1.5 * k
        sign(c, who, 0.55, y, 0.2)
        lines(c, 0.95, y + 0.2 * (len(text) - 1), text, pos="right", step=0.4)
    w, h, x0 = 1.36, 1.72, 3.85
    for n in NINE:
        x, y = x0 + w * ((n - 1) % 3 + 0.5), 5.05 - h * ((n - 1) // 3)
        here = n in LEFT
        c.rounded_rect(x - w / 2 + 0.05, y - h / 2 + 0.05, x + w / 2 - 0.05, y + h / 2 - 0.05, 0.06, color=RIGHT if here else OUT, width=1.8 if here else 0.6,
                       fill="white" if here else tint(OUT, 0.8))
        words(c, x - 0.45, y + 0.58, str(n), "ink" if here else "mutedtext")
        small(c, n, x, y - 0.12, 1.2, color=None if here else "muted")
    a, b = 8.35, 13.35
    c.rounded_rect(a, 0.5, b, 5.85, 0.1, color=GREY, width=1.0, fill="white")
    words(c, (a + b) / 2, 5.45, r"\textbf{Verdict}")
    for k, (head, text) in enumerate((("Who is left", "number 6 or number 9"), ("What struck out the others", "carbon and infrared"), ("What would decide", "a clue that sees C=C"))):
        y = 4.75 - 1.5 * k
        words(c, a + 0.3, y, head, "mutedtext", pos="right")
        words(c, a + 0.3, y - 0.5, text, pos="right")
        if k:
            c.segment((a + 0.25, y + 0.48), (b - 0.25, y + 0.48), color="light", width=0.8)
