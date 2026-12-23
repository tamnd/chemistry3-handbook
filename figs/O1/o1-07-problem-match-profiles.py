"""O1, Chapter 7, fig:hil-problem-match. Four profiles on one scale for four sentences."""

from _o1_07 import YEAR, half, page, way

from chb.figlib import FULL, figure

ROWS = (("a", (0, 80, 62, 74, -30)), ("b", (0, 70, 25)), ("c", (0, 117, -120)), ("d", (0, 70, 0)))
assert half(117) > YEAR


@figure("o1-07-problem-match-profiles", size=(FULL, 3.2), kind="energy-profile",
        alt="Four profiles on the same scale. a: two passes with a small valley between them and an end below the start. b: one pass and an end above the start. c: a high pass and an "
            "end far below the start. d: one pass and an end as high as the start.")
def match(c):
    page(c, FULL, 3.2)
    k = 0.0225
    for n, (name, hs) in enumerate(ROWS):
        x0 = 0.35 + 3.32 * n
        base = 3.4
        c.arrow((x0, 0.35), (x0, 7.3), color="ink", width=0.6)
        c.arrow((x0, 0.35), (x0 + 3.0, 0.35), color="ink", width=0.6)
        c.text((x0 + 0.1, 7.7), name, pos="center")
        c.segment((x0, base), (x0 + 2.9, base), color="light", width=0.6)
        xs = (0.45, 1.15, 1.55, 1.95, 2.6) if len(hs) == 5 else (0.5, 1.5, 2.5)
        way(c, [x0 + x for x in xs], [base + k * h for h in hs], half=0.27)
