"""M1, Chapter 3, fig:avg-dirt. What one percent of tiny and one percent of giant chains do to both averages."""

from _m1_03 import FULL, GREY, LABEL, MASS, NUM, bold, figure, page, say, says, table, tint

MN, MW = LABEL


def dirt(m, w=0.01):
    return 1 / ((1 - w) / MN + w / m), (1 - w) * MW + w * m


ROWS = [("clean", None, (MN, MW)), ("with 1 percent of", "1000 g/mol", dirt(1000)), ("with 1 percent of", "1,000,000 g/mol", dirt(1_000_000))]
assert [round(v, -2) for v in ROWS[1][2]] == [15_600, 52_500] and [round(v, -2) for v in ROWS[2][2]] == [18_500, 62_500]


@figure("m1-03-one-percent-of-dirt", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A table with bars. Clean: number average 18,310, mass average 53,070. With one percent of chains of 1000 grams per mole the number average falls to 15,600 and the mass average stays near 52,500. With one percent of chains of 1,000,000 the number average "
            "is 18,500 and the mass average rises to 62,500.")
def bars(c):
    page(c, FULL, 2.35)
    say(c, 0.2, 5.5, bold("the sample"), pos="right")
    for k, (x0, wide, ink, words) in enumerate(((3.7, 3.1, NUM, "number average, g/mol"), (8.7, 3.3, MASS, "mass average, g/mol"))):
        full = max(r[2][k] for r in ROWS)
        say(c, x0, 5.5, bold(words), pos="right", color=ink)
        old = x0 + wide * ROWS[0][2][k] / full
        for j, (_, _, v) in enumerate(ROWS):
            y = 4.45 - 1.4 * j
            hurt = abs(v[k] / ROWS[0][2][k] - 1) > 0.05
            c.polygon([(x0, y - 0.33), (x0 + wide * v[k] / full, y - 0.33), (x0 + wide * v[k] / full, y + 0.33), (x0, y + 0.33)], color=ink, fill=tint(ink, 0.35 if hurt else 0.82), width=1.0)
            words = f"{v[k]:,}" if j == 0 else f"{round(v[k], -2):,.0f}"
            say(c, x0 + wide * max(v[k], ROWS[0][2][k]) / full + 0.12, y, bold(words) if hurt else words, pos="right", color=ink)
        c.segment((old, 0.95), (old, 5.0), color=GREY, width=1.0, dash="dashed")
    for j, (a, b, _) in enumerate(ROWS):
        y = 4.45 - 1.4 * j
        say(c, 0.2, y + (0.2 if b else 0), [a, b] if b else a, pos="right")
    says(c, 13.2, 0.35, "computed")
    assert table
