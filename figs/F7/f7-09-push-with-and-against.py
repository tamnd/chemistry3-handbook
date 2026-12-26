"""F7, Chapter 9, fig:see-push. A good push and a bad push on a swing, and what each piece of the way gains."""

from _f7 import page
from _f7_08 import square, tint
from _f7_09 import LESS, MORE, polar, sign

from chb.figlib import FULL, figure

WAY = (1, 1, -1, -1)


@figure("f7-09-push-with-and-against", size=(FULL, 3.1), kind="drawing",
        alt="Two swings. Each has a table with four pieces of its way: two away and two back. On the left the push acts only on the way away. The gains are plus, plus, nothing, nothing, and the sum is not zero. On the right the push points away all the time. The gains are plus, plus, minus, minus, and the sum is zero.")
def swings(c):
    page(c, FULL, 3.1)
    for x0, push, title in ((0.2, (1, 1, 0, 0), "push only on the way away"), (6.95, (1, 1, 1, 1), "push all the time")):
        c.text((x0 + 3.3, 7.45), title)
        top = (x0 + 3.55, 6.85)
        c.segment((top[0] - 0.7, top[1]), (top[0] + 0.7, top[1]), width=2.2)
        c.path([polar(2.3, -90 + a, top) for a in range(-34, 35, 2)], color="muted", width=0.9, dash="dashed")
        for a, faint in ((-34, True), (34, True), (0, False)):
            p = polar(2.3, -90 + a, top)
            c.segment(top, p, color="light" if faint else "ink", width=1.0 if faint else 1.4)
            q = [(p[0] + s * 0.3 * polar(1, a)[0], p[1] + s * 0.3 * polar(1, a)[1]) for s in (-1, 1)]
            c.segment(*q, color="muted" if faint else "ink", width=2.8)
        gains = [a * b for a, b in zip(WAY, push, strict=True)]
        for y, words in ((3.35, "way"), (2.45, "push"), (1.45, "gain")):
            c.text((x0 + 0.95, y), words, pos="left", gap=0, size="small")
        for k in range(4):
            x = x0 + 1.75 + 1.2 * k
            c.arrow((x - 0.4 * WAY[k], 3.35), (x + 0.4 * WAY[k], 3.35), color="muted", width=1.8)
            if push[k]:
                c.arrow((x - 0.4, 2.45), (x + 0.4, 2.45), color="ink", width=2.8)
            else:
                c.text((x, 2.45), "none", size="small", color="mutedtext")
            g = gains[k]
            square(c, (x - 0.45, 1.05), (x + 0.45, 1.85), color="muted", fill=tint(MORE if g > 0 else LESS, 0.55) if g else "white", width=0.8)
            if g:
                sign(c, (x, 1.45), g > 0, 0.16)
        c.text((x0 + 3.55, 0.45), f"sum: {sum(gains)}" if not sum(gains) else "sum: more than 0")
        assert sum(gains) == (2 if x0 < 1 else 0)
