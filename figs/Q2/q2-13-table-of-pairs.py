"""Q2, Chapter 13, fig:aga-pairs. The gap for each of the 105 pairs of programs, as a shade and a number."""
from _q2_13 import BACK, BAD, FULL, HYBRID, PAIR, PROGRAMS, STRUT, figure, lines, page, tint

ORDER = [p for p in PROGRAMS if p != "DACAPO"] + ["DACAPO"]
values = sorted(PAIR.values())
assert sum(v < 1 for v in values) == 41 and sum(v < 2 for v in values) == 83 and round(values[52], 1) == 1.2
far = [v for k, v in PAIR.items() if "DACAPO" in k]
assert round(min(far), 1) == 5.9 and round(max(far), 1) == 6.5


def shade(v):
    return tint(BAD if v > 3 else HYBRID, max(0.15, 0.97 - 0.2 * v) if v <= 3 else 0.35)


@figure("q2-13-table-of-pairs", size=(FULL, 3.6), kind="graph",
        alt="A triangle of 105 squares, one for each pair of the fifteen programs, with the gap in meV for each atom. Nearly all squares are light, with numbers between 0.2 and 2.4. The squares of the last line, of the program DACAPO, are dark, with numbers from 5.9 to 6.5.")
def chart(c):
    page(c, FULL, 3.6)
    w, h, x0, y0 = 0.66, 0.54, 3.35, 0.72
    for i, p in enumerate(ORDER):
        y = y0 + (14 - i) * h
        c.text((x0 - 0.15, y + h / 2), STRUT + f"{p} \\ {i + 1}", pos="left", gap=0, size="footnotesize")
        for j in range(i):
            v = PAIR[frozenset((p, ORDER[j]))]
            x = x0 + j * w
            c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="white", fill=shade(v), width=0.8, layer=BACK)
            c.text((x + w / 2, y + h / 2), STRUT + f"{v:.1f}", size="scriptsize", color="white" if v > 3 else "ink")
        if i < 14:
            c.text((x0 + (i + 0.5) * w, y0 - 0.28), STRUT + str(i + 1), size="footnotesize")
    lines(c, 9.6, 8.3, "gap, meV for each atom", pos="right", size="footnotesize")
    for k, (v, words) in enumerate(((0.3, "0.2"), (1.2, "1.2, the middle of all"), (2.4, "2.4"), (6.2, "5.9 to 6.5"))):
        y = 7.45 - 0.55 * k
        c.polygon([(9.6, y - 0.2), (10.2, y - 0.2), (10.2, y + 0.2), (9.6, y + 0.2)], color="muted", fill=shade(v), width=0.6, layer=BACK)
        c.text((10.35, y), STRUT + words, pos="right", gap=0, size="footnotesize")
