"""S14, Chapter 9, fig:gec-two-ends-meet. Two molecules with two ends, in three positions."""

from _s14 import MINUS, PLUS, PULL, PUSH, page
from _s14_09 import hold, sign

from chb.figlib import FILL, FULL, figure, tint


def ends(c, p, way):
    """A molecule with two ends, its middle at p. way is "right" or "left" for the plus end, or "up" or "down"."""
    s, flat = (1 if way in ("right", "up") else -1), way in ("right", "left")
    a, b = (0.92, 0.42) if flat else (0.42, 0.92)
    c.rounded_rect(p[0] - a, p[1] - b, p[0] + a, p[1] + b, 0.42, color=None, fill=tint(MINUS, 0.72), layer=FILL)
    half = [(p[0], p[1] - b), (p[0] + s * a, p[1] - b), (p[0] + s * a, p[1] + b), (p[0], p[1] + b)] if flat else [
        (p[0] - a, p[1]), (p[0] - a, p[1] + s * b), (p[0] + a, p[1] + s * b), (p[0] + a, p[1])]
    if flat:
        c.rounded_rect(min(half[0][0], half[1][0]), p[1] - b, max(half[0][0], half[1][0]), p[1] + b, 0.42, color=None, fill=tint(PLUS, 0.72), layer=FILL)
        c.polygon([(p[0], p[1] - b), (p[0] + 0.45 * s, p[1] - b), (p[0] + 0.45 * s, p[1] + b), (p[0], p[1] + b)], color=None, fill=tint(PLUS, 0.72), layer=FILL)
    else:
        c.rounded_rect(p[0] - a, min(p[1], p[1] + s * b), p[0] + a, max(p[1], p[1] + s * b), 0.42, color=None, fill=tint(PLUS, 0.72), layer=FILL)
        c.polygon([(p[0] - a, p[1]), (p[0] - a, p[1] + 0.45 * s), (p[0] + a, p[1] + 0.45 * s), (p[0] + a, p[1])], color=None, fill=tint(PLUS, 0.72), layer=FILL)
    c.rounded_rect(p[0] - a, p[1] - b, p[0] + a, p[1] + b, 0.42, color="ink", width=0.9)
    for k, t in ((1, "+"), (-1, "-")):
        sign(c, (p[0] + 0.52 * s * k * flat, p[1] + 0.52 * s * k * (not flat)), t)


@figure("s14-09-two-ends-meet", size=(FULL, 1.9), kind="drawing",
        alt="Three pairs of molecules with a plus end and a minus end. (a) In a row, the plus end of one beside the minus end of the next: arrows show a pull. (b) Side by side, "
            "one up and one down: a pull. (c) In a row with both plus ends together: arrows show a push.")
def meet(c):
    page(c, FULL, 1.9)
    y = 2.75
    for (x, gap, one, two, word) in ((2.35, 1.12, "right", "right", "(a) head to tail: pull"), (6.75, 0.62, "up", "down", "(b) up and down: pull"),
                                     (11.1, 1.12, "right", "left", "(c) plus to plus: push")):
        for s, way in ((-1, one), (1, two)):
            ends(c, (x + s * gap, y), way)
        push = "push" in word
        if gap < 1:
            for h in (-0.52, 0.52):
                hold(c, (x - 0.13, y + h), (x + 0.13, y + h), step=0.13)
        elif not push:
            hold(c, (x - 0.13, y), (x + 0.13, y), step=0.13)
        for s in (-1, 1):
            a, b = x + s * (gap + (0.5 if gap < 1 else 0.3)), x + s * (gap + (1.15 if gap < 1 else -0.45))
            top = y if gap < 1 else y + 0.8
            if gap > 1:
                a, b = (x + s * 1.35, x + s * 0.55)
            else:
                a, b = x + s * 1.85, x + s * 1.15
            c.arrow((b if push else a, top), (a if push else b, top), color=PUSH if push else PULL, width=1.8)
        c.text((x, 0.75), word, size="small", color=PUSH if push else PULL)
