"""F1, Chapter 12, fig:apx-chapter-map. The four ideas of the chapter, each with a small picture and its question."""

import math

from _f1_12 import EXACT, MORE, SHORT

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

WORDS = (("a tangent", "gap: a square", ("How far from", "the point?"), SHORT),
         ("more terms", "miss: the next term", ("How large is", "the next one?"), MORE),
         ("drop a term", "error: a part of it", ("Small beside", "what?"), SHORT),
         ("compute", "loss: equal digits", ("Is a difference", "in it?"), EXACT))


def words(c, p, s, **kw):
    """Words on one base line, with and without letters that hang below it."""
    c.label(p, r"\text{" + s + r"\strut}", pos="right", gap=0, **kw)


@figure("f1-12-chapter-map", size=(FULL, 2.5), kind="drawing",
        alt="Four small pictures. A curve with its tangent: the gap is a square, how far from the point? A curve with a parabola: the miss is the next "
            "term, how large is it? A long bar and a short bar in one sum: small beside what? Two long numbers that differ only in the last digits: is a "
            "difference in it?")
def chapter_map(c):
    for i, (head, way, ask, col) in enumerate(WORDS):
        x0 = 5.4 * i
        words(c, (x0, 7.6), head)
        if i < 2:
            f = ph.Frame(c, (0, 3), (0, 1.1), box=(x0, 2.9, x0 + 4.5, 6.7))
            f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
            if i == 0:
                c.segment(f(0, 1), f(1, 0), color=SHORT, width=1.3)
            else:
                c.curve(f.fn(lambda x: 1 - x + x * x / 2, 0, 1.45), color=MORE, width=1.3)
            c.curve(f.fn(lambda x: math.exp(-x), 0, 2.9), color=EXACT, width=1.7)
        elif i == 2:
            c.polygon([(x0, 4.9), (x0 + 3.9, 4.9), (x0 + 3.9, 5.9), (x0, 5.9)], fill=tint(EXACT, 0.6), color=EXACT, width=1.0)
            c.polygon([(x0 + 3.9, 4.9), (x0 + 4.2, 4.9), (x0 + 4.2, 5.9), (x0 + 3.9, 5.9)], fill=tint(SHORT, 0.4), color=SHORT, width=1.0)
            c.polygon([(x0, 3.4), (x0 + 4.2, 3.4), (x0 + 4.2, 4.4), (x0, 4.4)], fill=tint(EXACT, 0.6), color=EXACT, width=1.0)
        else:
            c.label((x0, 5.9), r"18.2\mathbf{573}", pos="right", gap=0)
            c.label((x0, 5.0), r"18.2\mathbf{406}", pos="right", gap=0)
            c.segment((x0, 4.45), (x0 + 3.0, 4.45), color="ink", width=1.0)
            c.label((x0, 3.8), r"\hphantom{1}0.0\mathbf{167}", pos="right", gap=0, color=EXACT)
        words(c, (x0, 2.1), way, color=col)
        words(c, (x0, 1.1), ask[0])
        words(c, (x0, 0.2), ask[1])
