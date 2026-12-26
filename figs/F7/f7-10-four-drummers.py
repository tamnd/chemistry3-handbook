"""F7, Chapter 10, fig:cmb-drummers. Four drummers round a drum, seen from above."""

from _f7_10 import DARK, EDGE, FILL, INK, PAPER, page, polar

from chb.figlib import FULL, figure

WAYS = [((1, 1, 1, 1), "all together"), ((1, 1, -1, -1), "two against two"), ((1, -1, -1, 1), "two against two"), ((1, -1, 1, -1), "two against two")]


@figure("f7-10-four-drummers", size=(FULL, 1.75), kind="drawing",
        alt="Four times a drum from above with four drummers round it. In the first picture all four have a plus. In each of the three others two have a plus and two have a minus, and the partners are different each time.")
def drummers(c):
    page(c, FULL, 1.75)
    assert all(sum(a * b for a, b in zip(p, q, strict=True)) == 0 for i, (p, _) in enumerate(WAYS) for q, _ in WAYS[:i])
    for k, (signs, word) in enumerate(WAYS):
        at = (1.75 + 3.32 * k, 2.6)
        c.circle(at, 0.72, color=DARK, fill=PAPER, width=1.6)
        c.circle(at, 0.62, color="light", fill=None, width=0.8)
        for j, s in enumerate(signs):
            a = 135 - 90 * j
            c.segment(polar(1.05, a - 9, at), polar(0.38 if s > 0 else 0.62, a - 20, at), color="#92400E", width=1.8)
            c.segment(polar(1.05, a + 9, at), polar(0.38 if s > 0 else 0.62, a + 20, at), color="#92400E", width=1.8)
            c.circle(polar(1.25, a, at), 0.3, fill=FILL[s], color=EDGE[s], width=1.0)
            c.label(polar(1.25, a, at), "+" if s > 0 else "-", pos="center", color=INK[s])
        c.text((at[0], 0.45), word, size="small")
