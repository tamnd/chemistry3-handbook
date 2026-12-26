"""O3, Chapter 1: decision tree."""

from _o3_01 import MODELS, box, page, tint, words

from chb.figlib import FULL, figure

def leaf(c, x, y, names):
    for i, n in enumerate(names):
        u, ink = x + 0.85 * i, MODELS[n[0]]
        c.circle((u, y), 0.34, fill=tint(ink, 0.86), color=ink, width=1.2)
        words(c, u, y, n, ink)


@figure("o3-01-decision-tree", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Three questions, one under the other. Is the mark beside the ethyl group in the alcohol at the end? No leaves B. Yes "
            "leaves A1, A2 and C and leads to the second question. Is an ester without an H beside its C=O cut too? No leaves C. "
            "Yes leaves A1 and A2 and leads to the third one. Has the ester that is left over lost the mark in its C=O? No leaves "
            "both A1 and A2. Yes leaves A1.")
def decision_tree(c):
    page(c, FULL, 3.4)
    asks = ((["The mark sat beside the ethyl group.", "Is it in the alcohol at the end?"], ["A1", "A2", "C"], ["B"]), (["An ester without an H beside its C=O:", "is it cut too?"], ["A1", "A2"], ["C"]), (["The mark sat in the C=O. Has the ester", "that is left over lost a part of it?"], ["A1"], ["A1", "A2"]))
    for k, (t, on, off) in enumerate(asks):
        y = 7.35 - 2.6 * k
        b = box(c, 4.0, y, 7.2, 1.25, t)
        c.arrow((7.7, y), (9.6, y), color="ink", width=0.9)
        words(c, 8.65, y + 0.27, "no")
        leaf(c, 10.1, y, off)
        c.arrow((4.0, y - 0.7), (4.0, y - (1.88 if k < 2 else 1.3)), color="ink", width=0.9)
        words(c, 3.8, y - 1.05, "yes", pos="left")
        leaf(c, 4.75, y - 1.25, on)
