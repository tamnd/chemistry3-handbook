"""F3, Chapter 10, fig:odd-lab-sheet-of-fields. The sheet with twenty coins, the scale with the third one, and the table with the rule above it."""

from _f3_10 import FAR, READ, tint
from _f3_10_lab import MASS

from chb.figlib import FULL, figure

FIRST = [f"{m:.2f}" for m in MASS[:3]]
assert FIRST == ["2.47", "3.10", "2.48"] and len(MASS) == 20
COIN, INK = "#8A5A00", "#222222"


@figure("f3-10-lab-sheet-of-fields", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="On the left a sheet with twenty numbered fields. A coin lies on every field, except on field 3. Under it a pocket scale with one coin on its plate shows "
            "2.48 grams. On the right a table. Above it stands the rule: far is more than 3.5 widths from the median, the width is 1.4826 MAD, "
            "and no coin is left out for its mass. The first rows have the masses 2.47, 3.10 and 2.48, and the columns second mass, "
            "year and magnet are empty.")
def sheet_of_fields(c):
    c.view(0, 381.6, 0, 216)
    a, x0, top = 27, 6, 200
    c.text((x0, 209), "a sheet with twenty fields", pos="right", gap=0)
    for i in range(20):
        col, row = i % 5, i // 5
        x, y = x0 + col * a, top - (row + 1) * a
        c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill="white", color=INK, width=0.7)
        c.text((x + 2, y + a - 5.5), str(i + 1), pos="right", gap=0, size="scriptsize")
        if i != 2:
            c.circle((x + 17, y + 10), 7.6, fill=tint(COIN, 0.45), color=COIN, width=0.9)
    # The scale, with the third coin on its plate.
    c.polygon([(26, 8), (118, 8), (110, 46), (34, 46)], fill=tint(READ, 0.85), color=INK, width=1.0)
    c.rounded_rect(48, 15, 96, 36, 2, fill="white", color=INK, width=0.8)
    c.text((72, 25.5), f"{FIRST[2]} g", gap=0)
    c.segment((36, 49), (108, 49), color=INK, width=2.0)
    c.polygon([(60, 51), (84, 51), (84, 55), (60, 55)], fill=tint(COIN, 0.45), color=COIN, width=0.9)
    c.text((90, 62), "coin 3", pos="right", gap=0, color=COIN)
    # The rule and the table.
    left, right = 160, 378
    c.rounded_rect(left, 152, right, 212, 4, fill=tint(FAR, 0.92), color=FAR, width=0.9)
    for y, words in ((201, "Far: more than 3.5 widths from the median."), (182, "The width is 1.4826 MAD."), (163, "No coin is left out for its mass.")):
        c.text((left + 6, y), words, pos="right", gap=0)
    xs = (160, 200, 240, 296, 332, 378)
    ys = (142, 116, 98, 80, 62, 44)
    for y in ys:
        c.segment((left, y), (right, y), color=INK, width=0.7)
    for x in xs:
        c.segment((x, ys[0]), (x, ys[-1]), color=INK, width=0.7)
    for (p, q), words in zip(zip(xs, xs[1:], strict=False), ("coin", "mass, g", "second mass", "year", "magnet"), strict=True):
        if words == "second mass":
            c.text(((p + q) / 2, 135), "second", gap=0, size="scriptsize")
            c.text(((p + q) / 2, 124), "mass, g", gap=0, size="scriptsize")
        else:
            c.text(((p + q) / 2, 129), words, gap=0, size="scriptsize")
    for k in range(4):
        y = (ys[k + 1] + ys[k + 2]) / 2
        c.text((180, y), str(k + 1), gap=0)
        if k < 3:
            c.text((220, y), FIRST[k], gap=0)
    c.text((left, 33), "and so on to coin 20", pos="right", gap=0)
    c.text((left, 14), "coins before: 20, coins after:", pos="right", gap=0)
    c.segment((272, 9), (312, 9), color=INK, width=0.7)
