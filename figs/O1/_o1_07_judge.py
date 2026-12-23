"""The three drawings of fig:hil-problem-judge and of its answer."""

from _o1_07 import HILL, WARM, page, way

from _o1 import cross, hook

CATION = r"\mathrm{(CH_3)_3C^+}"
WAYS = (("a", (1.0, 4.6, 0.6)), ("b", (1.0, 4.6, 3.6, 4.1, 0.6)), ("c", (1.0, 3.9, 2.9, 4.7, 0.6)))


def judge(c, answer):
    """The three drawings, and with `answer` the place of the mistake in a and c."""
    page(c, 5.3, 2.4)
    for n, (name, ys) in enumerate(WAYS):
        x0 = 0.25 + 4.5 * n
        base = 0.5
        c.arrow((x0, 0.3), (x0, 5.5), color="ink", width=0.6)
        c.arrow((x0, 0.3), (x0 + 4.1, 0.3), color="ink", width=0.6)
        c.text((x0 + 0.1, 5.85), name, pos="center")
        xs = [x0 + x for x in ((0.6, 2.0, 3.4) if len(ys) == 3 else (0.55, 1.4, 2.05, 2.75, 3.6))]
        way(c, xs, [base + 0.85 * y for y in ys], half=0.35)
        spot = (xs[1], base + 0.85 * ys[1]) if len(ys) == 3 else (xs[2], base + 0.85 * ys[2])
        c.label(spot, CATION, pos="above" if len(ys) == 3 else "below", gap=5 if len(ys) == 3 else 4)
        if answer:
            (hook if name == "b" else cross)(c, x0 + 0.6, 5.85, 0.14)
            words = {"a": "no valley for it", "b": "all four fit", "c": "the second is higher"}[name]
            c.text((x0 + 2.4, 5.85), words, pos="center", color=HILL if name == "b" else WARM)
            if name == "c":
                c.circle((xs[3], base + 0.85 * ys[3]), 0.16, color=WARM, width=1.4)
            if name == "a":
                c.circle(spot, 0.16, color=WARM, width=1.4)


__all__ = ["judge"]
